import re

PLACEHOLDER = "[REDACTED]"

LABELS = (
    "patient name|patient|name|dob|date of birth|mrn|medical record number|"
    "address|phone|email|ordering provider|provider|physician|doctor|ssn"
)

# Matches "Label: value" where the value ends at 2+ spaces or end of line.
LABELED_FIELD = re.compile(
    rf"(?im)\b({LABELS})\b(\s*[:#]\s*)(.+?)(?=\s{{2,}}|$)"
)

PATTERNS = [
    re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),                              # email
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),                                      # SSN
    re.compile(r"(?<!\d)(?:\(\d{3}\)|\d{3})[-.\s]?\d{3}[-.\s]?\d{4}(?!\d)"),   # phone
    re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b"),                                # 03/14/1985
    re.compile(r"\b\d{4}-\d{2}-\d{2}\b"),                                      # 1985-03-14
]


def redact(text: str) -> str:
    text = LABELED_FIELD.sub(lambda m: f"{m.group(1)}{m.group(2)}{PLACEHOLDER}", text)
    for pattern in PATTERNS:
        text = pattern.sub(PLACEHOLDER, text)
    return text