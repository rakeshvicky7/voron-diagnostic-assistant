# Writing workflow with several AI tools (thesis v9)

## Roles
| Tool | Role | Why this tool |
|---|---|---|
| **Claude (this Cowork session)** | Lead writer and integrator: drafts each chapter into v9 (copy of v8), fixes numbers, builds the Word file and PDF, keeps contents and page count | Has the data, the code, all result files and the full history; can re-run any analysis |
| **Supervisor Claude** (separate Project with supervisor_pack_v1.zip) | Strict review of each finished chapter: argument, evidence, honesty, depth, structure, language; number check against the files | Fresh reader with the ground-truth files |
| **ChatGPT or Gemini** | (a) Independent examiner review of the complete draft (Examiner_Prompt_v2.md); (b) reference check: every citation exists, details correct, APA 7 | A different model family has different blind spots |
| **Grammarly** | Grammar, spelling, punctuation only (British English) | Accept corrections one by one; never accept changes to numbers, terms or citations |
| **RR** | Decisions, content check of each chapter, final read-through in his own voice, signature | Author and defender of the thesis |

Not recommended: tools that rewrite text to change its style or to avoid AI detection. They alter meaning and numbers, and the AI
declaration (Appendix F) must describe the tools actually used.

## Loop per chapter
1. Claude drafts the chapter into v9 and sends: the chapter text (Markdown), a list of every change, and the numbers used with their source file.
2. RR reads for content (15–30 min): wrong facts, missing points, decisions. Not polish.
3. RR sends the chapter to the Supervisor Claude: "Review Chapter X" + the chapter text.
4. RR pastes the supervisor's verdict back here; Claude says which points it supports and fixes them (or explains why not).
5. Chapter marked done in the tracker below.

Order: 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 2 → 1 → abstract → appendices → front matter.

## After all chapters
6. Claude builds v9 (Word + PDF), checks 88-page main text, about 123 total, rebuilds contents and lists.
7. ChatGPT/Gemini: full examiner review (prompt below) and reference check (prompt below).
8. Claude fixes the findings; RR decides on disagreements.
9. Grammarly pass (grammar only).
10. RR's own read-through; Claude applies RR's changes; final PDF; signature.

## Prompts for the other tools
**Examiner review (ChatGPT/Gemini):** attach the v9 PDF and paste Examiner_Prompt_v2.md, then add:
"Also check that every result of the check loop states its condition (simulated technician, upper bound), that the Prusa replication is
not overclaimed, and that limitations are stated once and consistently."

**Reference check (ChatGPT/Gemini with web search):**
"Attached is the reference list of my thesis (APA 7). For every entry: (1) does the work exist with these authors, year, title and venue?
(2) is the DOI or URL correct? (3) is the APA 7 format correct (British spelling in my text, but titles as published)? Return a table:
Entry | Exists (yes/no/unsure) | Errors found | Corrected reference. Do not invent details; mark 'unsure' if you cannot verify."

**Grammarly:** set to British English; academic style; review suggestions individually.

## Tracker
| Chapter | Drafted | RR checked | Supervisor accepted | Notes |
|---|---|---|---|---|
| 3 Method | | | | |
| 4 Implementation | | | | |
| 5 RQ1 | | | | |
| 6 RQ2 performance | | | | |
| 7 RQ2 failures | | | | |
| 8 RQ3 | | | | |
| 9 Discussion | | | | |
| 10 Conclusion | | | | |
| 2 Background | | | | |
| 1 Introduction | | | | |
| Abstract | | | | |
| Appendices | | | | |
