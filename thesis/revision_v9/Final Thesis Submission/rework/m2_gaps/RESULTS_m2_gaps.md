# M2 (documentation as text) – gaps 1, 2 and 7 (22 Dec 2026)

## Gap 1 – Did the search return the passage that documents the fault?
Script `m2_retrieval_gold.py`. Gold = the document (file or manual page) named in the RQ1 coding (evaluation/RQ1_documentation_gap.csv).
Query = the report, as in M2's mandatory first search; top 5 passages within 6,000 characters.
**Reproduced here: the keyword (BM25) half of the hybrid search.** The full hybrid search needs nomic-embed-text in Ollama:
`ollama pull nomic-embed-text`, then `python m2_retrieval_gold.py --hybrid` (seconds, no language model).

| Symptom linked to component in the documents (E2) | Cases | Gold document retrieved by the first search |
|---|---|---|
| Yes (full link) | 12 | 8 |
| Partly | 31 | 15 |
| No | 15 | 4 (nearest related document) |
| All | 58 | 27 |
Five gold locations exist only in the firmware configuration, which is not part of M2's corpus.

Outcome by retrieval (exact top 3):
| Group | Cases | M1 (no documents) | M2 (documents) |
|---|---|---|---|
| Link documented, gold retrieved | 23 | 12 | 14 |
| Link documented, gold not retrieved | 20 | 7 | 7 |
| No link documented | 15 | 1 | 2 |

Findings: (a) where the documents contain a link, keyword search found the right document in about half the cases (23 of 43);
(b) even when it was found, M2 localised only two more faults than M1 (14 vs 12): the model hardly used it;
(c) where the documents contain no link, both failed (1–2 of 15). Two separate limits: retrieval and use.
Caveat: document-level match (not passage-level); BM25 half only until the hybrid run is repeated.

## Gap 2 – Do M2's citations support its answers? (first candidate, all 58 cases)
File `citation_check_armB_all58.csv`: 42 cases from the October hand check + 16 coded on 22 Dec 2026 (by Claude, **to be verified by RR**).

| Cited source | Answers | First guess correct |
|---|---|---|
| Supports the claim | 17 (29%) | 11 |
| Related, but does not support this claim | 17 (29%) | 4 |
| Does not support it | 11 (19%) | 1 |
| No specific document | 13 (22%) | 1 |

Finding: only 29% of M2's answers cite a document that supports the claim. When the citation supported it, 11 of 17 first guesses were right; otherwise 6 of 41. "Cites a document" does not mean "used the document"; a supporting citation is a useful trust signal.

## Gap 7 – The manual is mostly drawings
| | Assembly manual | Documentation site |
|---|---|---|
| Pages / files | 253 pages, 250 with images | 118 files |
| Words extracted as text | 12,931 (14% of the corpus) | 78,992 |
| Median words per page / passage | 45 per page (55 per indexed passage) | 89 per passage |
| Pages giving no usable text passage | 34 (62 pages under 20 words) | – |
| Share of passages retrieved in the first search (BM25) | 47 of 290 (16%) | 243 (84%) |

Supporting fact from the thesis (3.2.3): 328 of the 414 connections in the connection graph had to be read from the manual's drawings by a multimodal model. The machine's structure lives mainly in pictures, which text retrieval cannot reach.

## Suggested thesis text (Section 5.3, after the M2 result)
Retrieval from the Voron documents raised the number of faults found among the first three from 20 to 23, which was not significant. Two limits explain this. First, the documents rarely contain the needed link: only 12 of the 58 faults have a complete symptom-to-component link, and where a link existed the first search returned the relevant document in about half of the cases (23 of 43, keyword component of the search). Second, the model made little use of what it retrieved: with the relevant document in its context it found 14 of these 23 faults, against 12 without any documents. Its citations reflect this. Only 17 of its 58 first answers cited a document that supported the claim, although 11 of these 17 were correct, compared with 6 of the other 41. Much of the design knowledge is not in text at all: the 253-page assembly manual yields only 12,931 words, 250 of its pages contain drawings, and 328 of the 414 connections between components could only be taken from those drawings (Section 3.2.3).
