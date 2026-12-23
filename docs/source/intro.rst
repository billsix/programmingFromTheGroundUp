..
   Copyright 2002 Jonathan Bartlett

   Permission is granted to copy, distribute and/or modify this
   document under the terms of the GNU Free Documentation License,
   Version 1.1 or any later version published by the Free Software
   Foundation; with no Invariant Sections, with no Front-Cover Texts,
   and with no Back-Cover Texts.  A copy of the license is included in fdl.xml

Introduction
============

Welcome to Programming
----------------------

.. index::
   single: programming

I love programming. I enjoy the challenge to not only make a working
program, but to do so with style. Programming is like poetry. It conveys
a message, not only to the computer, but to those who modify and use
your program. With a program, you build your own world with your own
rules. You create your world according to your conception of both the
problem and the solution. Masterful programmers create worlds with
programs that are clear and succinct, much like a poem or essay.

One of the greatest programmers, Donald Knuth, describes programming not
as telling a computer how to do something, but telling a person how they
would instruct a computer to do something. The point is that programs
are meant to be read by people, not just computers. Your programs will
be modified and updated by others long after you move on to other
projects. Thus, programming is not as much about communicating to a
computer as it is communicating to those who come after you. A
programmer is a problem-solver, a poet, and an instructor all at once.
Your goal is to solve the problem at hand, doing so with balance and
taste, and teach your solution to future programmers. I hope that this
book can teach at least some of the poetry and magic that makes
computing exciting.

Most introductory books on programming frustrate me to no end. At the
end of them you can still ask "how does the computer really work?" and
not have a good answer. They tend to pass over topics that are difficult
even though they are important. I will take you through the difficult
issues because that is the only way to move on to masterful programming.
My goal is to take you from knowing nothing about programming to
understanding how to think, write, and learn like a programmer. You
won't know everything, but you will have a background for how everything
fits together. At the end of this book, you should be able to do the
following:

-  Understand how a program works and interacts with other programs

-  Read other people's programs and learn how they work

-  Learn new programming languages quickly

-  Learn advanced concepts in computer science quickly

I will not teach you everything. Computer science is a massive field,
especially when you combine the theory with the practice of computer
programming. However, I will attempt to get you started on the
foundations so you can easily go wherever you want afterwards.

There is somewhat of a chicken and egg problem in teaching programming,
especially assembly language. There is a lot to learn - it is almost too
much to learn almost at all at once. However, each piece depends on all
the others, which makes learning it a piece at a time difficult.
Therefore, you must be patient with yourself and the computer while
learning to program. If you don't understand something the first time,
reread it. If you still don't understand it, it is sometimes best to
take it by faith and come back to it later. Often after more exposure to
programming the ideas will make more sense. Don't get discouraged. It's
a long climb, but very worthwhile.

At the end of each chapter are three sets of review exercises. The first
set is more or less regurgitation - they check to see if can you give
back what you learned in the chapter. The second set contains
application questions - they check to see if you can apply what you
learned to solve problems. The final set is to see if you are capable of
broadening your horizons. Some of these questions may not be answerable
until later in the book, but they give you some things to think about.
Other questions require some research into outside sources to discover
the answer. Still others require you to simply analyze your options and
explain a best solution. Many of the questions don't have right or wrong
answers, but that doesn't mean they are unimportant. Learning the issues
involved in programming, learning how to research answers, and learning
how to look ahead are all a major part of a programmer's work.

If you have problems that you just can't get past, there is a mailing
list for this book where readers can discuss and get help with what they
are reading. The address is ``pgubook-readers@nongnu.org``. This mailing
list is open for any type of question or discussion along the lines of
this book. You can subscribe to this list by going to
http://mail.nongnu.org/mailman/listinfo/pgubook-readers.

.. admonition:: Out of Date
   :class: note

   The page for this mailing list has moved to
   https://lists.nongnu.org/mailman/listinfo/pgubook-readers. As of 2026
   the list still exists but is very quiet, so you may wait a long time
   for an answer. Its old messages are still worth searching.

   *Added in 2026 by Bill Six and Claude.*

If you are thinking of using this book for a class on computer
programming but do not have access to Linux computers for your students,
I highly suggest you try to find help from the K-12 Linux Project. Their
website is at http://www.k12linux.org/ and they have a helpful and
responsive mailing list available.

.. admonition:: Out of Date
   :class: note

   The K-12 Linux Project is no longer active, and its website is gone.
   A school no longer needs special machines to teach this book. Linux
   can be started from a USB stick without changing the computer, or run
   in a window inside Windows or macOS with a program called a virtual
   machine. Both ways are free. The computer must have an Intel or AMD
   type of processor.

   *Added in 2026 by Bill Six and Claude.*

About This Edition
------------------

The first version of this book is from 2004, and computers have changed
since then. The original words have been left as they were. Where
something is no longer true, a box titled "Out of Date" follows it, with
what is true in 2026. Those boxes were written by Bill Six and Claude,
an AI model.

A few statements were mistakes from the start, and these have been
corrected without a mark in the text:

-  In :ref:`firstprogs`, ``.int`` takes up four storage locations for
   each number, not two.

-  In the chapter on robust programs, the test for a file that could not
   be opened jumps with ``jge``, not ``jl``.

-  In the chapter on code libraries, the command that shows the symbols
   of a library is ``objdump -T``, not ``objdump -R``.

-  In the chapter on intermediate memory topics, ``pushl`` moves %esp
   before it stores the value, not after.

-  In the same chapter, the ``brk`` system call does not return zero when
   it fails, and does not round the break up. The memory manager in
   ``alloc.s`` now notices when there is no more memory.

-  In the appendix on C, the ``while`` loop ends with ``jle``, not
   ``jge``.

-  In the appendix on instructions, the instructions that move data or
   jump do not change the flags, and the first volume of the Intel manual
   is *Basic Architecture*.

-  In the appendix on GDB, ``print/x $eax`` is the command that prints in
   hexadecimal, and LLDB needs the name of the source file to set a
   breakpoint at a line.

Your Tools
----------

.. index::
   single: GNU/Linux

This book teaches assembly language for x86 processors and the GNU/Linux
operating system. Therefore we will be giving all of the examples using
the GNU/Linux standard GCC tool set. If you are not familiar with
GNU/Linux and the GCC tool set, they will be described shortly. If you
are new to Linux, you should check out the guide available at
http://rute.sourceforge.net/ [1]_ What I intend to show you is more
about programming in general than using a specific tool set on a
specific platform, but standardizing on one makes the task much easier.

Those new to Linux should also try to get involved in their local
GNU/Linux User's Group. User's Group members are usually very helpful
for new people, and will help you from everything from installing Linux
to learning to use it most efficiently. A listing of GNU/Linux User's
Groups is available at http://www.linux.org/groups/

.. admonition:: Out of Date
   :class: note

   Both of these addresses have stopped working. A good free replacement
   for the guide is *The Linux Command Line* by William Shotts, at
   https://linuxcommand.org/tlcl.php. There is no longer one central
   list of user groups; search for "Linux user group" with the name of
   your town, or use the forum of the distribution you install.

   *Added in 2026 by Bill Six and Claude.*

All of these programs have been tested using Red Hat Linux 8.0, and
should work with any other GNU/Linux distribution, too. [2]_ They will
not work with non-Linux operating systems such as BSD or other systems.
However, all of the *skills* learned in this book should be easily
transferable to any other system.

.. admonition:: Out of Date
   :class: note

   Red Hat Linux 8.0 came out in 2002 and is no longer available. The
   programs in this edition were run on Fedora 45 in 2026. Linux for PCs
   is now 64-bit, while this book teaches the older 32-bit instructions,
   which 64-bit Intel and AMD processors can still run. That is why the
   commands in this edition have extra options such as ``--32``. The
   processors that will not work with this book are now mostly ARM ones,
   which are found in Apple's newer Macs, in the Raspberry Pi and in
   most telephones.

   *Added in 2026 by Bill Six and Claude.*

.. index::
   single: GNU/Linux

If you do not have access to a GNU/Linux machine, you can look for a
hosting provider who offers a Linux *shell account*, which is a
command-line only interface to a Linux machine. There are many low-cost
shell account providers, but you have to make sure that they match the
requirements above (i.e. - Linux on x86). Someone at your local
GNU/Linux User's Group may be able to give you one as well. Shell
accounts only require that you already have an Internet connection and a
telnet program. If you use Windows, you already have a telnet client -
just click on ``start``, then ``run``, then type in ``telnet``. However,
it is usually better to download PuTTY from
http://www.chiart.greenend.co.uk/~sgtatham/putty/ because Windows'
telnet has some weird problems. There are a lot of options for the
Macintosh, too. NiftyTelnet is my favorite.

.. index::
   single: GNU/Linux
   single: Knoppix

If you don't have GNU/Linux and can't find a shell account service, then
you can download Knoppix from http://www.knoppix.org/ Knoppix is a
GNU/Linux distribution that boots from CD so that you don't have to
actually install it. Once you are done using it, you just reboot and
remove the CD and you are back to your regular operating system.

.. admonition:: Out of Date
   :class: note

   Do not use telnet: it sends your password over the network where
   others can read it. Its replacement is called ssh. Windows, macOS and
   Linux all have an ``ssh`` command, and PuTTY is at
   https://www.chiark.greenend.org.uk/~sgtatham/putty/ (the address
   above is wrong). You may not need a remote account at all. On Windows
   you can install Linux beside your other programs with the Windows
   Subsystem for Linux
   (https://learn.microsoft.com/en-us/windows/wsl/install), and most
   distributions can now be started from a USB stick without installing
   them.

   *Added in 2026 by Bill Six and Claude.*

.. index::
   single: GNU/Linux
   single: GCC

So what is GNU/Linux? GNU/Linux is an operating system modeled after
UNIX. The GNU part comes from the `GNU
Project <http://www.gnu.org/>`__\  [3]_, which includes most of the
programs you will run, including the GCC tool set that we will use to
program with. The GCC tool set contains all of the programs necessary to
create programs in various computer languages.

.. index::
   single: Linux
   single: kernel

Linux is the name of the *kernel*. The kernel is the core part of an
operating system that keeps track of everything. The kernel is both a
fence and a gate. As a gate, it allows programs to access hardware in a
uniform way. Without the kernel, you would have to write programs to
deal with every device model ever made. The kernel handles all
device-specific interactions so you don't have to. It also handles file
access and interaction between processes. For example, when you type,
your typing goes through several programs before it hits your editor.
First, the kernel is what handles your hardware, so it is the first to
receive notice about the key press. The keyboard sends in *scancodes* to
the kernel, which then converts them to the actual letters, numbers, and
symbols they represent. If you are using a windowing system (like
Microsoft Windows or the X Window System), then the windowing system
reads the key press from the kernel, and delivers it to whatever program
is currently in focus on the user's display.

.. code-block:: none
   :caption: How the computer processes keyboard signals

   Keyboard -> Kernel -> Windowing system -> Application program

.. index::
   single: kernel

The kernel also controls the flow of information between programs. The
kernel is a program's gate to the world around it. Every time that data
moves between processes, the kernel controls the messaging. In our
keyboard example above, the kernel would have to be involved for the
windowing system to communicate the key press to the application program.

As a fence, the kernel prevents programs from accidentally overwriting
each other's data and from accessing files and devices that they don't
have permission to. It limits the amount of damage a poorly-written
program can do to other running programs.

.. index::
   single: kernel
   single: Linux

In our case, the kernel is Linux. Now, the kernel all by itself won't do
anything. You can't even boot up a computer with just a kernel. Think of
the kernel as the water pipes for a house. Without the pipes, the
faucets won't work, but the pipes are pretty useless if there are no
faucets. Together, the user applications (from the GNU project and other
places) and the kernel (Linux) make up the entire operating system,
GNU/Linux.

.. index::
   single: machine language

For the most part, this book will be using the computer's low-level
assembly language. There are essentially three kinds of languages:

.. index::
   single: high-level languages
   single: Assembly Language

Machine Language
   This is what the computer actually sees and deals with. Every command
   the computer sees is given as a number or sequence of numbers.

Assembly Language
   This is the same as machine language, except the command numbers have
   been replaced by letter sequences which are easier to memorize. Other
   small things are done to make it easier as well.

High-Level Language
   High-level languages are there to make programming easier. Assembly
   language requires you to work with the machine itself. High-level
   languages allow you to describe the program in a more natural
   language. A single command in a high-level language usually is
   equivalent to several commands in an assembly language.

In this book we will learn assembly language, although we will cover a
bit of high-level languages. Hopefully by learning assembly language,
your understanding of how programming and computers work will put you a
step ahead.

.. [1]
   This is quite a large document. You certainly don't need to know
   everything to get started with this book. You simply need to know how
   to navigate from the command line and how to use an editor like
   ``pico``, ``emacs``, or ``vi`` (or others).

.. [2]
   By "GNU/Linux distribution", I mean an x86 GNU/Linux distribution.
   GNU/Linux distributions for the Power Macintosh, the Alpha processor,
   or other processors will not work with this book.

.. [3]
   The GNU Project is a project by the Free Software Foundation to
   produce a complete, free operating system.
