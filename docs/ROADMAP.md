# Time Will Tell: roadmap and the prompt for the next agent

Drafted 2026-12-08. Not a record: the decisions it proposes become records (`decisions/`, `questions/`) only when the author accepts them. Marks: **[read]** seen in a source this session (abstract or extract), **[memory]** recalled, to be checked before use.

## 1. The question, in one paragraph

Is the randomness of a quantum measurement ignorance of a phase? Two candidate phases are on the table, and the sibling projects already hold both:

- **the internal clock of the particle**, phase advancing at mc²/h: the rest phase of time-matters (HRCM) and the Compton phase of THEORY-OF-OBJECTIVITY (P1);
- **the axion field**, which in SMASH is literally a phase: the angular part of the complex singlet σ whose vacuum value breaks Peccei–Quinn symmetry [read: in SMASH the phase of σ becomes the Nambu–Goldstone boson that acts as the axion]. As dark matter it is a classical field oscillating everywhere at m_a c²/h: a cosmic clock that every laboratory shares.

The project asks whether either phase can decide single outcomes, what that would predict that quantum mechanics does not, and whether any data already rule it out.

## 2. What the axion version adds, and what it cannot escape

**Adds a test that costs almost nothing.** If outcomes depend on the local phase of a background field oscillating at f = m_a c²/h, the statistics of a quantum random source should carry a modulation at f, and two separate sources should share it with a common phase within the coherence length of the field. That is a search in existing data, not a new experiment.

| m_a | f = m_a c²/h | period | what can sample it |
|---|---|---|---|
| 10⁻²² eV | 2.4 × 10⁻⁸ Hz | about 1.3 years | a decade of timestamped random bits |
| 10⁻¹⁷ eV | 2.4 × 10⁻³ Hz | about 7 minutes | a randomness beacon at one value a minute |
| 10⁻⁶ eV | 240 MHz | 4 ns | a fast quantum random-number generator, raw stream |
| 50–200 µeV (SMASH) | 12–48 GHz | 20–80 ps | beyond raw streams; needs a dedicated set-up |

The QCD axion of SMASH [read: 50 µeV ≲ m_A ≲ 200 µeV] sits at the hard end. The cheap test reaches axion-like fields far lighter. DESSERT P10 found that the Planck-scale conditions do not fix the axion mass, so a scan over f is required, not a single frequency.

**Cannot escape Bell.** A background field shared by both wings of a Bell test is a common local hidden variable. Bell's theorem already allows shared variables and still bounds |S| ≤ 2. The axion version survives only if the field also reaches the choice of settings: measurement dependence, the superdeterministic escape. A cosmic field present since inflation is a natural physical carrier for that escape, and it is older than the window that cosmic Bell tests close (setting choices from distant stars and quasars, [memory] Handsteiner et al. 2017; Rauch et al. 2018). That is the honest status: possible only as superdeterminism, and then testable only through the modulation of section 2.

**Novelty.** One web search on 2026-12-08 found axion searches with quantum sensors, not a search for axion-frequency modulation in the outcome statistics of quantum random sources. Novelty: `unknown` until a described search says more.

## 3. Roadmap

Each phase ends with a decision record. Refutation conditions are fixed before the work they judge.

**Phase 0. Base and formulation** (the author's part)
- Choose the base of the repository (see section 5).
- Approve D-0002, extended by a decision that adds the axion version as a second candidate phase, with its refutation condition: *no modulation above the bound ε(f) of phase 4 in any accessible band*.

**Phase 1. Constraints that can end versions by reasoning** (Q-0002, Q-0005, new Q for cosmic Bell)
- Q-0002: the two-particle walk of time-matters with a per-particle phase; compute S for local rules. Expected S ≤ 2. Then the minimal change that reaches 2√2, named as non-local or setting-correlated.
- Q-0005: is the particle-clock phase observable at all (Wolf et al. 2011 at full text)?
- New: what the cosmic Bell tests exclude for a common cause, and whether a field present since inflation falls outside it.

**Phase 2. The Born rule** (Q-0003)
- For each surviving version: does the phase distribution relax to one that gives |ψ|², and on what time scale (Valentini's equilibrium, [memory])? A version that puts the Born rule in by hand is recorded as a reformulation (D-0002, condition 2).

**Phase 3. The axion-phase model, sealed before any data**
- Write the model: outcome probability p(t) = p₀ [1 + ε cos(2π f t + δ)], with ε the coupling to be bounded.
- Seal the analysis: data sets, frequency grid, look-elsewhere correction, the coherence condition between two sources, and the threshold for a detection. Publish the hash in `sealed/` before reading any data.

**Phase 4. The data test**
- Candidate data: timestamped public randomness beacons and archived streams of quantum random-number generators [memory; each source to be checked for whether its entropy is quantum and its timestamps reliable].
- Output: either a candidate line, coherent across two independent sources, or a bound ε(f) across the accessible band. A null result is still a result: a bound on a coupling nobody may have bounded.

**Phase 5. Return to the siblings**
- DESSERT: whether a bound on ε(f) says anything about the residents of the desert (P10's free push scale).
- THEORY-OF-OBJECTIVITY: an oscillating field that moves outcome statistics would also move v/Λ_QCD; compare with O6 and the ultralight-field bounds N7–N10.
- quasars: the cosmic Bell tests use quasar light; the quasars atlas may supply the epochs.
- Report the outcome to the umbrella (T-0003).

## 4. The prompt for the next agent

> **Task: can a phase decide a quantum outcome? Two candidates, one cheap test.**
>
> You work in `clickbytes/time-will-tell`. Read `AGENTS.md`, then `HYPOTHESIS.md`, then this roadmap. The sibling repositories under `related/` are read-only.
>
> **What is proposed.** The outcome of a quantum measurement is a function of a phase and of the setting, and quantum probabilities are the distribution of that phase. Candidate A: the internal clock of the particle, phase at mc²/h (time-matters D1-071, D1-099; THEORY-OF-OBJECTIVITY P1). Candidate B: the local phase of the axion field, which in SMASH is the phase of the Peccei–Quinn singlet and as dark matter oscillates at m_a c²/h.
>
> **What is already fixed (D-0002).** A version dies if (1) it is local and Bell applies, (2) it reproduces quantum mechanics with no new observable, or (3) its phase is unobservable. Do not reword these after a result.
>
> **Do, in this order.**
> 1. Q-0002: in the two-particle walk of time-matters, give each particle a phase, define outcomes as a fixed function of phase and setting, and compute the CHSH value S over the phase ensemble. State the prediction in the iteration record before computing. Then find the minimal change that reaches 2√2 and classify it: non-local, or correlated with the settings.
> 2. Read, at full text, with the reading level recorded: Bell 1964; de Broglie 1924 (the internal clock); Valentini 1991 (quantum equilibrium); 't Hooft 2016 (cellular automaton, superdeterminism); Wolf et al. 2011 (Compton phase); Ballesteros, Redondo, Ringwald and Tamarit 2017 (SMASH, PRL 118, 071802); the cosmic Bell tests. Mark every claim against what you read.
> 3. For candidate B, write the model p(t) = p₀[1 + ε cos(2πft + δ)] and the analysis plan, and seal both before touching data.
> 4. Search for prior work: has anyone looked for dark-matter-frequency modulation in the statistics of quantum random sources? Describe the queries.
>
> **Rules.** Assumed apart from derived. Novelty recorded honestly; almost everything here has precedents. No parameter introduced to fit an expected result. A negative result is a result. Every number from a script with a fixed seed and a test. `python build.py --check` before every commit.
>
> **Hand back.** The S value and the classification of the escape; the reading table; the sealed plan for phase 4; the prior-work search; one recommended next step and why it comes first.

## 5. A decision the author has to make first

On 2026-12-08 the repository `clickbytes/time-will-tell` on GitHub holds a copy of the full history of time-matters (HRCM 0.10.66, its registry, `OUT.MD`) with the siblings added as submodules. The draft built from research-boilerplate (this file, D-0002, C-0001..C-0004, Q-0002..Q-0005, ten sources) exists only as a separate local history. The two cannot be merged by a pull request: they share no commit. Options:

1. **Boilerplate base.** Replace the content of `main` with the boilerplate draft and keep the submodules. Time-matters stays the home of HRCM, and this repository holds only the new question. Cost: the copy of the time-matters history on `main` is replaced, which needs a force push.
2. **Time-matters base.** Keep the copy and add the question as a new direction (D6) in its registry. Cost: two repositories with the same history, and the boilerplate format is not used.
3. **Both, apart.** Push the boilerplate draft to a branch `boilerplate` for review, and decide later. Cost: nothing now.

Recommended: 3 now, then 1.
