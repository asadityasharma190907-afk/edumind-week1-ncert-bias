import csv
import json
import os
import requests

INPUT_CSV = r"C:\Users\asadi\edumind-week1\findings\flagged_sentences.csv"
OUTPUT_CSV = r"C:\Users\asadi\edumind-week1\findings\llm_analyzed.csv"

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"

PROMPT_TEMPLATE = """You are a gender bias researcher analyzing Indian school textbooks.

Analyze this sentence for gender bias, stereotyping, or LGBTQ+ erasure:

SENTENCE: "{sentence}"
CONTEXT: "{context}"
ALREADY DETECTED: {flags}

Answer in this exact format:
BIAS_TYPE: [one of: gender_stereotype / lgbtq_erasure / patriarchal_framing / male_default / subtle_conditioning / none]
SEVERITY: [low / medium / high]
EXPLANATION: [one sentence explaining the bias in plain English]
SUGGESTION: [one sentence on how the textbook could rewrite this more inclusively]"""

def query_ollama(sentence, context, flags):
    prompt = PROMPT_TEMPLATE.format(
        sentence=sentence,
        context=context,
        flags=flags
    )
    try:
        response = requests.post(OLLAMA_URL, json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }, timeout=60)
        if response.status_code == 200:
            return response.json().get("response", "").strip()
        else:
            return f"ERROR: status {response.status_code}"
    except Exception as e:
        return f"ERROR: {e}"

def parse_llm_response(response):
    result = {
        "bias_type": "unknown",
        "severity": "unknown",
        "explanation": "",
        "suggestion": ""
    }
    for line in response.split("\n"):
        if line.startswith("BIAS_TYPE:"):
            result["bias_type"] = line.replace("BIAS_TYPE:", "").strip()
        elif line.startswith("SEVERITY:"):
            result["severity"] = line.replace("SEVERITY:", "").strip()
        elif line.startswith("EXPLANATION:"):
            result["explanation"] = line.replace("EXPLANATION:", "").strip()
        elif line.startswith("SUGGESTION:"):
            result["suggestion"] = line.replace("SUGGESTION:", "").strip()
    return result

print("=== LLM BIAS ANALYSIS (Phi-3 Mini via Ollama) ===\n")
print("NOTE: This will take a while. Each sentence takes ~5-10 seconds.\n")

with open(INPUT_CSV, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

priority_rows = [r for r in rows if r.get("needs_llm_review") == "YES"]
print(f"Total flagged sentences: {len(rows)}")
print(f"Priority (multi-category) sentences for LLM: {len(priority_rows)}")
print(f"Starting LLM analysis...\n")

results = []
for i, row in enumerate(priority_rows):
    print(f"[{i+1}/{len(priority_rows)}] Analyzing: {row['chapter'][:30]}...")
    llm_response = query_ollama(row["sentence"], row["context"], row["flags"])
    parsed = parse_llm_response(llm_response)

    results.append({
        "chapter": row["chapter"],
        "sentence": row["sentence"],
        "categories": row["categories"],
        "bias_type": parsed["bias_type"],
        "severity": parsed["severity"],
        "explanation": parsed["explanation"],
        "suggestion": parsed["suggestion"],
        "raw_llm": llm_response
    })

    if (i + 1) % 10 == 0:
        print(f"  {i+1} done, saving checkpoint...")
        with open(OUTPUT_CSV + ".checkpoint", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
            writer.writeheader()
            writer.writerows(results)

os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
    writer.writeheader()
    writer.writerows(results)

severity_counts = {}
for r in results:
    s = r["severity"]
    severity_counts[s] = severity_counts.get(s, 0) + 1

print(f"\n=== ANALYSIS COMPLETE ===")
print(f"Sentences analyzed: {len(results)}")
print(f"Severity breakdown: {severity_counts}")
print(f"Saved to: {OUTPUT_CSV}")
