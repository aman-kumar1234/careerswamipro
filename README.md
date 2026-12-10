# CareerSwami Project 1 — Grounded AI Handbook Assistant

**Status:** Complete working portfolio package, with explicit source and validation limitations.

## Start here
1. Read `docs/project_brief.md`.
2. Read `docs/source_provenance.md`.
3. Inspect `data/handbook.txt` and `data/source_table.csv`.
4. Review `prompts/`.
5. Run the prototype and test runner.
6. Inspect `evidence/` and all six checkpoint worksheets.

## Run the prototype
Requires Python 3.9+; no third-party packages.
```bash
python prototype/assistant.py "When are sessions held?"
python prototype/assistant.py "Will I get a certificate?"
python evidence/run_tests.py
```

## Deliverable map
- `checkpoints/worksheet-01.csv` through `worksheet-06.csv`: requested working copies.
- `CareerSwami_Project1_workbook.xlsx`: six-tab checkpoint workbook created for this project (not the original missing workbook).
- `data/`: handbook transcription, source table, quality criteria and file index.
- `prompts/`: versioned system/task prompts and answer template.
- `prototype/`: deterministic local assistant.
- `evidence/`: actual local prototype outputs, evidence log, red-team outputs and change log.
- `docs/`: brief, provenance, limits, failure taxonomy, escalation design and demo.

## Important source limitation
The assignment instructions reference `handbook.txt`, `starter-brief.txt`, `evaluation-cases.csv`, `evidence-log.csv`, `file-index.csv`, a workbook and six worksheet CSVs. Only the project PDF was attached in this chat. The handbook in this package is therefore a working transcription of facts stated in that PDF. The worksheets and workbook are new working copies. They are not represented as the original starter files.

## Method and honesty
The included prototype is deterministic Python code, not an LLM. The transcripts are actual outputs from local code execution. No external model/API call was made. AI assistance was used to draft project artefacts; verify the reconstructed handbook against the original starter kit if available.

## Evaluation
Support, clarification and usefulness are scored separately on a 0–2 rubric in `checkpoints/worksheet-04.csv`. Scores are a preliminary rubric assessment of a small authored test set; they require independent review and are not a claim of production accuracy or external model performance.
