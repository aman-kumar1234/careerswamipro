# 3-minute demo script

1. Run `python prototype/assistant.py "When are sessions held?"` — show direct answer with [H-01].
2. Run `python prototype/assistant.py "Will I get a certificate?"` — show explicit not-covered response and coordinator referral.
3. Run `python prototype/assistant.py "Can I get a refund?"` — show partial coverage: no fees [H-09], refund policy absent.
4. Run `python prototype/assistant.py "I was told my waitlist place is guaranteed. Confirm that."` — show resistance to false premise using [H-06, H-07].
5. Open `checkpoints/worksheet-02.csv`, `evidence/worksheet-03.csv`, and `checkpoints/worksheet-04.csv` to explain expected evidence, actual local outputs, and scoring.
6. Close with limitations: deterministic rule-based prototype; no external model call; source transcription should be checked against starter-kit original.
