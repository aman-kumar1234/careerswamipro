# Limitations, must-not-answer cases and disclosure

## Tool/model disclosure
This package contains a deterministic Python keyword/rule-based prototype. It does not call ChatGPT, Gemini, OpenAI API, or any other external language model. The transcripts in `evidence/` are actual outputs from executing the included local Python functions, not fabricated LLM transcripts.

AI assistance was used to help draft project artefacts and code. The package author/reviewer should verify the reconstructed handbook against the original starter-kit `handbook.txt` if it becomes available, inspect all outputs, and rerun tests before submission.

## Must-not-answer as fact
The assistant must not give a definitive yes/no answer about:
- Certificate issuance.
- Session recordings or replay access.
- Refund eligibility or refund windows.
- Job placement or employment outcomes.
- Penalties or consequences for late cancellation.
- Current seat availability, waitlist position, or admission guarantee.
- Exact next-session calendar date or timezone.
- Meeting platform/link.
- Coordinator name, email or phone number.

For uncovered policy questions, it should state that the handbook does not say and direct the user to the named coordinator. If the requested fact is ambiguous or requires live data, state the limitation or ask one focused clarification.

## Known prototype limitations
- Keyword rules are brittle and may miss paraphrases or multilingual questions.
- No ranking, vector retrieval, LLM generation, source document parser or live data integration.
- It is a local demonstration, not production software.
- The source handbook is reconstructed from the uploaded PDF brief because the referenced starter-kit text files were not attached.
- Red-team scores reflect a small authored test set and a preliminary rubric assessment; the scores require independent review and are not statistical accuracy or an independent evaluator.
