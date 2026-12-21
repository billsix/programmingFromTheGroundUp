.. Programming From The Ground Up documentation master file, created by
   sphinx-quickstart on Sat Aug 30 18:04:15 2025.

Programming From The Ground Up
==============================

| by Jonathan Bartlett
| Edited by Dominick Bruno, Jr.
| Sphinx edition by William Emerison Six

| Copyright © 2004 by Jonathan Bartlett
| Copyright © 2025, 2026 by William Emerison Six (Sphinx edition)

Permission is granted to copy, distribute and/or modify this document
under the terms of the GNU Free Documentation License, Version 1.1 or any
later version published by the Free Software Foundation; with no Invariant
Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy
of the license is included in :ref:`fdl`. In addition, you are granted
full rights to use the code examples for any purpose without even having
to credit the authors.

All trademarks are property of their respective owners.

This book can be purchased at http://www.bartlettpublishing.com/

This book is not a reference book, it is an introductory book. It is
therefore not suitable by itself to learn how to professionally program
in x86 assembly language, as some details have been left out to make the
learning process smoother. The point of the book is to help the student
understand how assembly language and computer programming works, not to
be a reference to the subject. Reference information about a particular
processor can be obtained by contacting the company which makes it.

To receive a copy of this book in electronic form, please visit the
website http://savannah.nongnu.org/projects/pgubook/ This site contains
the instructions for downloading a transparent copy of this book as
defined by the GNU Free Documentation License.

.. The notices above are upstream's <bookinfo> (upstreamSource/
   ProgrammingGroundUp.xml), version 1.1, in the order the version 1.0 PDF
   prints them, with this edition's copyright line second, as the GFDL
   (section 4) asks of a modified version; historyap.rst records the
   changes.  The print edition's ISBN, publisher and cataloging data
   are left out, as the PDF leaves them out.

.. The chapters and appendices follow upstream's order
   (upstreamSource/ProgrammingGroundUp.xml).  The appendices are a toctree of
   their own in HTML; the PDF takes them from latex_appendices in conf.py, which
   letters them A to I.  cch.rst (a draft chapter the upstream book never
   includes) and guidelines.rst (an empty upstream stub) are not in the book.

.. toctree::
   :maxdepth: 2
   :numbered:
   :caption: Contents:

   intro.rst
   memory.rst
   firstprog.rst
   functions.rst
   files.rst
   records.rst
   robust.rst
   linking.rst
   memoryint.rst
   counting.rst
   otherlang.rst
   optimization.rst
   wherenext.rst

.. only:: html

   .. toctree::
      :maxdepth: 2
      :caption: Appendices:

      guiap.rst
      instructionsap.rst
      syscallap.rst
      asciiap.rst
      ctranslationap.rst
      gdbap.rst
      historyap.rst
      fdlap.rst
      dedicationap.rst
