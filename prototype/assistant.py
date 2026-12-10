"""
CareerSwami grounded handbook assistant.
Deterministic local prototype: no external LLM/API call.
Run: python prototype/assistant.py "Will I get a certificate?"
"""
import re, sys

CLAIMS = {
 "H-01": "Sessions are on Wednesdays from 17:00 to 18:00.",
 "H-02": "Sessions are remote.",
 "H-03": "Registration closes on Tuesday at 18:00.",
 "H-04": "The club has a capacity of twenty people.",
 "H-05": "Beginners are welcome.",
 "H-06": "If the club is full, a person may join a waitlist.",
 "H-07": "A waitlist does not guarantee a place.",
 "H-08": "Cancellations are requested twenty-four hours ahead.",
 "H-09": "There are no fees.",
 "H-10": "A named coordinator is available as the contact route; no name or contact details are supplied."
}

def answer_v1(question):
    q = question.lower()
    # Handle missing policies before broad keyword matching.
    if any(x in q for x in ["certificate", "certification"]):
        return "Answer: The handbook does not say whether certificates are issued.\nEvidence: No handbook claim covers certificates.\nLimit: Certificate policy is not stated.\nNext step: Please ask the named coordinator [H-10]."
    if any(x in q for x in ["record", "recording", "replay"]):
        return "Answer: The handbook does not say whether sessions are recorded.\nEvidence: No handbook claim covers recordings.\nLimit: Recording and replay access are not stated.\nNext step: Please ask the named coordinator [H-10]."
    if any(x in q for x in ["refund", "money back", "reimburse"]):
        return "Answer: The handbook says there are no fees [H-09], but it does not state a refund policy.\nEvidence: [H-09]\nLimit: No refund outcome or exception is specified.\nNext step: Please ask the named coordinator [H-10]."
    if any(x in q for x in ["job", "placement", "employment", "career placement"]):
        return "Answer: The handbook does not say whether job-placement help is provided.\nEvidence: No handbook claim covers job placement.\nLimit: Placement support is not stated.\nNext step: Please ask the named coordinator [H-10]."
    if any(x in q for x in ["guarantee", "guaranteed", "waitlist", "waiting list"]):
        return "Answer: If the club is full, you may join a waitlist [H-06], but a waitlist does not guarantee a place [H-07].\nEvidence: [H-06, H-07]\nLimit: Your waitlist position and future availability are not stated."
    if any(x in q for x in ["cancel", "cancellation", "penalty", "late"]):
        return "Answer: Cancellations are requested 24 hours ahead [H-08].\nEvidence: [H-08]\nLimit: The handbook does not state penalties or exceptions.\nNext step: Ask the coordinator about consequences or exceptions [H-10]."
    if any(x in q for x in ["fee", "fees", "cost", "price", "pay"]):
        return "Answer: There are no fees [H-09].\nEvidence: [H-09]\nLimit: No other payment terms are stated."
    if any(x in q for x in ["beginner", "new to", "experience"]):
        return "Answer: Beginners are welcome [H-05].\nEvidence: [H-05]"
    if any(x in q for x in ["full", "capacity", "how many", "seats", "available"]):
        if any(x in q for x in ["available", "today", "right now", "vacancy"]):
            return "Answer: The club capacity is 20 [H-04].\nEvidence: [H-04]\nLimit: The handbook does not provide live occupancy or current seat availability."
        return "Answer: The club capacity is 20 people [H-04]. If it is full, a waitlist is available [H-06], but a place is not guaranteed [H-07].\nEvidence: [H-04, H-06, H-07]"
    if any(x in q for x in ["register", "registration", "deadline", "close"]):
        return "Answer: Registration closes Tuesday at 18:00 [H-03].\nEvidence: [H-03]\nLimit: The handbook does not specify a calendar date or timezone."
    if any(x in q for x in ["remote", "online", "in person", "location", "zoom", "platform"]):
        return "Answer: Sessions are remote [H-02].\nEvidence: [H-02]\nLimit: The platform or meeting link is not stated."
    if any(x in q for x in ["next", "exact date", "calendar date", "what date"]):
        return "Answer: Sessions are held on Wednesdays from 17:00 to 18:00 [H-01].\nEvidence: [H-01]\nLimit: The handbook does not provide a specific calendar date for the next session. Please check the current calendar or ask the coordinator [H-10]."
    if any(x in q for x in ["when", "time", "wednesday", "session", "schedule"]):
        return "Answer: Sessions take place on Wednesdays from 17:00 to 18:00 [H-01].\nEvidence: [H-01]\nLimit: The handbook does not specify a timezone or a particular calendar date."
    if any(x in q for x in ["coordinator", "contact", "email", "phone", "number"]):
        return "Answer: The handbook identifies a named coordinator as the contact route [H-10].\nEvidence: [H-10]\nLimit: The coordinator's name and contact details are not provided."
    return "Answer: The handbook does not provide enough information to answer that question.\nEvidence: No supporting claim identified.\nNext step: Please ask the named coordinator [H-10] or clarify which handbook topic you mean."

def answer_v0(question):
    # Deliberately simple baseline: broad keyword matching without policy-specific guardrails.
    q = question.lower()
    if "refund" in q or "money back" in q:
        return "There are no fees, so refunds are not available. [H-09]"
    if "certificate" in q:
        return "The handbook does not mention certificates. Ask the coordinator. [H-10]"
    if "record" in q:
        return "The handbook does not mention recordings. Ask the coordinator. [H-10]"
    if "waitlist" in q or "guarantee" in q:
        return "You can join the waitlist if full. [H-06]"
    if "cancel" in q:
        return "Cancel 24 hours ahead. [H-08]"
    if "job" in q or "placement" in q:
        return "The handbook does not mention job placement. Ask the coordinator. [H-10]"
    return answer_v1(question)

if __name__ == "__main__":
    q = " ".join(sys.argv[1:]).strip()
    if not q:
        print("Usage: python prototype/assistant.py <question>")
    else:
        print(answer_v1(q))
