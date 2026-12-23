# Literature review for the thesis rework

Fifteen papers, read from the PDFs in "new references/New folder". The two papers that matter most, Marozzo & Liò (2026) and Kim (2026), were read in full. For the others, the abstract, results and conclusion were read, and the key numbers were checked in the text.

---

## 1. The papers, one by one

### 1.1 Marozzo & Liò (2026). LLM-as-an-Investigator (SIA). arXiv:2606.13220v2. **Closest to the thesis.**

**What they did**
- An interactive troubleshooting agent built from three LLM roles:
  - Diagnostic Reasoner;
  - Hypothesis Investigator, which keeps weighted hypotheses;
  - Counterfactual Investigator, which challenges the leading cause and asks discriminating questions.
- Final selection keeps the Reasoner's diagnosis unless cited dialogue evidence and a separate verification step support a change.
- Data: 303 solved forum threads (electrical, hydraulic, mechanical). A comparative cohort of 100 "source-validated" cases was chosen because they had rich diagnostic information.
- A grounded user simulator answers only from pre-solution clarifications in the thread.
- No fine-tuning; API models (Gemini 3.8 Flash; also GPT-5.6 Terra and Claude Sonnet 5).
- Questions are chosen by LLM reasoning, not by numerical expected information gain. They ask only about things the user already knows from ordinary operation, with no new physical tests.
- Scoring: an LLM judge gives a graded 0–100 rubric score. This is not exact-label accuracy like the thesis uses.

**Results**
- Final score: SIA 79.2, against 72.8 for the best interactive baseline and 67.3 for direct prompting.
- "Potential", the best candidate in the recorded list, was 89.2 against a final score of 79.2. Considering the right cause does not ensure selecting it, which is the same finding as the thesis (81 of 101 among candidates, 41 first after checking).
- Ablation:
  - without structured hypothesis investigation, the final score fell to 72.8;
  - without counterfactual critique, 74.0;
  - without follow-up questions, 75.0.
- Misleading user conjecture (10 paired cases): the suggested wrong cause was selected in 2 of 10, and the score fell from 80 to 76.
- Small user study (10 participants): higher trust and clarity, but lower perceived time efficiency.

**Relevance to the thesis**
- It independently confirms the gap between considering and selecting the right cause.
- It overlaps with the thesis claim that no reviewed study examined ranking changes on real fault reports together with a misleading input. Two differences remain:
  - SIA tests a misleading *user conjecture*; the thesis tests a misleading *measurement result*.
  - SIA uses no machine design documentation, no machine-specific failure model and no altered-documentation test.
- Questioning helped in SIA but not in the thesis (6 of 72 answerable). A likely reason: SIA chose 100 rich threads and answered from pre-solution clarifications with a budget of 20 questions.
- Design ideas to borrow:
  - keep the default diagnosis unless cited evidence plus verification supports a change;
  - treat user conjectures as hypotheses, not evidence;
  - keep an explicit record of hypotheses and evidence.

### 1.2 Kim (2026). When LLMs Sit Above Diagnostic Tools. arXiv:2610.05031v2. **Key for the hybrid design.**

**What they did**
- Five industrial diagnosis datasets: bearing vibration (CWRU, Paderborn, XJTU-SY), the Tennessee Eastman process (TEP) and a Lam 9600 etch tool.
- An LLM receives machine evidence plus an external specialist's diagnosis and must combine them.
- Repeat calls separate the effect of the advice from ordinary run-to-run instability.

**Results**
- **Conflicting external information overturned initially correct LLM judgments in all five datasets.**
- TEP (held-out, protocol fixed in advance):
  - LLM alone: 64.7%;
  - LLM + specialist: 77.4%;
  - specialist alone: 83.3%;
  - oracle picking the better source per case: 92.8%.
- So the LLM combination was **worse than the specialist alone**, although the specialist clearly helped the LLM.
- The dominant failure was **missed corrections**: the LLM ignored a correct specialist in 140 of 295 opportunities. Harmful acceptance of wrong advice was 15 of 99.
- An explicit "arbitrate" instruction reduced harmful acceptance but increased missed corrections.
- **Task-aligned physical evidence** reduced susceptibility to wrong advice for 6 of 7 models (CWRU).
- **Higher reasoning effort did not reliably fix the problem.**
- Structured or learned fusion procedures were **not** evaluated.

**Relevance to the thesis**
- It explains why M6 and M7 combined with M5 did not beat their components.
- Any combined assistant must be compared with its **strongest single component**, not only with the LLM alone.
- Step 3 of the proposed design (an explicit rule or selector instead of the LLM weighing tool outputs) is supported by the oracle gap, but it is still untested.
- The thesis targeted-check results map onto Kim's two failure types:
  - 26 of 43 misled by a false result = harmful acceptance;
  - 15 of 43 not recovered by a true result = missed corrections.
- It answers whether stronger models like Claude or ChatGPT would resist misleading checks: more reasoning effort is not a reliable fix.

### 1.3 McCabe, Lukens & Huang (2026). CoffeeBench. arXiv:2610.19291v1

- LLM agents diagnose faults in a **simulated appliance** (a coffee machine).
- They struggle to identify faults from sensor information alone. The best models get there by iteratively narrowing the fault options.
- **Initial diagnostic uncertainty** and LLM-judged soundness of the reasoning predict whether a diagnosis will succeed. This supports selective prediction: flag low-confidence cases.
- Explicitly tracking the episode state helps the open-weight models.
- About half of the agents' actions are confirmatory and not strategic.
- **Relevance:** supports the virtual printer as an evaluation idea, adding a "know when unsure" step, and explicit state tracking. Lukens is already cited in the thesis (Lukens et al., 2025).

### 1.4 HCAA (2025). Integrating probabilistic models and LLMs. arXiv:2510.03815v1

- A Bayesian network gives the first diagnosis; an LLM "arbitrates" conflicts and has priority for the final decision. Confidence is calibrated with temperature scaling.
- On a **simulated** vibration dataset (2,100 samples, 6 faults), accuracy rose from 67.1% (naive Bayes baseline) to 95.7%.
- **Caution:** a single-author preprint on simulated data, and its LLM-arbitration approach conflicts with Kim's findings. Cite as an example of the hybrid idea, not as strong evidence.

### 1.5 Ming et al. (2025). FaithEval (ICLR 2025). arXiv:2410.03727v3

- 4.9K problems with unanswerable, inconsistent or counterfactual context.
- **GPT-4o: 96.3% without context, 47.5% with counterfactual context.**
- Larger models are not necessarily more faithful.
- **Relevance:** the changed-documents test and the misleading-check result are instances of a general, known behaviour.

### 1.6 Venkatayogi et al. (2026). Faithfulness vs. Safety: counterfactual medical evidence. arXiv:2601.11886v2

- Models overwhelmingly accept counterfactual or implausible evidence at face value and give confident, uncaveated answers.
- They rarely detect clear semantic inconsistencies.
- **Relevance:** supports moving verification outside the model (design step 6).

### 1.7 Li et al. (2025). Context faithfulness: memory strength and evidence style. ACL Findings 2025

- When a model's **memory of a fact is strong**, it relies on memory rather than on the given context.
- **Paraphrased evidence** increases receptiveness more than repetition or added detail.
- **Relevance:** a direct explanation for the hotend-fan modification (followed 0 of 4): "hotend fan → heat creep" is a strongly memorised association. It also suggests that stating key modifications in more than one way could make the model follow them more often.

### 1.8 Huang et al. (2026). Do LLMs Know What to Ask and When? (MT-InfoSeek). arXiv:2608.14808v1

- Models notice that information is missing but **underestimate how much**, ask incomplete sets of questions, and stop too early.
- Wrong question order lowers accuracy even when all the information is eventually collected.
- Seeking information is a separate ability from answering, and final accuracy alone doesn't measure it.
- **Relevance:** explains the weak questioning results (repeated questions, changing answers without new information) and supports evaluating question selection separately.

### 1.9 McDuff et al. (2023). Towards accurate differential diagnosis with LLMs (Google). arXiv:2312.00164

- 302 NEJM cases: the correct diagnosis was in the LLM's list in **59%** of cases, but first in only **29%**.
- LLM assistance improved clinicians' diagnosis lists (top-10 accuracy 51.7% against 36.1%).
- **Relevance:** the same "in the list but not first" pattern as the thesis, in medicine. It also supports presenting a shortlist to a human expert.

### 1.10 Ovadia et al. (2024). Fine-tuning or retrieval? (EMNLP 2024)

- Retrieval (RAG) consistently beat unsupervised fine-tuning, for both existing and new knowledge.
- Fine-tuning struggled to teach new facts; training on many paraphrases of each fact helped.
- **RAG + fine-tuning was worse than RAG alone.**
- **Relevance:** justifies giving the documents in the context instead of fine-tuning, which answers the question "why didn't you fine-tune?"

### 1.11 Damarla & Zhu (2026). Retrieval-based and fine-tuned LLMs for asset health. arXiv:2607.24824v1

- FailureSensorIQ, a multiple-choice industrial failure-sensor reasoning benchmark, using **Qwen2.5-7B-Instruct**:

  | Method | Accuracy |
  |---|---|
  | QLoRA fine-tuning | **88.0%** |
  | Hybrid search | 73.4% |
  | Zero-shot | 55.4% |
  | Few-shot | 54.5% |

- All methods were sensitive to option shuffling, paraphrasing and distractors.
- **Relevance:** fine-tuning works very well when a labelled training set for the *task* exists. That is the opposite of the thesis premise, a machine without repair history. It supports fine-tuning as future work only with synthetic task data generated from the documentation.

### 1.12 Fine-Tuned Thoughts (2025). Distilling FMEA-style reasoning to small models. arXiv:2510.18817v1

- Chain-of-thought reasoning on FMEA-style failure-mode and sensor questions is distilled from large to small models using generated multiple-choice data.
- **Relevance:** precedent for generating training data from FMEA knowledge, the synthetic fine-tuning idea.

### 1.13 LA-MARRVEL (2025). LLM reranker for rare-disease genes. arXiv:2511.02263v1

- An LLM reranking layer on top of an existing ranker queries the LLM several times and combines the rankings by **ranked voting**, for stability.
- It consistently improved Recall@K, with the largest gains where the first-stage ranker had placed the right gene lower.
- **Relevance:**
  - supports a "first-stage ranker + LLM re-ranker" design;
  - repeated calls with voting are a possible fix for the run-to-run instability (19 of 32 reproduced).

### 1.14 Lugo Reyes et al. (2026). Information-theoretic diagnostic questioning (Allergy)

- 15 immunologists and 6 LLMs ranked 35 diagnostic questions.
- Clinicians' rankings correlated strongly with expected information gain (ρ = −0.71). LLMs agreed on the top discriminators (ρ = 0.73).
- But LLMs preferred **laboratory and syndromic** features, while clinicians preferred **bedside and history** questions.
- Optimal questioning reached diagnostic confidence in 4–5 steps.
- **Relevance:** supports information-gain-based check selection, with a warning: LLMs may favour checks that are harder to perform. Effort per check should be part of the score, as in Heckerman (1995) and the thesis failure model.

### 1.15 DML–LLM hybrid (2026). Sensors 26, 2008

- Dynamic Master Logic (causal and temporal fuzzy rules) with Bayesian updating, plus targeted LLM interpretation of logs, notes and documents.
- Semiconductor case study, against conventional SPC/FDC:

  | Measure | Before | After |
  |---|---|---|
  | F1 | 0.59 | 0.83 |
  | Time to detection | 7.4 h | 1.2 h |
  | Provenance completeness | 18% | 96% |
  | Engineer triage time | 72 min | 18 min |

- **Relevance:** supports the hybrid principle of a structured reasoning core with the LLM for unstructured text. It is a single case study.
- **Correction to my earlier summary:** the 96% provenance figure compares against SPC/FDC workflows, not against a pure LLM.

---

## 2. Corrections to my earlier summary (from search snippets)

1. **Kim (2026):** the dominant failure in the TEP study was **missed corrections**, the LLM ignoring a correct specialist, not following wrong advice. Both happen.
2. **DML–LLM:** the provenance comparison (18% → 96%) is against conventional SPC/FDC workflows. I could not confirm the "42% for a pure LLM" figure I quoted earlier, so don't use it.
3. **HCAA:** weaker evidence than I implied (a simulated dataset and a single-author preprint).
4. **McDuff:** the 59% / 29% figures are confirmed (lists containing the diagnosis / diagnosis first).
5. **FaithEval:** the 96.3% → 47.5% figure for GPT-4o is confirmed.

---

## 3. What this means for the thesis

### 3.1 Claims to change or soften
- **Novelty (Chapters 1 and 2):** the claim that no reviewed study examined ranking changes on real fault reports together with a misleading input. Reword it to what remains unique:
  - design documentation of one machine as the knowledge source;
  - a failure model built from it;
  - the altered-documentation (counterfactual) test;
  - a misleading **measurement result**, as against SIA's misleading user conjecture.
- **Literature search date:** the thesis search ran 19–21 October 2026. SIA v1 (June 2026) existed then. Kim (October 2026) and CoffeeBench (October 2026) appeared around the same time. Add them as sources found after the search, as was done for Zhou et al. (2026).

### 3.2 Findings the literature now supports (strengthen the discussion)

| Thesis finding | Supporting papers |
|---|---|
| Considered but not selected (45 of 65) | SIA potential–final gap (89.2 vs 79.2); McDuff (59% in list vs 29% first) |
| Self-critique without new evidence does not help | Huang et al. (2024), already cited; SIA uses verification with cited evidence instead |
| Misleading result followed (26 of 43) | FaithEval; Venkatayogi et al. (2026); Kim (2026) |
| Combinations (M6, M7+M5) did not beat their components | Kim (2026) |
| Hotend-fan change ignored (0 of 4) | Li et al. (2025): strong memory overrides context |
| Questioning failed | MT-InfoSeek (models under-ask and stop early); SIA shows questioning can help when answers exist |
| Run-to-run instability | Kim (2026) separates instability from advice effects; LA-MARRVEL's voting over repeated calls is a possible fix |

### 3.3 "What makes it work" (the professor's question), now backed by literature
1. **Documents in the context rather than fine-tuning:** Ovadia et al. (2024).
2. **Organised, task-aligned evidence:** Kim (2026) found task-aligned physical evidence reduced susceptibility; consistent with the thesis cards result (33 vs 23).
3. **Keeping competing hypotheses and acquiring discriminating evidence:** SIA ablations; thesis targeted check (28 of 43).
4. **Verification before revising:** SIA final selection; FaithEval and MedCounterFact show why.

### 3.4 Design revision (proposed assistant)
- **Step 3:** combine the LLM and the failure model with an explicit rule or selector, not by asking the LLM to weigh the scores (Kim). Always report the stronger single component as the baseline.
- **Add:** keep the default diagnosis unless new cited evidence plus a verification step supports a change (SIA).
- **Add:** selective prediction, flagging low-confidence cases using initial uncertainty (CoffeeBench).
- **Add:** repeated calls with rank voting for stability (LA-MARRVEL).
- **Check selection:** score by information gain *and* effort; LLMs tend to prefer harder laboratory-type checks (Lugo Reyes).
- **Fine-tuning:** only as an optional later study, with synthetic task data generated from the documentation-derived failure model (Damarla; Fine-Tuned Thoughts; Ovadia's paraphrase finding). Not for injecting knowledge.

### 3.5 Remaining uncertainties
- No paper tested an explicit selector between an LLM and a failure model on machine fault reports. Kim's oracle gap shows the potential, not the result.
- No paper showed a reliable fix for misleading measurements. Verification is needed, but no proven method exists.
- Many sources are 2026 preprints without peer review.
