import json
import re
from pathlib import Path

def extract_limits(text: str) -> list[str]:
pattern = r"\b\d+\s*(?:%|days?|hours?|business days?|months?)\b"
matches = re.findall(pattern, text, flags=re.IGNORECASE)
return list(dict.fromkeys(matches))

def translate_complexity(title: str, text: str) -> dict:
cleaned = " ".join(text.split()).strip()
if not cleaned:
return {
"executive_summary": "No text was provided.",
"plain_language": "Paste a policy or select a sample to begin.",
"action_steps": [],
"critical_alerts": ["Input text is empty."],
}

sentences = [s.strip() for s in re.split(r"[.!?\n]+", cleaned) if s.strip()]
limits = extract_limits(cleaned)

executive_summary = f"{title}: {sentences[0]}."
plain_language = " ".join(sentences[:2])
action_steps = [f"Verify requirement: {s}" for s in sentences]

if limits:
    critical_alerts = [f"Watch deadlines/thresholds: {', '.join(limits)}"]
else:
    critical_alerts = ["No explicit deadlines or percentages detected; review manually."]

return {
    "executive_summary": executive_summary,
    "plain_language": plain_language,
    "action_steps": action_steps,
    "critical_alerts": critical_alerts,
}
def main() -> None:
samples_path = Path(file).with_name("samples.json")
samples = json.loads(samples_path.read_text(encoding="utf-8"))

for item in samples:
    output = translate_complexity(item["title"], item["text"])
    print("=" * 60)
    print(f"Title: {item['title']}")
    print("Executive Summary:", output["executive_summary"])
    print("Plain Language:", output["plain_language"])
    print("Action Steps:", output["action_steps"])
    print("Critical Alerts:", output["critical_alerts"])
if name == "main":
main()
