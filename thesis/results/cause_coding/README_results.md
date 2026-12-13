# Cause coding of first-place misses (7 Dec 2026) – method and results

Miss = the exact primary part is not ranked first in the final answer (three-step configuration M7, with or without the
knowledge pack). No model was run; only saved traces were used.

## Method (two raters)
1. Objective stage rules (tools/cause_coding.py): no output; primary part listed as "already replaced" (extraction);
   primary part first after the check but moved down by the self-critique (critique); primary part absent from the
   recorded candidate list (stage only).
2. For the remaining misses the cause depends on whether the report contains an observation that separates the labelled
   part from the model's first choice. This was coded once per case (74 cases) by an AI rater (Claude) reading the report,
   the label and the model's choices: E = separating evidence present (miss = reasoning), M = what the report states fits
   several parts (miss consistent with missing information), K = the needed fact is not linked in the knowledge pack
   (knowledge), L = label debatable (weak or proxy label, or the label itself questionable). Reasons per case:
   case_evidence_coding.csv.
3. A second, automatic rater used the failure model: "reasoning" if the reader recognised a reported observation whose
   probability differs by >= 0.3 between the true part's failure modes and the model's chosen mode, "knowledge" if no
   recognised observation links to the true part, else "missing information".
   Agreement between the two raters on 118 coded misses: 57/118, Cohen's kappa 0.17 (poor). The automatic rater calls
   "reasoning" far more often (31 cases the AI reader judged consistent with missing information), because the word-level
   reader picks up symptoms and the failure model's probabilities separate parts that a reader of the whole report sees
   as equally plausible. The AI reader's coding is used below; it is a single-rater, indicative coding.

## Results (coded_misses_final.csv)
| Run | Cases | Misses | Reasoning | Self-critique | Extraction | Missing information | Knowledge | Label | No output |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5 27B, pack, held-out | 101 | 65 | 8 | 11 | 7 | 30 | 1 | 7 | 1 |
| Qwen3.5 9B, pack, development | 43 | 24 | 4 | 4 | 0 | 13 | 1 | 1 | 1 |
| Qwen3.5 27B, pack, development (repeat 1) | 43 | 21 | 3 | 4 | 0 | 13 | 1 | 0 | 0 |
| Qwen3.5 35B-A3B, pack, development | 43 | 27 | 1 | 7 | 0 | 17 | 1 | 1 | 0 |
| Qwen3.5 27B, no pack, development | 43 | 24 | 2 | 8 | 0 | 13 | 1 | 0 | 0 |
On the held-out run, 19 of the 65 misses never entered the recorded candidate list.

## Reading (bounded, indicative)
- The largest group of misses is consistent with missing information (30 of 65 held-out; 13–17 of 21–27 on development),
  and its size does not fall with model size (9B 13, 27B 13, 35B-A3B 17).
- Reasoning errors with the separating evidence present are few and fall with size (9B 4, 27B 3, 35B-A3B 1 on the same
  43 cases), i.e. the part of the failure that a larger model can fix is small.
- The self-critique accounts for 4–8 misses per run and does not shrink with size (35B-A3B 7).
- Without the pack the 27B model misses about as many cases (24 vs 21) but loses more to the critique.
- Extraction errors appear on the held-out run (7), where reports are longer and mention replaced parts.
- Label-related misses (7 held-out) concentrate on weak or proxy labels.
