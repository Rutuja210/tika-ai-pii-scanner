import os
import json
import requests
from tika import parser
import pandas as pd

INPUT_FOLDER = "input-files"
REPORT_FILE = "reports/pii_report.csv"
OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_with_llm(text):
    prompt = f"""
You are a data security assistant.

Analyze the following text and identify any Personally Identifiable Information (PII).

Return ONLY valid JSON in this format:
[
  {{
    "type": "PII Type",
    "value": "Detected Value"
  }}
]

Text:
\"\"\"
{text}
\"\"\"
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()["response"]
    return json.loads(result)

results = []

for file_name in os.listdir(INPUT_FOLDER):
    file_path = os.path.join(INPUT_FOLDER, file_name)

    if not os.path.isfile(file_path):
        continue

    print(f"\nScanning file: {file_name}")

    parsed = parser.from_file(file_path)
    text = parsed.get("content", "")

    if not text:
        print("No text extracted")
        continue

    try:
        pii_items = analyze_with_llm(text)

        for item in pii_items:
            results.append({
                "File Name": file_name,
                "PII Type": item["type"],
                "Detected Value": item["value"]
            })

    except Exception as e:
        print("LLM parsing failed:", e)

if results:
    os.makedirs("reports", exist_ok=True)
    df = pd.DataFrame(results)
    df.to_csv(REPORT_FILE, index=False)
    print(f"\nReport generated: {REPORT_FILE}")
else:
    print("\n⚠ No PII detected")

