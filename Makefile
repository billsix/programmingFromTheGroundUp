.DEFAULT_GOAL := help

BUILD_DOCS ?= 1
USE_GRAPHICS ?= 1

TMUX_FILE := $(HOME)/.tmux.conf
TMUX_REAL_PATH := $(shell readlink -f $(TMUX_FILE))
TMUX_MOUNT := $(shell if [ -f $(TMUX_REAL_PATH) ]; then echo "-v $(TMUX_REAL_PATH):/root/.tmux.conf:Z" ; fi)


CONTAINER_CMD ?= $(shell command -v podman >/dev/null 2>&1 && echo podman || echo docker)
CONTAINER_NAME = programmingfromthegroundup

# Extra `podman run` flags. Nested in the runClaudeInContainer sandbox
# (NESTED_PODMAN=1) cgroups are unavailable, so turn them off there.
# Only where the cgroup tree is read-only (an older host stack); elsewhere a nested run keeps
# its cgroup, so --memory, --cpus, --pids-limit and podman stats work.
PODMAN_RUN_FLAGS ?= $(if $(filter 1,$(NESTED_PODMAN)),$(if $(shell test -w /sys/fs/cgroup/cgroup.subtree_control || echo ro),--cgroups=disabled))

# In-container repo mount path (the whole working tree, over the baked copy).
REPO_MOUNT = /pgu
FILES_TO_MOUNT = -v $(shell pwd):$(REPO_MOUNT)/:Z \
                 -v ./entrypoint/shell.sh:/usr/local/bin/shell.sh:Z \
                 -v ./entrypoint/format.sh:/usr/local/bin/format.sh:Z \
                 -v ./entrypoint/pdf.sh:/usr/local/bin/pdf.sh:Z \
                 -v ./entrypoint/epub.sh:/usr/local/bin/epub.sh:Z \
                 -v ./entrypoint/html.sh:/usr/local/bin/html.sh:Z \
                 -v ./entrypoint/build-book.sh:/usr/local/bin/build-book.sh:Z \
                 -v ./entrypoint/dotfiles/.extrabashrc:/root/.extrabashrc:Z \
                 $(TMUX_MOUNT)


OUTPUT_DIR_TO_MOUNT = -v ./output/:/output/:Z

USE_X = -e DISPLAY=$(DISPLAY) \
	-v /tmp/.X11-unix:/tmp/.X11-unix \
	--security-opt label=type:container_runtime_t
# The host's Wayland socket, by itself, in a runtime directory of the container's own.  Never
# the host's whole XDG_RUNTIME_DIR: it also holds the ssh and gpg agents' sockets.  realpath
# follows WSL's link into /mnt/wslg, and is empty when there is no socket; programs then use X11.
CONTAINER_RUNTIME_DIR := /run/user/0
host_socket = $(if $(and $(XDG_RUNTIME_DIR),$(1)),$(realpath $(XDG_RUNTIME_DIR)/$(1)))
WAYLAND_SOCKET := $(call host_socket,$(WAYLAND_DISPLAY))
WAYLAND_FLAGS_FOR_CONTAINER = -e XDG_RUNTIME_DIR=$(CONTAINER_RUNTIME_DIR) \
	--tmpfs $(CONTAINER_RUNTIME_DIR):rw,mode=0700 \
	$(if $(WAYLAND_SOCKET),-e WAYLAND_DISPLAY=wayland-0 -v $(WAYLAND_SOCKET):$(CONTAINER_RUNTIME_DIR)/wayland-0)



.PHONY: all
all: shell ## Build the image and get a shell in it

.PHONY: image
image: ## Build podman image to run the examples
	# build the container
	$(CONTAINER_CMD) build \
                         --build-arg BUILD_DOCS=$(BUILD_DOCS) \
                         --build-arg USE_GRAPHICS=$(USE_GRAPHICS) \
                         -t $(CONTAINER_NAME) \
                         .


# --- shell / shell-exec share ONE container invocation, so the two cannot drift.
SHELL_RUN_FLAGS = \
		--entrypoint /bin/bash \
		$(FILES_TO_MOUNT) \
		$(OUTPUT_DIR_TO_MOUNT) \
		$(USE_X) \
		$(WAYLAND_FLAGS_FOR_CONTAINER)

# shell-exec payload: cd to the repo root (independent of shell.sh's own cd), then
# run the inline CMD, else the repo-relative SCRIPT. Prefers CMD when both are set.
SHELL_EXEC_ARGS = -c 'cd $(REPO_MOUNT) && $(if $(CMD),$(CMD),exec bash $(SCRIPT))'

# First line of a target that runs in the image and must not build it: say what to run
# when the image is absent.
REQUIRE_IMAGE = @$(CONTAINER_CMD) image exists $(CONTAINER_NAME) || \
	{ echo "no '$(CONTAINER_NAME)' image: run 'make image' first"; exit 2; }

.PHONY: shell
shell: format  ## Get Shell into a ephermeral container made from the image
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) -it --rm $(SHELL_RUN_FLAGS) $(CONTAINER_NAME) /usr/local/bin/shell.sh

.PHONY: shell-exec
shell-exec: ## Run a script/command in the container env (no TTY): make shell-exec SCRIPT=path | CMD='...'
	$(if $(strip $(SCRIPT)$(CMD)),,$(error usage: make shell-exec SCRIPT=<repo-relative path> | CMD="..."))
	$(REQUIRE_IMAGE)
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) --rm $(SHELL_RUN_FLAGS) $(CONTAINER_NAME) /usr/local/bin/shell.sh $(SHELL_EXEC_ARGS)


.PHONY: format
format: image ## Format the C code
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) --rm \
		--entrypoint /bin/bash \
		$(FILES_TO_MOUNT) \
		$(OUTPUT_DIR_TO_MOUNT) \
		$(USE_X) \
		$(CONTAINER_NAME) \
		/usr/local/bin/format.sh

.PHONY: docs
docs: html pdf epub ## Build the book in HTML, PDF, and EPUB form

.PHONY: html
html: image ## Build the book in HTML form
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) --rm \
		--entrypoint /bin/bash \
		$(FILES_TO_MOUNT) \
		$(OUTPUT_DIR_TO_MOUNT) \
		$(CONTAINER_NAME) \
		/usr/local/bin/html.sh

.PHONY: pdf
pdf: image  ## Build the book in PDF form
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) --rm \
		--entrypoint /bin/bash \
		$(FILES_TO_MOUNT) \
		$(OUTPUT_DIR_TO_MOUNT) \
		$(CONTAINER_NAME) \
		/usr/local/bin/pdf.sh

.PHONY: epub
epub: image  ## Build the book in EPUB form
	$(CONTAINER_CMD) run $(PODMAN_RUN_FLAGS) --rm \
		--entrypoint /bin/bash \
		$(FILES_TO_MOUNT) \
		$(OUTPUT_DIR_TO_MOUNT) \
		$(CONTAINER_NAME) \
		/usr/local/bin/epub.sh



# --- Release (.github/workflows/release.yml runs these on a v* tag) ----------
# The workflow logs in to the registry and creates the GitHub Release; building
# the image, the book and the release files is here, so it runs the same locally:
#   make release-artifacts RELEASE_VERSION=v0.0.1
# The release files go in output/release/, next to the book's own output/pgu/.
RELEASE_VERSION ?= $(shell git describe --tags --always --dirty)
RELEASE_DIR ?= output/release
IMAGE_REF ?= ghcr.io/billsix/$(CONTAINER_NAME)
RELEASE_BASE = $(RELEASE_DIR)/$(CONTAINER_NAME)-$(RELEASE_VERSION)

.PHONY: release-artifacts
release-artifacts: docs ## (CI) the book's PDF, EPUB and zipped HTML in $(RELEASE_DIR)
	mkdir -p $(RELEASE_DIR)
	@test -f output/pgu/pdf/$(CONTAINER_NAME).pdf \
		|| { echo "missing output/pgu/pdf/$(CONTAINER_NAME).pdf"; exit 1; }
	cp output/pgu/pdf/$(CONTAINER_NAME).pdf $(RELEASE_BASE).pdf
	@epub=$$(ls output/pgu/epub/*.epub 2>/dev/null | head -1); \
		test -n "$$epub" || { echo "missing output/pgu/epub/*.epub"; exit 1; }; \
		cp "$$epub" $(RELEASE_BASE).epub
	@test -f output/pgu/html/index.html \
		|| { echo "missing output/pgu/html/index.html"; exit 1; }
	rm -f $(RELEASE_BASE)-html.zip
	cd output/pgu && zip -r -q -X $(abspath $(RELEASE_BASE))-html.zip html
	ls -l $(RELEASE_DIR)

.PHONY: image-push
image-push: image ## (CI) tag the image $(IMAGE_REF):$(RELEASE_VERSION) and :latest, push both (log in first)
	$(CONTAINER_CMD) tag $(CONTAINER_NAME) $(IMAGE_REF):$(RELEASE_VERSION)
	$(CONTAINER_CMD) tag $(CONTAINER_NAME) $(IMAGE_REF):latest
	$(CONTAINER_CMD) push $(IMAGE_REF):$(RELEASE_VERSION)
	$(CONTAINER_CMD) push $(IMAGE_REF):latest

.PHONY: image-export
image-export: ## export the OCI image to a timestamped tar in the repo root
	$(CONTAINER_CMD) save $(CONTAINER_NAME) -o $(CONTAINER_NAME)-$(shell date +%m-%d-%Y_%H-%M-%S).tar

.PHONY: image-import
image-import: ## import an OCI image tar: make image-import FILE=foo.tar
	$(CONTAINER_CMD) load -i $(FILE)

# Lists each target whose line carries a "## description" comment, such as
# "image: ## Build the image". The pattern matches a target name (letters, digits,
# "_", "-") and a colon, then "## " and the text; awk splits each match at
# ":...## " into the name and the description.
.PHONY: help
help:
	@grep --extended-regexp '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'
