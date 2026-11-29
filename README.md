# A.1.8 - Supply-Chain Security of Agent Skill Ecosystems

Input document for ITU-T FG-TIDA work item **A.1.8**, on what a static audit of an agent
skill ecosystem can and cannot establish, and a dated run of that audit over a fixed
sample.

**Status:** submitted to the FG-TIDA secretariat on 28 November 2026 as an input document
for the 1st in-person meeting (Paris, 30 November - 1 December 2026), in Word form.
Offered for discussion; not adopted, not a settled position, and not an ITU-T
Recommendation.

## Contents

| File | What it is |
|---|---|
| `contribution/src/doc/index.rst` | the input document as a reStructuredText package in the FG-TIDA template layout (entry document; chapters under `chapters/`) |
| `contribution/src/doc/chapters/` | the eight chapters, in order, one file each |
| `contribution/src/doc/yaml/example.yaml` | the worked example the note refers to |
| `contribution/README.md` | how the template package is laid out, and how to render it |

## Read it

`.rst` is plain text: any editor opens it. To render the package as a page, the template's
own instructions apply (`contribution/requirements.txt`, `contribution/preview.ps1`); no
network access is needed for the text itself.

## What is not claimed

The run reported here is one dated pass over one fixed sample. It says nothing about
ecosystems it did not observe, and it does not rank vendors or products.

## Run the audit

One command, offline, no dependencies, deterministic, under one second:

```bash
python demo/audit_demo.py              # three-skill fixture
python demo/audit_demo.py <directory>  # your own skill tree
```

The fixture is three skills, not the twelve of 2026-11-17: that run's raw scanner output was not
retained, so the script does not claim to reproduce its "3 findings, 2 of 12" line. What it does
reproduce is the instrument - categories, evidence lines, and the deliberate absence of severity.

## Contact

Xinghua Zhao (Steven Zhao), independent researcher, ORCID iD 0009-0001-0512-1237,
individual capacity, no organisation represented - zhaoxinghua06@126.com

---

This item is part of the FG-TIDA Paris 2026 pack. One-page entry point (30 seconds, then whole → part): https://zhaoxinghua09-cell.github.io/fg-tida-paris-2026/pages/start.html · re-run in one command: https://github.com/zhaoxinghua09-cell/fg-tida-paris-2026/blob/main/RUNBOOK.md
