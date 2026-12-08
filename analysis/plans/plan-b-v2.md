# Plan B-v2: a search for a modulation at an axion frequency in the outcomes of quantum random sources

**Status: draft v2 of 2026-12-08. Not approved.** It replaces `plan-b-v1.md`, which is kept as it was and has its own hash; the changes are listed at the end. Written before any data set was read; no data set has been opened, only the pages that describe two of them (S-0018, S-0019). It serves question Q-0008 and claim C-0007. It depends on two decisions that are the author's: that candidate B is taken up (T-0005) and that this plan is approved (T-0006). The SHA-256 of this file is in `plan-b-v2.sha256` and in the record of T-0006. A change to this file after that is a new file, `plan-b-v3.md`, with its own hash; v2 is kept.

## 1. What is tested

The model of C-0007: the probability of a given outcome of a quantum random source is p(t) = p₀ [1 + ε cos(2π f t + δ)], with f = m_a c²/h, p₀ = 1/2 for a fair bit, ε the coupling and δ the phase. The null is ε = 0. The frequency is not known: the plan scans it (DESSERT P10 found that the Planck-scale conditions do not fix m_a, C-0006), so the result is a line or a bound ε(f), never a single number.

## 2. Data

Eligibility, from Q-0009, decided before any record is read. A source is eligible if (a) its entropy is documented as quantum, (b) its time stamps are traceable to UTC or GPS and their offset is known to better than 1/(100 f) at the highest f used, (c) its licence permits the analysis, (d) it holds at least 2¹⁴ outcomes at a regular spacing. Two sources are independent if they differ in hardware or entropy source, operator and clock. The table of Q-0009 lists the candidates; the sources actually used are named in the record of T-0006 before the first record is read. Until the approval, only documentation is read.

## 3. The statistic

The one of `analysis/line_search.py`, checked on synthetic data by `tests/test_line_search.py`. For N outcomes xᵢ ∈ {0, 1} at regular times, X_j is the discrete Fourier transform of xᵢ − x̄, and T_j = 4|X_j|²/N at f_j = j/(N Δt), j = 1 … N/2 − 1. Under the null T_j is exponential with mean 1; for a signal at a Fourier frequency E[T] = 1 + Nε²/4. The estimates are ε̂ = 2√(C² + S²) and δ̂, with C = (2/N) Re X_j and S = −(2/N) Im X_j; the standard error of δ̂ is 1/√(2(T − 1)).

## 4. The grid and the trials

The Fourier frequencies of each source's own record, in the band from 1/(N Δt) to its Nyquist frequency 1/(2Δt). The number of trials M of a source is the number of those bins outside the exclusions of section 6; the correction for the look-elsewhere effect is Bonferroni over M, so that the global p of a maximum T is 1 − (1 − e^{−T})^M. No oversampling and no second grid.

## 5. The coherence of the field

The line of a dark-matter field has a finite width. Its coherence time is τ_c ≈ (f (v/c)²)⁻¹ ≈ 10⁶/f with v ≈ 10⁻³ c, that is about 10⁶ periods, with an ambiguity of about a factor of 2 between definitions (Centers et al., S-0016, and Derevianko, S-0017, both at extract level). The width of the line is FWHM ≈ 2.5/τ_c in angular frequency (S-0016), so that it occupies about 0.4 T/τ_c bins of a record of length T; the factors of 2π are to be checked against the page images of S-0016 before approval, and until then the plan keeps the wider, safer band below. Where the record is shorter than τ_c (f N Δt < 10⁶) the line is one bin wide and T_j is used. Where it is longer, the line is w = ⌈f N Δt × 10⁻⁶⌉ bins wide and the statistic is the mean of w neighbouring bins, whose null is a Gamma variable with mean 1 and variance 1/w (`band_statistic`). The amplitude of the field is itself random from one coherence time to the next (S-0016); the bounds are therefore quoted for a signal of fixed amplitude, labelled so, and the conversion to the rms amplitude is applied only after S-0016 is read at full text, in a plan v2.

## 6. Exclusions, fixed here

Instrumental and environmental lines are listed before the data are seen: the mains frequencies 50 and 60 Hz and their first ten harmonics; the solar day 1/86400 Hz and its first twelve harmonics; the sidereal day 1/86164.0905 s (checked: Wikipedia and the IERS constants of the Paris Observatory give 86164.0905 s and 86164.09053 s) and its first harmonic; the year and its first harmonic. The bins within one bin of a listed frequency are removed from the trials, and a candidate that falls there is reported as environmental, never as a detection.

## 7. The rule of detection

A source A is searched first. A candidate is a bin or a band with global p < 0.001 over its M; if more than five pass, the five largest are taken, and K ≤ 5 is the number kept. A candidate is **confirmed** only if an independent source B, at the same frequency within one bin and with the same width, has local p < 0.01/K and a phase consistent with A's, |δ̂_B − δ̂_A − 2π f Δt_AB| < 3√(σ_A² + σ_B²), where Δt_AB is the known offset between the two time scales. A line in one source only is listed and is not a detection. A confirmed line is a candidate, not a result: it needs a third independent source and a repetition on a later record before it is called anything in a record of this repository.

## 8. If nothing is confirmed

The result is the bound. For each bin or band of each source, ε₉₅ is the amplitude at which a signal of random phase gives a statistic at least the observed one with probability 0.95, computed by `upper_limit` (its coverage on real draws is a test). For a frequency that both sources reach, the quoted bound is the weaker of their two, since the claim is one signal seen by both. It is quoted over the whole accessible band, with its gaps, and is labelled with the plan's hash and the commit of the code.

## 9. No second path

One pass over each data set with this plan. A run that fails a check of the pipeline reads no data. Every run prints the hash of this file and the commit; a result without them does not exist. A negative result is a result and is recorded as one. A change of any choice above after the data were first read is not a correction of this plan: it is a plan v2, and the result of v1 stays as it was.

## 10. What this does not settle

It says nothing about Bell: C-0003 applies to a shared field, and C-0007 can explain a violation only as a dependence on the settings (Q-0007). A confirmed line would show that outcomes depend on something that oscillates; that it is the axion field is an interpretation, and the alternatives (an instrument, a common clock, a shared environmental source) are to be listed against it with their tests. The band of the axion of SMASH, 12 to 48 GHz (S-0011), is above any stream available as a public record; this plan reaches the lighter fields.

## 11. Open before approval

(a) The factors of 2π in the line width of section 5, to be read from the page images of S-0016; the coherence time itself and the sidereal period are now checked. (b) The table of Q-0009, which is empty, so that sections 2 and 4 name no source. (c) Whether the NIST beacon (S-0019), whose entropy is not stated on the page read, is eligible at all. (d) The thresholds 0.001, 0.01/K and the choice of Bonferroni, which are conservative and are the author's to accept.

## 12. What changed from v1

Section 5: the coherence time is now sourced (S-0016, S-0017) and the width of the line is stated with its factor, 2.5/τ_c; the band of w = ⌈f T × 10⁻⁶⌉ bins is kept as the wider and therefore safer choice until the factors of 2π are checked. Section 6: the sidereal day is checked. Section 11(a): reworded. Nothing else is changed; no data was read.
