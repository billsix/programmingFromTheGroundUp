.. Programming From The Ground Up documentation master file, created by
   sphinx-quickstart on Sat Aug 30 18:04:15 2025.

Programming From The Ground Up
==============================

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
