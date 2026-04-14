import csv
import json
import os
import re
import collections
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

FLAGGED_CSV = r"C:\Users\asadi\edumind-week1\findings\flagged_sentences.csv"
LLM_CSV = r"C:\Users\asadi\edumind-week1\findings\llm_analyzed.csv"
EXTRACTED_JSON = r"C:\Users\asadi\edumind-week1\data\extracted_texts.json"
OUTPUT_FOLDER = r"C:\Users\asadi\edumind-week1\findings"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

MALE_PRONOUNS = {"he", "his", "him", "himself"}
FEMALE_PRONOUNS = {"she", "her", "hers", "herself"}
NEUTRAL_PRONOUNS = {"they", "them", "their", "theirs", "themself"}

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['figure.facecolor'] = '#0f0f0f'
plt.rcParams['axes.facecolor'] = '#1a1a1a'
plt.rcParams['text.color'] = 'white'
plt.rcParams['axes.labelcolor'] = 'white'
plt.rcParams['xtick.color'] = 'white'
plt.rcParams['ytick.color'] = 'white'

print("=== GENERATING VISUALIZATIONS ===\n")

# ── CHART 1: Pronoun counts per chapter ─────────────────────────────────────
with open(EXTRACTED_JSON, "r", encoding="utf-8") as f:
    chapters = json.load(f)

pronoun_data = {}
for chapter, text in chapters.items():
    words = re.findall(r'\b\w+\b', text.lower())
    male = sum(1 for w in words if w in MALE_PRONOUNS)
    female = sum(1 for w in words if w in FEMALE_PRONOUNS)
    neutral = sum(1 for w in words if w in NEUTRAL_PRONOUNS)
    short_name = chapter.replace("Class10_Eco_", "Eco:").replace("Class6_SST_", "SST:").replace("Class8_Science_", "Sci:")
    pronoun_data[short_name] = {"male": male, "female": female, "neutral": neutral}

chapters_list = list(pronoun_data.keys())
male_vals = [pronoun_data[c]["male"] for c in chapters_list]
female_vals = [pronoun_data[c]["female"] for c in chapters_list]
neutral_vals = [pronoun_data[c]["neutral"] for c in chapters_list]

x = np.arange(len(chapters_list))
width = 0.28

fig, ax = plt.subplots(figsize=(16, 7))
ax.bar(x - width, male_vals, width, label='Male (he/his/him)', color='#4A9EFF', alpha=0.9)
ax.bar(x, female_vals, width, label='Female (she/her)', color='#FF6B9D', alpha=0.9)
ax.bar(x + width, neutral_vals, width, label='Neutral (they/them)', color='#A78BFA', alpha=0.9)

ax.set_title('Pronoun Frequency by Chapter — NCERT Textbooks', fontsize=14, pad=15, color='white')
ax.set_xlabel('Chapter', fontsize=11)
ax.set_ylabel('Count', fontsize=11)
ax.set_xticks(x)
ax.set_xticklabels(chapters_list, rotation=45, ha='right', fontsize=8)
ax.legend(loc='upper right')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_color('#444')
ax.spines['left'].set_color('#444')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "chart1_pronoun_frequency.png"), dpi=150, bbox_inches='tight')
plt.close()
print("Chart 1 saved: pronoun frequency")

# ── CHART 2: Bias categories breakdown ──────────────────────────────────────
with open(FLAGGED_CSV, "r", encoding="utf-8") as f:
    flagged_rows = list(csv.DictReader(f))

category_counts = collections.Counter()
for row in flagged_rows:
    for cat in row["categories"].split(", "):
        if cat.strip():
            category_counts[cat.strip()] += 1

cats = list(category_counts.keys())
counts = [category_counts[c] for c in cats]
colors = ['#FF6B9D', '#4A9EFF', '#FFD93D', '#A78BFA', '#6BCB77', '#FF6B35', '#45B7D1']

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(cats, counts, color=colors[:len(cats)], alpha=0.9)
ax.set_title('Bias Categories Detected Across All Chapters', fontsize=14, pad=15)
ax.set_xlabel('Number of Flagged Sentences')
for bar, count in zip(bars, counts):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
            str(count), va='center', fontsize=10, color='white')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_color('#444')
ax.spines['left'].set_color('#444')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "chart2_bias_categories.png"), dpi=150, bbox_inches='tight')
plt.close()
print("Chart 2 saved: bias categories")

# ── CHART 3: Male vs Female pronoun ratio per subject ───────────────────────
subject_pronouns = {"Economics": [0, 0], "Social Science": [0, 0], "Science": [0, 0]}
for chapter, data in pronoun_data.items():
    if "Eco" in chapter:
        subject_pronouns["Economics"][0] += data["male"]
        subject_pronouns["Economics"][1] += data["female"]
    elif "SST" in chapter:
        subject_pronouns["Social Science"][0] += data["male"]
        subject_pronouns["Social Science"][1] += data["female"]
    elif "Sci" in chapter:
        subject_pronouns["Science"][0] += data["male"]
        subject_pronouns["Science"][1] += data["female"]

subjects = list(subject_pronouns.keys())
male_totals = [subject_pronouns[s][0] for s in subjects]
female_totals = [subject_pronouns[s][1] for s in subjects]

x = np.arange(len(subjects))
fig, ax = plt.subplots(figsize=(8, 6))
b1 = ax.bar(x - 0.2, male_totals, 0.4, label='Male pronouns', color='#4A9EFF', alpha=0.9)
b2 = ax.bar(x + 0.2, female_totals, 0.4, label='Female pronouns', color='#FF6B9D', alpha=0.9)

for bar in b1:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            str(int(bar.get_height())), ha='center', fontsize=10, color='white')
for bar in b2:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
            str(int(bar.get_height())), ha='center', fontsize=10, color='white')

ax.set_title('Male vs Female Pronouns by Subject', fontsize=14, pad=15)
ax.set_xticks(x)
ax.set_xticklabels(subjects, fontsize=12)
ax.legend()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_color('#444')
ax.spines['left'].set_color('#444')

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "chart3_subject_comparison.png"), dpi=150, bbox_inches='tight')
plt.close()
print("Chart 3 saved: subject comparison")

# ── FINDINGS SUMMARY ─────────────────────────────────────────────────────────
total_male = sum(male_vals)
total_female = sum(female_vals)
total_neutral = sum(neutral_vals)
total_pronouns = total_male + total_female + total_neutral

summary = f"""# EduMind Week 1 — Research Findings
## Gender Bias in NCERT Textbooks: A Data-Driven Analysis

### Research Question
Do NCERT textbooks (Class 6 SST, Class 8 Science, Class 10 Economics) use gendered language 
in ways that reinforce stereotypes and erase non-binary identities?

### Methodology
- Extracted text from {len(chapters)} chapters across 3 subjects
- Analyzed pronoun frequency, occupation-gender associations, adjective patterns,
  domestic vs achievement framing, and binary language density
- LLM (Phi-3 Mini) used for subtle pattern detection

### Key Findings

#### 1. Pronoun Imbalance
- Total male pronouns (he/his/him): {total_male}
- Total female pronouns (she/her): {total_female}  
- Neutral pronouns (they/them): {total_neutral}
- Male-to-female ratio: {round(total_male/max(total_female,1), 2)}:1
- Neutral pronouns: {round(total_neutral/max(total_pronouns,1)*100, 1)}% of all pronouns

#### 2. Bias Categories Detected
"""
for cat, count in category_counts.most_common():
    summary += f"- {cat.replace('_', ' ').title()}: {count} instances\n"

summary += f"""
#### 3. LGBTQ+ Erasure
Binary reinforcement language appears {category_counts.get('lgbtq_erasure', 0)} times.
Neutral pronouns (they/them) appear only {total_neutral} times vs {total_male + total_female} gendered pronouns.
The overwhelming use of binary gender framing conditions students to see gender as strictly binary.

### Limitations
- Sample: {len(chapters)} chapters, not all NCERT books
- Students surveyed at JECRC University, Jaipur (urban, not representative of all India)
- Correlation between textbook bias and student attitudes requires further study

### Implications
If a child reads these textbooks for 12 years, they encounter the male pronoun ~{total_male} times
per equivalent reading period and the female pronoun ~{total_female} times.
Neutral/non-binary pronouns: nearly absent.
This is not just a language issue — it is a conditioning mechanism.

---
*Research by Aditya | JECRC University | EduMind Project*
"""

findings_path = os.path.join(OUTPUT_FOLDER, "findings.md")
with open(findings_path, "w", encoding="utf-8") as f:
    f.write(summary)

print("\nFindings summary saved: findings.md")
print("\n=== ALL DONE ===")
print(f"Charts saved in: {OUTPUT_FOLDER}")
print(f"\nQuick stats:")
print(f"  Male pronouns:   {total_male}")
print(f"  Female pronouns: {total_female}")
print(f"  Neutral pronouns:{total_neutral}")
print(f"  M:F ratio:       {round(total_male/max(total_female,1), 2)}:1")
