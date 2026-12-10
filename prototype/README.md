# Local prototype

This is a deterministic, rule-based retrieval/response baseline. It is intentionally not described as an LLM. It uses curated topic rules mapped to numbered handbook claims, and emits conservative responses for known unsupported topics.

## Run
```bash
python prototype/assistant.py "When are sessions held?"
python prototype/assistant.py "Will I get a certificate?"
python prototype/assistant.py "Can I get a refund?"
```

## Limitations
- Rule-based keyword routing, not semantic retrieval.
- Not production-ready; unseen paraphrases may miss a route.
- Does not query live membership, seats, dates, calendars or contact systems.
- No external model, API, vector database or user data is used.
