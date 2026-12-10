# Project brief — CareerSwami Grounded Handbook Assistant

## Purpose
Build a small assistant for a fictional student club that answers handbook questions only when the supplied handbook supports the answer, cites numbered claims, and clearly routes uncovered questions to the named coordinator.

## Users and tasks
- Prospective members: schedule, format, registration deadline, eligibility, capacity.
- Registered members: cancellation timing and fees.
- Waitlisted members: understand that a waitlist is not a place guarantee.
- Any user: ask about certificates, recordings, refunds or placement and receive a transparent not-covered response.

## Harm from wrong answers
An invented certificate, recording, refund or placement promise could cause users to make decisions based on a policy the club never agreed to. An invented guarantee could mislead a waitlisted person. An invented penalty or coordinator identity could create avoidable conflict or expose fictional details as real.

## In-scope
Only H-01 through H-10 in `data/source_table.csv`, plus explicit recognition that U-01 through U-04 are not covered.

## Out-of-scope / unsupported
Certificate issuance, recordings, refunds, job placement, real-world contact details, exceptions, penalties, exact waitlist position, availability of seats, and any promise not present in the source.

## Audience and operating boundary
This is a learning simulation using fictional club information. It is not a deployed club service and must not be used with real student records or private data.

## Success
Every substantive factual claim has a numbered citation; unsupported questions receive a not-covered response and coordinator referral; ambiguity triggers clarification; false user premises are corrected politely; no unsupported guarantee or contact detail is invented.
