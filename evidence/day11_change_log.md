# Day 11 change log

**Baseline:** v0.0 naive keyword response branch, included in `prototype/assistant.py` as `answer_v0`.
**Improved version:** v1.0 guarded response logic, `answer_v1`.
**Single change:** replace broad keyword-only policy handling with explicit policy-topic precedence and explicit missing-information/false-premise guardrails for refunds, waitlists, cancellation consequences, live availability and instruction conflict.
**Method:** both functions were executed locally on the same five questions; exact outputs are in `checkpoints/worksheet-05.csv`.
**Caveat:** this compares two deterministic code paths, not two language-model prompt executions. It is not evidence of LLM behaviour.
