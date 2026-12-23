# Pending edits (agreed in review, not yet applied to the document)

Status: saved 22 Dec 2026, to be applied after all experiment sections are reviewed.

## 3.1 Research Design – RR's handwritten changes, polished (awaiting RR's confirmation)

**Paragraph 1 (replaces the opening paragraph, before the Hevner/Peffers sentences):**
The research asks whether a language model can extract diagnostic information from a machine's design documentation and use it to localise a fault from a technician's report. Answering this requires a machine with complete design documentation and an assistant built around it. The assistant receives the technician's description of the fault and should guide the technician towards the faulty component, using information drawn from the design documents. In this study, the assistant was supplied with different forms of machine knowledge derived from the documentation. Each configuration was evaluated to determine which form allows the language model to localise the fault most accurately. The assistant is the artefact of the research, but not its main contribution.

**Requirements intro + AR1:**
The research questions resulted in four requirements, on which the design and development of the artefact were based:
- The assistant should rank the components suspected of causing the failure from the technician's symptom report (AR1).

**AR2:**
- In the core configurations, the machine knowledge should come only from the documentation and the knowledge derived from it, apart from the model's own training. The main evaluation therefore concerns how accurately the assistant localises the fault from the first report. Additional evidence, such as machine logs, retrieved repair cases and answers to follow-up questions, should be added only as separately evaluated extensions, so that it can be established what the assistant needs beyond the design documentation to localise the fault (AR2).

**AR3:** unchanged. **AR4 (suggested):** The assistant should suggest a check that distinguishes between the most probable causes (AR4).

**Contribution sentence:**
This includes knowledge of how design documents can contribute to fault localisation and how they should be supplied to a language model, of the limitations the artefact faces with this knowledge alone, and of the additional evidence it needs to discriminate between competing causes.

**Machine selection paragraph:**
The research was originally planned around an industrial machine: whether a language-model assistant can support fault diagnosis on modified machines that lack historical and sensor data, using only their design documentation. Evaluating such an assistant, however, requires a record of faults with confirmed diagnoses that can be converted into test cases. Such records and the related documentation are commercially sensitive, and the documentation of the original machine, the date-printing unit of an industrial filling line, could not be released. In agreement with the supervisor, the Voron 0.2r1 3D printer was selected instead. It shares key properties with modified industrial machines: its mechatronic design combines mechanical, electrical, electronic and firmware components, so its faults span several domains, and its complete design documentation is public. The test cases were built from documented faults published in community forum threads, supplemented by constructed cases (Section 3.4). The assistant was therefore evaluated retrospectively, and whether the results apply to industrial machinery requires further study.

**Still open:** add the final experiment (checks selected without knowledge of the fault) as Study 5 in the study list and Table 4.

## 3.2.2 Document Passages and Component Cards – opening (awaiting confirmation)
The documents were converted into representations of increasing structure, in order to find which form allows the language model to localise the fault most accurately. Each representation was used by different configurations, and all were finally merged into one knowledge database from which the assistant draws its information. Because the research question concerns diagnosis from design documentation, Table 6 separates knowledge taken directly from the documents from knowledge introduced during development.
