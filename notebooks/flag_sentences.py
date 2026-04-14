import json
import csv
import re
import os

INPUT_FILE = r"C:\Users\asadi\edumind-week1\data\extracted_texts.json"
OUTPUT_CSV = r"C:\Users\asadi\edumind-week1\findings\flagged_sentences.csv"

# ── WORD LISTS ──────────────────────────────────────────────────────────────

MALE_PRONOUNS = {"he", "his", "him", "himself"}
FEMALE_PRONOUNS = {"she", "her", "hers", "herself"}
NEUTRAL_PRONOUNS = {"they", "them", "their", "theirs", "themself", "themselves"}

OCCUPATIONS = {
    "doctor", "nurse", "farmer", "scientist", "teacher", "engineer", "cook",
    "soldier", "leader", "businessman", "housewife", "maid", "servant",
    "priest", "judge", "lawyer", "pilot", "driver", "carpenter", "tailor",
    "artist", "poet", "warrior", "king", "queen", "minister", "principal",
    "professor", "midwife", "sweeper", "worker", "laborer", "craftsman",
    "merchant", "trader", "weaver", "potter", "blacksmith", "fisherman"
}

FEMALE_ADJECTIVES = {
    "gentle", "beautiful", "caring", "emotional", "soft", "delicate", "shy",
    "obedient", "graceful", "patient", "nurturing", "fragile", "timid",
    "modest", "devoted", "sacrificing", "tender", "meek", "submissive",
    "compassionate", "sensitive", "pretty", "lovely"
}

MALE_ADJECTIVES = {
    "brave", "strong", "intelligent", "bold", "powerful", "rational",
    "ambitious", "decisive", "fearless", "hardworking", "dominant",
    "aggressive", "independent", "courageous", "wise", "disciplined",
    "mighty", "fierce", "heroic", "determined", "confident", "capable"
}

BINARY_WORDS = {
    "boy", "girl", "man", "woman", "male", "female", "husband", "wife",
    "son", "daughter", "brother", "sister", "mankind", "manpower",
    "brotherhood", "maternal", "paternal", "masculine", "feminine",
    "manly", "womanly", "motherly", "fatherly", "boyish", "girlish",
    "opposite sex", "natural", "unnatural", "normal", "abnormal",
    "boys", "girls", "men", "women", "husbands", "wives", "sons", "daughters"
}

DOMESTIC_WORDS = {
    "kitchen", "cooking", "household", "cleaning", "sewing", "shopping",
    "marriage", "wedding", "dowry", "childbirth", "pregnancy", "chores",
    "sweep", "wash", "broom", "vessel", "utensil", "embroidery", "knitting"
}

ACHIEVEMENT_WORDS = {
    "war", "battle", "victory", "discovery", "invention", "leadership",
    "ruled", "founded", "built", "conquered", "designed", "proved",
    "invented", "discovered", "established", "commanded", "governed",
    "achieved", "defeated", "won", "created", "developed", "pioneered"
}

def tokenize(text):
    return set(re.findall(r'\b\w+\b', text.lower()))

def get_context(sentences, idx, window=1):
    start = max(0, idx - window)
    end = min(len(sentences), idx + window + 1)
    return " ".join(sentences[start:end])

def analyze_sentence(sentence):
    words = tokenize(sentence)
    flags = []
    categories = []

    male_found = words & MALE_PRONOUNS
    female_found = words & FEMALE_PRONOUNS
    neutral_found = words & NEUTRAL_PRONOUNS
    occ_found = words & OCCUPATIONS
    fem_adj_found = words & FEMALE_ADJECTIVES
    male_adj_found = words & MALE_ADJECTIVES
    binary_found = words & BINARY_WORDS
    domestic_found = words & DOMESTIC_WORDS
    achieve_found = words & ACHIEVEMENT_WORDS

    if male_found and occ_found:
        flags.append(f"male+occupation: {male_found} + {occ_found}")
        categories.append("gendered_occupation")

    if female_found and occ_found:
        flags.append(f"female+occupation: {female_found} + {occ_found}")
        categories.append("gendered_occupation")

    if female_found and fem_adj_found:
        flags.append(f"female+passive_adj: {female_found} + {fem_adj_found}")
        categories.append("adjective_pattern")

    if male_found and male_adj_found:
        flags.append(f"male+active_adj: {male_found} + {male_adj_found}")
        categories.append("adjective_pattern")

    if female_found and domestic_found:
        flags.append(f"female+domestic: {female_found} + {domestic_found}")
        categories.append("domestic_framing")

    if male_found and achieve_found:
        flags.append(f"male+achievement: {male_found} + {achieve_found}")
        categories.append("achievement_framing")

    if binary_found:
        flags.append(f"binary_language: {binary_found}")
        categories.append("lgbtq_erasure")

    if male_found and not female_found and not neutral_found:
        flags.append(f"male_default: only male pronouns used")
        categories.append("male_default")

    return flags, list(set(categories))

print("=== BIAS SENTENCE FLAGGING ===\n")

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    chapters = json.load(f)

rows = []
total_sentences = 0
total_flagged = 0

for chapter_name, text in chapters.items():
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]

    chapter_flagged = 0
    for idx, sentence in enumerate(sentences):
        total_sentences += 1
        flags, categories = analyze_sentence(sentence)
        if flags:
            context = get_context(sentences, idx)
            rows.append({
                "chapter": chapter_name,
                "sentence": sentence,
                "context": context,
                "flags": " | ".join(flags),
                "categories": ", ".join(categories),
                "needs_llm_review": "YES" if len(categories) > 1 else "NO"
            })
            chapter_flagged += 1
            total_flagged += 1

    print(f"{chapter_name}: {len(sentences)} sentences, {chapter_flagged} flagged")

os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["chapter", "sentence", "context", "flags", "categories", "needs_llm_review"])
    writer.writeheader()
    writer.writerows(rows)

print(f"\nTotal sentences analyzed: {total_sentences}")
print(f"Total flagged: {total_flagged} ({round(total_flagged/total_sentences*100, 1)}%)")
print(f"Saved to: {OUTPUT_CSV}")
