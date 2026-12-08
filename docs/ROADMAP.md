# Time Will Tell: roadmap and the prompt for the working agent

Drafted 2026-12-08. Not a record: the decisions it proposes become records only when the author accepts them. Marks: **[read]** seen in a source this session (abstract or extract), **[memory]** recalled, to be checked before use.

*Adapted the same day to the base the author chose (section 7, option 1): the prompt of section 6 follows the rules of `AGENTS.md` in place of the time-matters conventions, as section 7 asks, and section 4 records that the siblings are developed in parallel.*

## 1. The question

Is the randomness of a quantum measurement ignorance of a phase? The outcome of one run would be a function of a phase and of the setting, and quantum probabilities the distribution of that phase. Two candidate phases, both already held by the sibling projects:

- **A. The internal clock of a massive particle**, phase advancing at mc²/h in its rest frame: the rest phase of time-matters (HRCM, D1-071, D1-099), the Compton phase of THEORY-OF-OBJECTIVITY (P1), de Broglie's internal clock of 1924.
- **B. The local phase of the axion field.** In SMASH the axion is the phase of the Peccei–Quinn singlet σ [read]; as dark matter it oscillates everywhere at f = m_a c²/h, a clock shared by every laboratory. DESSERT P10 found that Planck-scale conditions do not fix m_a, so B must be tested across frequencies.

## 2. Refutation conditions, fixed before any result

1. **Locality.** A version where each outcome depends only on variables carried locally (shared background fields included) and on its own setting obeys |S| ≤ 2 (Bell, CHSH), and measured violations end it. It survives only as non-local, or with phase distributions that depend on the settings (measurement dependence), and it must say which.
2. **No content.** A version that reproduces every quantum probability by putting |ψ|² into the phase distribution, and predicts nothing new, is recorded as a reformulation of known physics.
3. **Unobservable phase.** If the phase cannot be observed in principle in any version, it cannot decide an outcome.

These are the three conditions of D-0002, with two additions: shared background fields are named as local variables, and measurement dependence is named as the second escape. The additions, and candidate B, enter as a new decision when the author approves them.

## 3. What the axion version adds, and what it cannot escape

**A cheap test.** If outcomes depend on the local phase of a field oscillating at f, the statistics of a quantum random source carry a modulation at f, and two independent sources share it with a common phase within the coherence time of the field. That is a search in existing data.

| m_a | f = m_a c²/h | period | what can sample it |
|---|---|---|---|
| 10⁻²² eV | 2.4 × 10⁻⁸ Hz | about 1.3 years | a decade of timestamped random bits |
| 10⁻¹⁷ eV | 2.4 × 10⁻³ Hz | about 7 minutes | a randomness beacon at one value a minute |
| 10⁻⁶ eV | 240 MHz | 4 ns | a fast quantum random-number generator, raw stream |
| 50–200 µeV (SMASH) [read] | 12–48 GHz | 20–80 ps | beyond raw streams; needs a dedicated set-up |

**Bell still applies.** A shared background field is a common local hidden variable, and Bell's bound covers it. B survives only if the field also reaches the choice of settings (measurement dependence, the superdeterministic escape). A field present since inflation is older than the window that cosmic Bell tests close with settings chosen by starlight and quasar light [memory]. That is its only route, and then the modulation is its test.

**Novelty.** One web search on 2026-12-08 found axion searches with quantum sensors, and no search for axion-frequency modulation in the outcome statistics of quantum random sources. Novelty: `unknown`.

## 4. Submodules

Under `related/`, fetched one level deep (THEORY-OF-OBJECTIVITY holds several of the others itself; the versions that count are the direct submodules). The siblings are developed in parallel, each in its own repository: a change to one is committed and pushed there, and moving its pointer here is a commit of its own. Check `git submodule status` before relying on what a sibling says.

| Path | URL | Why |
|---|---|---|
| `related/time-matters` | https://github.com/clickbytes/time-matters.git | the lattice walk on which CHSH is computed. `main` was rebuilt from research-boilerplate on 2026-12-08, so this submodule is the one home of HRCM here |
| `related/theory-of-objectivity` | https://github.com/clickbytes/THEORY-OF-OBJECTIVITY.git | candidate A (P1); bounds on ultralight fields and v/Λ_QCD (O6, N7–N10) |
| `related/dessert` | https://github.com/clickbytes/dessert.git | candidate B (P10, SMASH, unfixed axion mass); holds SEED |
| `related/quasars` | https://github.com/clickbytes/quasars.git | cosmic Bell tests: epochs of the quasar light that chose the settings |

Dropped: mass-confusion (paradoxes of scale, not of measurement), SEED (reachable inside dessert). To check: time-matters-paradox-studies, kept only if it treats measurement paradoxes (tunnelling time, time of arrival).

## 5. Roadmap

Each phase ends with a decision record.

**Phase 0. Base and formulation** (the author's part)
- Choose the base of the repository (section 7). *Done: option 1.*
- Approve the formulation and the three conditions of section 2, with B added as a second candidate.

**Phase 1. Constraints that can end versions by reasoning**
- CHSH in the walk; the minimal escape and its class.
- Observability of the phase (Wolf et al. 2011).
- What the cosmic Bell tests exclude for a common cause, and whether a field present since inflation falls outside it.

**Phase 2. The Born rule**
- For each surviving version: does the phase distribution relax to one that gives |ψ|², and on what time scale (Valentini's quantum equilibrium [memory])? A version with the Born rule put in by hand is a reformulation (condition 2).

**Phase 3. The axion-phase model, sealed before any data**
- p(t) = p₀ [1 + ε cos(2π f t + δ)]; the analysis plan with data sets, frequency grid, look-elsewhere correction, coherence between two independent sources, detection threshold; its hash committed before any data is read.

**Phase 4. The data test**
- Either a candidate line coherent across two independent sources, or a bound ε(f) over the accessible band. A null result is a bound on a coupling that may not have been bounded before.

**Phase 5. Return to the siblings**
- AVED: hand it the bound on ε(f) for its axion-mass record. What the bound says about the residents of the desert is AVED's question, not this repository's.
- THEORY-OF-OBJECTIVITY: an oscillating field that moves outcome statistics would also move v/Λ_QCD; compare with O6 and N7–N10.
- quasars: the epochs of the cosmic Bell tests.
- Report the outcome to the umbrella repository.

## 6. The prompt for the working agent

Paste everything between the lines.

---

# Task: can a phase decide a quantum outcome?

You work in the GitHub repository clickbytes/time-will-tell. Its `main` holds the research-boilerplate form of this project: records (claims, questions, decisions, sources, tasks, iterations), a validator, and the sibling repositories as submodules under `related/`.

## 0. Before anything
1. Read `AGENTS.md`, then `build/BRIEF.md`, `HYPOTHESIS.md`, `docs/ROADMAP.md`, then this prompt. Follow the repository's own rules for claims, records, iterations, tests and commits; the procedures are the skills under `.claude/skills/` (`record`, `iteration`, `version-bump`, `integrate-review`). Where this prompt and those files disagree, the files win; say so in your report.
2. Work in the open iteration on its branch `version/0.Y`, or on a branch `research/phase-and-outcome` that enters it. Make records with `python research.py new KIND "TITLE"`; reserve identifiers on the version branch before parallel branches make records. Never push to `main`, never force-push, never reword a claim, never delete or renumber a record. The siblings under `related/` are developed in their own repositories: change one only there, and move its pointer here in a commit of its own; fetch them one level deep only.
3. Repository text is English.

## 1. The question
Is the randomness of a quantum measurement ignorance of a phase? The outcome of one run would be a function of a phase and of the setting, and quantum probabilities the distribution of that phase. Two candidate phases:
- A. The internal clock of a massive particle, phase advancing at mc²/h in its rest frame: the rest phase of time-matters (D1-071, D1-099), the Compton phase of THEORY-OF-OBJECTIVITY (P1), de Broglie's internal clock of 1924.
- B. The local phase of the axion field. In SMASH the axion is the phase of the Peccei–Quinn singlet σ; as dark matter it oscillates everywhere at f = m_a c²/h. DESSERT P10 found that Planck-scale conditions do not fix m_a, so B must be tested across frequencies, not at one value.

## 2. Refutation conditions: fixed before any computation, never reworded after
They are D-0002. If the author has approved the extension of section 2 of the roadmap (shared background fields, measurement dependence, candidate B), it is a later decision; otherwise propose it as one and do not compute against the unapproved wording.
1. Locality: a version where each outcome depends only on variables carried locally (shared background fields included) and on its own setting obeys |S| ≤ 2 (Bell, CHSH). Measured violations end it. It survives only as non-local, or with phase distributions that depend on the settings (measurement dependence). It must say which.
2. No content: a version that reproduces every quantum probability by putting |ψ|² into the phase distribution, and predicts nothing new, is recorded as a reformulation of known physics.
3. Unobservable phase: if the phase cannot be observed in principle in any version, it cannot decide an outcome.

## 3. Do, in this order. Stop at each ⛔ and report.
1. Literature first, each a source record with its reading level (fulltext / abstract / extract / secondary / not read), every reference checked, not recalled: Bell 1964; de Broglie 1924; Valentini 1991 (quantum equilibrium); 't Hooft 2016 (cellular automaton); Hall 2010 on relaxing measurement independence (how much is needed to reproduce the singlet; a small fraction of a bit is recalled, verify); Wolf et al. 2011, CQG 28, 145017 (Compton-phase observability); Ballesteros, Redondo, Ringwald, Tamarit 2017, PRL 118, 071802 (SMASH, axion 50–200 µeV); Catillon et al. 2008, Found. Phys. 38, 659 and its critics (arXiv:1403.4580, arXiv:1409.0888); the cosmic Bell tests with stars and quasars (Handsteiner et al. 2017; Rauch et al. 2018; verify). Then search, describing the queries: has anyone looked for dark-matter-frequency modulation in the outcome statistics of quantum random sources?
2. CHSH in the walk (Q-0002). Take the two-particle walk of time-matters, give each excitation a phase φ, define outcomes as a fixed function of (φ, local setting). Write the prediction in the iteration record BEFORE computing (expected: S ≤ 2 for every local rule), and commit it on its own. Compute S over the phase ensemble for the standard settings, and the quantum value for an entangled pair in the same walk (expected 2√2). Code with a fixed seed, listed in the analysis guide, with tests; `python build.py --test` green.
3. The minimal escape. Find the smallest change that reaches 2√2 and classify it: non-local (outcome depends on the far setting), or measurement-dependent (ρ(φ|a,b)); for the latter, compute the mutual information between phase and settings it needs and compare with Hall 2010. ⛔ Report: which candidates survive condition 1, and in which form.
4. Observability (condition 3, Q-0005): from Wolf et al. at full text, list the versions in which the phase is observable and the constraint each then meets. ⛔ Report.
5. Candidate B model, sealed before data. p(t) = p₀ [1 + ε cos(2π f t + δ)] for the probability of a given outcome. Write the analysis plan: data sets, frequency grid, look-elsewhere correction, coherence requirement between two independent sources (common f and phase within the field's coherence time), detection threshold. Commit it with its SHA-256 recorded before reading any data. ⛔ Stop: the author approves the plan before any data is read.
6. Do not start the data analysis in this task. List candidate data sets (randomness beacons, archived quantum random-number streams), and for each check and record: is the entropy quantum, are the timestamps reliable, what band of f it reaches (Nyquist and record length), licence.

## 4. Rules
- Assumed apart from derived; every assumption is a claim of type assumption.
- Novelty recorded honestly; almost everything here has precedents. Never claim priority.
- No parameter introduced only to obtain an expected result. Negative results are results.
- Every number from runnable code with a fixed seed and a test; every theorem with a written proof.
- Scope: nothing in this task changes HYPOTHESIS.md; a reformulation is the author's decision.
- `python build.py --check` before every commit.

## 5. Hand back, in this order
1. What was decided: S for local rules, the quantum S, the minimal escape and its class.
2. What survives of A and B, against each of the three conditions.
3. The reading table: full reference, level read, what it states, whether it already contains a result.
4. The prior-work search for B, with queries.
5. The sealed analysis plan with its hash, and the table of candidate data sets.
6. What remains open, each with the first calculation that would decide it.
7. One recommended next step, and why it comes first.

---

## 7. The base of the repository: decided

Until 2026-12-08 `main` of clickbytes/time-will-tell held a copy of the full history of time-matters, and the boilerplate draft (formulation, three conditions, claims C-0001..C-0004, questions Q-0002..Q-0005, ten sources) was a separate history; the two shared no commit. The options were:

1. **Boilerplate base.** Replace `main` with the boilerplate draft, add time-matters as a submodule. Cost: a force push over the copy.
2. **Time-matters base.** Keep the copy and work as direction D6. Cost: two repositories with the same history.
3. **Both, apart.** Push the boilerplate draft to a branch for review, decide later.

**The author chose option 1 on 2026-12-08.** `main` now starts from research-boilerplate; the former `main` is kept on the branch `archive/hrcm-main`, and time-matters is a submodule under `related/`.
