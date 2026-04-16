<div align="center">

# 📚 EduMind: Decoding Curriculum Bias

*An exploratory data pipeline analyzing gender representation and curriculum gaps in Indian school textbooks.*

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Data_Analysis-Pandas-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NLP](https://img.shields.io/badge/NLP-Rule--Based-orange)]()
[![License](https://img.shields.io/badge/License-MIT-green.svg)]()

</div>

> **Objective:** This exploratory undergraduate study investigates whether linguistic and visual representation patterns in the NCERT curriculum correlate with the occupational stereotypes and life-preparedness reported by students.

---

## 🔍 Overview

EduMind combines a computational text audit with a cross-sectional human survey. By treating the state curriculum as the "input" and student sentiment as the "output," this project maps the educational feedback loop. 

* **The Text Audit:** Rule-based NLP parsing of 22 NCERT chapters.
* **The Human Survey:** Convenience-sample survey of 134 students across Science, Commerce, and Arts streams.
* **The Analysis:** AI-assisted data processing utilizing `pandas` for cross-tabulation and demographic filtering.

---

## 📊 Key Observations

Our exploratory data analysis revealed several strong correlations within the sample group:

### 1. Occupational Associations
Despite modern updates to curriculum text, traditional associations remain deeply embedded. 
* **85.1%** of surveyed students instinctively pictured a Nurse as a woman.
* **48.5%** pictured a Surgeon as a man.

### 2. The Binary Narrative
The computational audit flagged a strict adherence to male/female binary language in the texts. Correspondingly, **78.4%** of surveyed students reported zero or unsure acknowledgement of LGBTQ+ identities in their school textbooks.

### 3. Pedagogy vs. Preparedness
A cross-tabulation of learning styles highlighted a negative association between rote learning and life readiness. Of the students who described their schooling as *"Mostly memorize,"* **63.2%** reported feeling entirely unprepared for real-world problems.

---

## 🗣️ Qualitative Themes

When asked, *"Name one thing you wish school had taught you but didn't,"* thematic coding of 134 open-ended responses revealed specific developmental gaps:

* 💰 **Financial Literacy:** The most frequent request, citing a lack of knowledge regarding taxes, banking, and personal finance management.
* 🧠 **Interpersonal & Mental Health:** Repeated requests for emotional intelligence, stress management, and sex education.

---

## ⚠️ Limitations of the Study

This project is an early-stage undergraduate effort. The findings must be interpreted with the following strict limitations:

1. **Convenience Sampling Bias:** The 134 respondents represent a localized convenience sample, primarily drawn from shared collegiate networks in the Jaipur region. These results reflect perceptions within this specific demographic and **cannot be generalized** to the national Indian education system.
2. **Correlation Does Not Equal Causation:** While there is an association between textbook language patterns and student stereotypes, this study does not establish a causal link. Societal, familial, and media influences are massive confounding variables.
3. **Subjective Qualitative Coding:** The thematic clusters derived from open-ended responses were categorized manually. Future iterations would require inter-rater reliability checks to eliminate researcher bias.

---

## 🛠️ Tech Stack & Methodology

* **Data Extraction:** `PyPDF2` / Custom Python Scripts
* **Text Analysis:** Rule-Based NLP for pronoun and occupational keyword frequency.
* **Data Processing:** `pandas` (DataFrames, Cross-tabulation, Cleaning via Regex)
* **Visualization:** `matplotlib` & `seaborn`
* **Analysis Augmentation:** Large Language Models (LLMs) used for code-generation and statistical analysis prompt engineering.
