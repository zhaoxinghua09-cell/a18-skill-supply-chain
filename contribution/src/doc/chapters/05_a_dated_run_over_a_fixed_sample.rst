

.. _chapter05:

A dated run over a fixed sample
===============================

The sample is the first twelve skill directories, by name, in one local skill root: twelve skills, one date
(2026-11-17), two tools run against each. Results as produced:

.. list-table::
    :header-rows: 1

    * - Measure
      - Result
    * - Skills scanned
      - 12
    * - Findings reported by the supply-chain scanner
      - 3
    * - Skills carrying at least one finding
      - 2 of 12
    * - Skills below the quality threshold used in the companion metric note
      - 5 of 12


The three findings were reported against two skills; the scanner's output schema carries a category per
finding but no severity field, so this note does not assign severity of its own. Nothing in the run indicates
that either flagged skill is malicious; a pattern match is a reason to read the file, not a verdict.
