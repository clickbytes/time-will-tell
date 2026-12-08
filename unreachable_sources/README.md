# Unreachable sources

Every source that an agent tried to read and could not, with what was tried, what came back, and what is needed to read it. One file per source. When a source is obtained, its file is not deleted: its status line changes to `obtained`, with the date and where it came from, and the source record (`sources/S-*.md`) gets its reading level raised in a pass of its own.

Rule: whenever something cannot be downloaded, a file goes here in the same commit that records the failure in the source record and in the task that owes the fetch (T-0011). A file says exactly what was tried (URL, tool, answer), so that nobody repeats it, and how to supply the text. A bot protection is not worked around: the site put it there; the text is fetched by a person in a browser.

| File | Source | Status | Source record | What is needed |
|---|---|---|---|---|
| [valentini-1991.md](valentini-1991.md) | A. Valentini, Phys. Lett. A 156, 5 and 158, 1 (1991) | unreachable | S-0003 | the two PDFs |
| [de-broglie-thesis-fr.md](de-broglie-thesis-fr.md) | L. de Broglie, thesis (1924/1925), French text | unreachable | S-0001 | the PDF of HAL tel-00006807 |
| [bell-1964-cern-scan.md](bell-1964-cern-scan.md) | J. S. Bell, Physics 1, 195 (1964), CERN scan | obtained elsewhere (2026-12-08) | S-0002 | nothing |
