# Analysis guide

How a reader reproduces each number. Every calculation the records or the manuscript quote has a row here: the claim, the script, its inputs, the command and what a run verifies. For a new or revised calculation, update its row in the same change.

## Rules for a calculation

- **Every random computation takes an explicit seed**, written in the script and in the iteration's method.
- **A table is written by its script and never typed.** A test regenerates it and compares it with the saved file; where a second implementation can check the result, it checks the newly generated table, not the saved one.
- **A figure that displays data is generated from the data**, not drawn.
- **An input records where it came from**: its source, its version or access date, and a checksum. Inputs that are not committed are listed in [`data/inputs.tsv`](../data/inputs.tsv).
- **A number is quoted with its denominator, its unit and its date.** A number with a time in it names what the time was.
- **Examples and self-tests are labelled as such**, and a missing input is named, not worked around.

## Guide

One table row per calculation, with these columns: the claim, the script, its inputs, the command, and what a run verifies.

| Claim | Script | Inputs | Command | A run verifies |
| --- | --- | --- | --- | --- |
| C-0008, C-0009 (iteration I-0001) | `analysis/chsh_phase.py` | the phase model written in the iteration; no external data; seed 20261208, 10⁶ pairs per setting pair | `python analysis/chsh_phase.py`, tests: `python -m unittest tests.test_chsh_phase` | the table `analysis/results/chsh_phase.tsv` (standard library only): the exact and Monte Carlo S of the local rule, the singlet value from its state vector, the two escapes, and the mutual information of the second; the test regenerates the table and compares it with the saved one |
| C-0009 ('t Hooft's W, source S-0004) | `analysis/thooft_w.py` | none: a midpoint-rule integral, no random numbers | `python analysis/thooft_w.py`, tests: `python -m unittest tests.test_thooft_w` | his setting-dependent phase density is normalised, gives cos 2(a-b) and S = 2.82843; a setting-free density with the same sign rule stays within 2 |
| C-0007 (plan B-v1, question Q-0008) | `analysis/line_search.py` | none: synthetic outcomes drawn with seed 20261209; the plan is `analysis/plans/plan-b-v1.md` with its SHA-256 | `python analysis/line_search.py`, tests: `python -m unittest tests.test_line_search` | the statistic of the plan on synthetic data only (standard library): its exponential null, the false-alarm rate of the global test, recovery of an injected line and of its phase, the coverage of the upper limit on real draws, and that every plan file keeps the hash recorded for it. No data set is read |


## Simulations

A simulation lives in `simulations/<model>/` with a README that states the question it answers, its parameters, the command and the check. Report what the model shows and how sensitive that is to its parameters separately from empirical support: a simulation changes the status of no observation.
