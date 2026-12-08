# Unreachable sources

One file for every source that an agent tried to read and could not: what to fetch, what was tried, what came back. Fetch the items marked **needed** and save each under the name given, in this folder; then tell the assistant, which reads it in a pass of its own and raises the reading level in the source record.

Rule: whenever something cannot be downloaded, an entry goes here in the same commit that records the failure in the source record and in the task that owes the fetch (T-0011). An entry is not deleted when the source arrives: its status changes to `obtained`, with the date and where it came from. A bot protection is not worked around: the site put it there; the text is fetched by a person in a browser.

## To fetch

| # | Save as | Source | Status | Source record |
|---|---|---|---|---|
| 1 | `valentini-1991-I.pdf` | A. Valentini, 'Signal-locality, uncertainty, and the subquantum H-theorem. I', Phys. Lett. A 156, 5 (1991) | optional: its content is read in the 1992 thesis (S-0020) | S-0003, S-0020 |
| 2 | `valentini-1991-II.pdf` | the same title, 'II', Phys. Lett. A 158, 1 (1991) | optional: its content is read in the 1992 thesis (S-0020) | S-0003, S-0020 |
| 3 | `de-broglie-thesis-fr.pdf` | L. de Broglie, *Recherches sur la théorie des quanta* (thesis, 1924), HAL tel-00006807 | **obtained** 2026-12-08: supplied by the author as `de-broglie-thesis-fr.pdf` (HAL PDF), read at pp. 33-35 | S-0001, S-0021 |
| 4 | none | J. S. Bell, Physics 1, 195 (1964) | obtained 2026-12-08 from the open copy at `journals.aps.org/ppf/pdf/10.1103/PhysicsPhysiqueFizika.1.195` | S-0002 |

Files of this kind are kept out of git if they are large or not free to redistribute; give the assistant the path and it reads them from where they are.

## 1 and 2. Valentini 1991, Parts I and II

Owed by T-0011. Elsevier, paywalled; to the best of this record's knowledge there is no open copy and neither is on arXiv.

Tried (2026-12-08):
- ScienceDirect `https://www.sciencedirect.com/science/article/pii/037596019190952X` (curl, browser user agent): HTTP 403, an HTML page of 830 kB (an access wall), no article. The identifier was reconstructed from the citation and was not checked.
- `https://doi.org/10.1016/0375-9601(91)90952-X`: HTTP 404. The DOI was a guess from memory and may be the wrong one; it is not evidence that the paper has no DOI.
- Semantic Scholar API search by title: HTTP 429 (rate limit); not retried.
- An agent's earlier attempt: the same 403 for Part I; Part II was not located.

Known instead: only what two later papers by the same author say and attribute to the 1991 ones: 'Subquantum Information and Computation' (quant-ph/0203049v2) and 'Inflationary Cosmology as a Probe of Primordial Quantum Mechanics' (arXiv:0805.0163v2), both read by an agent (S-0003). A claim about the 1991 texts has to be checked against them.

How to get it: through a library or institutional access.

## 3. de Broglie's thesis, French text

Owed by T-0011 (optional). The English translation was read as an extract (S-0001); the French is wanted to check what the translation renders as the 'internal clock'.

Tried (2026-12-08):
- HAL `https://hal.science/tel-00006807` and the document link: an interstitial 'Making sure you're not a bot!' (a proof-of-work challenge), not the PDF. Not solved, by design.
- `https://hal.science/jpa-00205137/document` (an identifier tried for the 1927 paper in J. Phys. Radium; not checked to be the right record): the same bot page (HTML, 12.5 kB).
- `https://doi.org/10.1051/jphysrad:0192700805022500` (1927 paper, DOI from memory): HTTP 403.
- `https://www.jphysrad.org/articles/jphysrad/pdf/1927/05/jphysrad_1927_8_5_225_0.pdf` (a guessed path): the connection failed.
- An Archive.org advanced search for *Ondes et mouvements*: no usable hit.

How to get it: HAL gives the PDF in an ordinary browser.

## 4. Bell 1964 (obtained)

The CERN scan returned a bot challenge (HTTP 200, an HTML page of 7 kB, not a PDF). The open-access copy of the Physics Physique Fizika archive at the address in the table gave a PDF of 435 kB, six pages, read in full as page images (S-0002). Kept as the example: when a copy is blocked, look for another open one before asking for help.

## 2026-12-08: what the author supplied (external/candidates/, outside git)

Eight files were checked; all are PDFs. Records were made for six of them (S-0020 to S-0025); the other two are the later papers already behind S-0003.

| File | What it is | Record | Read |
|---|---|---|---|
| `valentini-1992-phd-thesis.pdf` | Valentini's PhD thesis, ISAS Trieste 1991/92, a scan | S-0020 | extract: Sections 2.2.3, 3.1, 3.2, references |
| `bacciagaluppi-valentini-2006-crossroads.pdf` | *Quantum Theory at the Crossroads* (CUP 2009), arXiv v2 | S-0021 | extract: Sections 2.2.1 and 2.2.2 |
| `valentini-westman-2005-dynamical-origin.pdf` | Valentini and Westman, arXiv:quant-ph/0403034 | S-0022 | abstract |
| `timescales-relaxation-born-rule-2011.pdf` | Towler, Russell and Valentini, arXiv:1103.1589 | S-0023 | abstract |
| `valentini-2001-hidden-variables-stat-mech.pdf` | Valentini, arXiv:quant-ph/0104067 | S-0024 | one paragraph |
| `valentini-philsci-16207.pdf` | Valentini, PhilSci 16207, on relaxation against typicality | S-0025 | abstract |
| `valentini-2002-subquantum-information.pdf` | arXiv:quant-ph/0203049, already read for S-0003 | S-0003 | as before |
| `valentini-2008-inflationary-cosmology.pdf` | arXiv:0805.0163, already read in part for S-0003 | S-0003 | as before |

Neither the 1991 papers nor the French thesis is among them; items 1 to 3 above are now optional, because what the records needed from them is read in the thesis of 1992 and in a translation from the French.

## 2026-12-08: files put in this folder by the author

PDFs in this folder are ignored by git (`.gitignore`), since they are not ours to redistribute.

| File | What it is | Use |
|---|---|---|
| `de-broglie-thesis-fr.pdf` | de Broglie's thesis, the HAL PDF tel-00006807, 121 pages | item 3, obtained; S-0001 |
| `PhysicsPhysiqueFizika.1.195.pdf` | Bell 1964, the open copy already read | item 4; S-0002 |
| `valentini-1992-phd-thesis.pdf` | the same file as in external/candidates/ (same SHA-256) | S-0020 |
| `fiw127.pdf` | Uetake et al., 'Microbial community variation in cryoconite granules on Qaanaaq Glacier, NW Greenland', FEMS Microbiol. Ecol. 92, fiw127 (2016) | unrelated to this project; probably put here by mistake; not recorded |

