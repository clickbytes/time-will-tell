# Time Will Tell

[![ci](https://github.com/clickbytes/time-will-tell/actions/workflows/ci.yml/badge.svg)](https://github.com/clickbytes/time-will-tell/actions/workflows/ci.yml)
[![document](https://github.com/clickbytes/time-will-tell/actions/workflows/document.yml/badge.svg)](https://github.com/clickbytes/time-will-tell/actions/workflows/document.yml)
[![release](https://img.shields.io/github/v/release/clickbytes/time-will-tell?label=release)](https://github.com/clickbytes/time-will-tell/releases/latest)

**Status: a research programme, not a confirmed theory.** Unpublished and not peer reviewed. This repository states one question, fixes in advance what would end each answer to it, and says of every statement whether it is assumed, reported by a source, derived here or open.

**Read it as one document:** [HTML](https://clickbytes.github.io/time-will-tell/) · [PDF](https://clickbytes.github.io/time-will-tell/paper.pdf) · [all releases](https://github.com/clickbytes/time-will-tell/releases). The document is assembled from [`manuscript/`](manuscript/) and the records, and rebuilt on every push to `main` after the validator and every test suite pass.

**Where things stand:** [`build/BRIEF.md`](build/BRIEF.md) (the state on one page, leading with what was overturned) · [`HYPOTHESIS.md`](HYPOTHESIS.md) (the formulation) · [`build/PLAN.md`](build/PLAN.md) (the tree of the work, drawn from the records) · [`docs/ROADMAP.md`](docs/ROADMAP.md) (the order of work).

Author: Paweł Potępa (clickbytes).

## The idea

<!-- statement -->

## What would end it

<!-- refutation -->

## At a glance

Every claim of the project, with its standing: ✅ checked, computed, reproduced or derived here · 📌 assumed · 📥 reported by a source and not recomputed here · ⚖ open · ✗ refuted · ⊘ withdrawn. Novelty is `known`, `reformulation`, `new` (not found in a search the record describes) or `unknown` (no search yet). A refuted claim stays in the table.

<!-- glance -->

## State

<!-- state -->

## What is happening now

<!-- now -->

## What has been overturned

<!-- overturned -->

## What is open, and who has to move it

<!-- open -->

## Chapters

The paper, [`build/paper.md`](build/paper.md), in reading order. Prose in a chapter explains and connects; it never adds a claim, and its tables are rendered from the records.

<!-- chapters -->

## Recent versions

<!-- versions -->

## Run it

```sh
git clone --recurse-submodules https://github.com/clickbytes/time-will-tell
cd time-will-tell
python init.py                          # once per clone: installs the commit gate and validates
python build.py --check                 # before a commit: validate, compare the generated files
python build.py --test                  # before a version: every test suite
python build.py                         # records -> README.md, build/BRIEF.md, build/paper.md
python tools/render.py build/paper.md   # optional: the paper as HTML and PDF, locally
```

Nothing needs installing: the framework runs on the Python standard library. Each number is produced by a command listed in the [analysis guide](analysis/README.md). `python research.py context ID` prints one record and what it rests on; `python research.py check ID` runs the tests a claim names as its evidence.

## How it is published

```mermaid
flowchart LR
  rec["records<br/>claims, questions, decisions, sources"] --> build["python build.py<br/>README, BRIEF, paper"]
  ms["manuscript/"] --> build
  build --> push["git push"]
  push --> ci["ci.yml<br/>validator + every test suite"]
  push --> doc["document.yml<br/>the paper as PDF, HTML, MD"]
  doc --> art["workflow artifact<br/>(preview of the branch)"]
  doc -- "main" --> latest["release document-latest<br/>+ GitHub Pages"]
  merge["merge of version/0.Y<br/>into main"] --> rel["release.yml<br/>tag v0.Y.Z"]
```

Nothing is published unless the validator and every test suite pass. Each document carries the commit it was built from.

## Related projects

The sibling repositories are git submodules under [`related/`](related/). They are developed in parallel, each in its own repository; a change to one is made there, and its pointer here is moved by a commit of its own.

| Project | What it holds | What this project takes from it |
|---|---|---|
| [time-matters](https://github.com/clickbytes/time-matters) (HRCM) | units, clocks and histories | the rest phase of a carrier, and the lattice walk in which the phase is put to Bell's test |
| [THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/THEORY-OF-OBJECTIVITY) | the general theory of objectivity | the Compton phase that counts proper time, and the bounds on ultralight fields |
| [DESSERT](https://github.com/clickbytes/dessert) | what the Planck-scale condition on the Higgs quartic assumes about the desert | the scale of the axion mass, which those conditions leave free |
| [Quasars](https://github.com/clickbytes/quasars) | an atlas of quasars | the epochs of the light that cosmic Bell tests use to choose their settings |

## Layout

```text
time-will-tell/
├── README.md              this page, generated from tools/readme-template.md and the records
├── HYPOTHESIS.md          the current formulation: statement, assumptions, what would refute it
├── AGENTS.md              how to work here; read it before changing anything
├── claims/                one claim per file: statement, evidence, alternative, what would end it
├── questions/             where the thinking forks, and what would close each fork
├── decisions/             reformulations, criteria and falsifiers, fixed before the results they judge
├── sources/               one publication per file, with how far it was read
├── tasks/  iterations/    what is owed, and each question taken from a prediction to a decision
├── unreachable_sources/   every source that could not be fetched: what was tried, what came back, what is needed
├── manuscript/            the chapters of the paper; ORDER.txt is the reading order
├── analysis/  data/       the scripts behind every number, and their inputs
├── docs/                  FRAMEWORK.md (why the rules), ROADMAP.md (the order of work)
├── build/                 generated: BRIEF.md, paper.md
├── related/               the sibling repositories (git submodules, developed in parallel)
├── tools/                 validator, generator, release, renderer; document.css, pdf-header.tex
├── tests/                 the validator and the tools
└── .github/workflows/     ci.yml, document.yml, release.yml, findings.yml
```

## Rules

Assumed and derived are kept apart. Evidence is append-only; a claim changes status and is never reworded to earn one. A negative result is kept. A prediction is written before its result. Nothing is called new without a literature search that is described. No parameter is introduced only to fit an expected result. Records are not deleted. Anyone, human or agent, who changes anything here reads [`AGENTS.md`](AGENTS.md) first; the reasons for the rules are in [`docs/FRAMEWORK.md`](docs/FRAMEWORK.md).

## Citing and licence

[`CITATION.cff`](CITATION.cff). Cite the tag you read, not the branch. Text and code are under open licences; both texts are in [`LICENSES/`](LICENSES/).
