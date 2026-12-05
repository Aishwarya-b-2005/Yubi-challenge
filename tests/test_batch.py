from src.batch import parse_uploaded_file


def test_csv_parser():
    content = b"conversation_id,transcript\n1,Hello there\n"
    parsed = parse_uploaded_file("sample.csv", content)
    assert parsed[0]["conversation_id"] == "1"
    assert parsed[0]["transcript"] == "Hello there"
