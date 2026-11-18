

.. _chapter03:

The object under audit
======================

Three properties make this channel different from ordinary software distribution.

First, the payload is instructions. A skill's text is consumed as guidance by the loading agent, so an
instruction that contradicts the operator's policy is executable without being code.

Second, provenance is thin. Skills are published as directories, often without a signed release, and the
consumer verifies by reading rather than by checking a signature.

Third, the load is silent. There is no conventional install event that a host can log, so a poisoned skill
becomes part of an agent's context without an entry in any record the operator maintains.
