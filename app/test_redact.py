from redact import redact

SAMPLE = """Patient: Jane Q. Sample        DOB: 03/14/1985
MRN: TEST-000123               Phone: (555) 010-0142
Email: jane.sample@example.com
Address: 100 Fake Street, Nowhere, CA 90000
Ordering Provider: Dr. Alex Placeholder
Collected: 11/02/2026          Reported: 11/03/2026
Glucose, fasting      112 mg/dL     (70-99)       HIGH
"""


def test_identifiers_removed():
    out = redact(SAMPLE)
    for secret in ["Jane", "Sample", "03/14/1985", "TEST-000123", "555",
                   "example.com", "Fake Street", "Alex", "11/02/2026"]:
        assert secret not in out


def test_lab_values_preserved():
    out = redact(SAMPLE)
    assert "112 mg/dL" in out
    assert "(70-99)" in out
    assert "HIGH" in out