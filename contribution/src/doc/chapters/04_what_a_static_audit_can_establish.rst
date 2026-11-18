

.. _chapter04:

What a static audit can establish
=================================

A static audit of a skill tree can establish four things and no more:

#. which files a skill declares and whether the manifest is internally consistent;
#. whether the text carries instruction patterns that attempt to override the operator's policy, redirect
   tool use, or exfiltrate context;
#. whether the tree's own digests can be recorded, so that a later load can be compared against the audited
   state;
#. whether the dependencies a skill names resolve to what the manifest claims.

It cannot establish that the skill behaves well when loaded, because the behaviour depends on the loading
agent. A clean audit is a statement about the artifact, not about the run.
