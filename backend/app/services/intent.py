from __future__ import annotations

import re


_INTENT_PATTERNS: list[tuple[str, str]] = [
    ("refund", r"\brefund|return|money back\b"),
    ("order", r"\border|shipment|delivery|track\b"),
    ("complaint", r"\bcomplaint|bad|not working|broken|angry\b"),
    ("pricing", r"\bprice|cost|fee|charges\b"),
    ("appointment", r"\bappointment|meeting|book|schedule|consultation\b"),
    ("contact", r"\bcontact|call|phone|email|address|location\b"),
    ("services", r"\bservice|marketing|branding|ai|digital\b"),
]


def detect_intent(text: str) -> str:
    t = text.lower()
    for name, pattern in _INTENT_PATTERNS:
        if re.search(pattern, t):
            return name
    return "general"


def detect_sentiment(text: str) -> str:
    t = text.lower()
    negative = ["angry", "worst", "bad", "refund now", "hate", "complaint", "terrible"]
    positive = ["thanks", "thank you", "great", "awesome", "good"]
    if any(w in t for w in negative):
        return "negative"
    if any(w in t for w in positive):
        return "positive"
    return "neutral"


def detect_urgency(text: str) -> str:
    t = text.lower()
    urgent = ["urgent", "asap", "immediately", "right now", "today"]
    if any(w in t for w in urgent):
        return "high"
    return "normal"
