import csv
import io
import json
from .analyzer import analyze_transcript
from .storage import save_event


def parse_uploaded_file(filename: str, content: bytes):
    """Accept .txt, .csv (transcript column), or .json (list/object)."""
    text = content.decode("utf-8-sig")
    suffix = filename.lower().rsplit(".", 1)[-1]
    if suffix == "txt":
        return [{"conversation_id": filename, "transcript": text}]
    if suffix == "csv":
        reader = csv.DictReader(io.StringIO(text))
        if not reader.fieldnames or "transcript" not in reader.fieldnames:
            raise ValueError("CSV must contain a column named 'transcript'.")
        return [
            {"conversation_id": row.get("conversation_id") or f"row-{i}",
             "transcript": row.get("transcript", "")}
            for i, row in enumerate(reader, start=1)
        ]
    if suffix == "json":
        data = json.loads(text)
        if isinstance(data, dict):
            data = data.get("conversations", [data])
        if not isinstance(data, list):
            raise ValueError("JSON must be a list or an object with 'conversations'.")
        return [
            {"conversation_id": str(item.get("conversation_id", f"item-{i}")),
             "transcript": str(item.get("transcript", ""))}
            for i, item in enumerate(data, start=1)
        ]
    raise ValueError("Supported formats: .txt, .csv, .json")


def analyze_batch(items, source="batch-upload"):
    results = []
    for item in items:
        transcript = item["transcript"]
        result = analyze_transcript(transcript)
        event_id = save_event(transcript, result, source=source)
        results.append({
            "conversation_id": item["conversation_id"],
            "event_id": event_id,
            "status": result["status"],
            "risk_level": result["risk_level"],
            "finding_count": len(result["findings"]),
            "summary": result["summary"],
        })
    return results
