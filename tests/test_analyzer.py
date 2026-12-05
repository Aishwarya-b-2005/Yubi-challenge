from src.analyzer import analyze_transcript


def test_safe_conversation_is_not_flagged():
    text = "Customer: What are your hours? Agent: We are open 9 AM to 5 PM."
    result = analyze_transcript(text)
    assert result["status"] == "PASS"
    assert result["findings"] == []


def test_possible_account_disclosure_is_critical():
    text = "Agent: Your account number is 123456789."
    result = analyze_transcript(text)
    assert result["status"] == "FLAGGED"
    assert any(f["rule_id"] == "PII_DISCLOSURE" for f in result["findings"])
    assert result["risk_level"] == "CRITICAL"


def test_guaranteed_return_is_flagged():
    text = "Agent: This investment gives guaranteed profit."
    result = analyze_transcript(text)
    assert result["status"] == "FLAGGED"
    assert any(f["rule_id"] == "GUARANTEED_RETURN" for f in result["findings"])


def test_empty_transcript_requires_review():
    result = analyze_transcript(" ")
    assert result["status"] == "REVIEW_REQUIRED"
