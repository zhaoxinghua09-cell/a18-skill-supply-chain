.. _chapter-overview:

Supply-Chain Security of Agent Skill Ecosystems: What a Static Audit Sees
================================================================================

Abstract
--------

An agent skill is a manifest, a prompt and often executable assets, and the agent that loads it acts on all three; a poisoned skill is therefore a supply-chain attack on every agent that loads it. This contribution states what a static audit of a skill ecosystem can establish, reports a dated run over a fixed sample of twelve skills, and separates the findings a scanner produced from the conclusions it cannot support.

History
-------

+---------+--------------------------------------------+----------+-------------+---------------+
| Version | Document                                   | Approval | Focus Group | Working Group |
+=========+============================================+==========+=============+===============+
| 0.1.0   | Supply-Chain Security of Agent Skill       | —        | TIDA        | WG1 (CDRA)    |
|         | Ecosystems: What a Static Audit Sees       |          |             |               |
+---------+--------------------------------------------+----------+-------------+---------------+
| 0.2     | Supply-Chain Security of Agent Skill       | —        | TIDA        | WG1 (CDRA)    |
|         | Ecosystems: What a Static Audit Sees       |          |             |               |
+---------+--------------------------------------------+----------+-------------+---------------+
Authors
-------

.. list-table::
    :header-rows: 1
    :widths: 30 40 30

    * - Name
      - Affiliation
      - Contact
    * - Steven Zhao
      - Independent expert (individual participant), ORCID 0009-0001-0512-1237
      - zhaoxinghua07@126.com

Keywords
--------

agentic AI, supply chain, skill ecosystem, prompt injection, static audit, gap analysis

Foreword
--------

This contribution is offered to the ITU-T Focus Group on Trust and Identity for
Humans and Agentic AI as input to its work. It states a position and proposes
interfaces; it does not assert consensus, and it does not claim that any element
has been adopted. Where the text refers to published material, that material is
identified in the body so that a reader can check the source rather than take the
summary on trust. Participation follows the ITU-T and FG-TIDA participation,
conduct and intellectual property rights rules.

This note is one of a set. FG-TIDA-WG1-004 states the lifecycle into
which a loaded skill enters, and FG-TIDA-WG0-004 measures the same twelve
skills with a six-dimension score; the two notes cross-check each other's
counts.

DataTracker record: FG-TIDA-WG1-006, Version 0.2, State Submitted. Version history is recorded in the History table above.

Note
----

This document is an individual contribution submitted to FG-TIDA Working Group 1. Nothing in this document records a working-group position or an approval.

Contents
--------

.. toctree::
    :maxdepth: 3
    :numbered:

    chapters/00_scope
    chapters/01_summary
    chapters/02_what_a_1_8_asks_and_what_this_note_answe
    chapters/03_the_object_under_audit
    chapters/04_what_a_static_audit_can_establish
    chapters/05_a_dated_run_over_a_fixed_sample
    chapters/06_mapping_to_the_terms_of_reference
    chapters/07_request_to_the_focus_group
    chapters/08_limits_and_what_is_not_claimed
