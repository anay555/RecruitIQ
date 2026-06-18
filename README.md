# RecruitIQ 🧠

**RecruitIQ** is an Enterprise-Grade AI Recruiter Intelligence Platform built for the India Runs Data & AI Challenge (Intelligent Candidate Discovery). 

It abandons the "black-box" embedding/LLM approach in favor of a blazing-fast, highly deterministic, and fully explainable semantic ranking engine capable of processing 100,000 resumes in under 5 minutes on a standard CPU.

---

## 🌟 Key Features

*   **Hierarchical Semantic Ranking:** A 5-Tier categorization system that guarantees highly specialized Search/Ranking Engineers (Tier 4 & 5) always outrank general ML generalists (Tier 3), solving the keyword-stuffing problem.
*   **Honeypot Detection:** Deterministic filters that instantly drop invalid profiles (e.g., futuristic graduation dates, "CEO" titles applying for mid-level roles, or exact rubric copy-pasting).
*   **Explainable AI Engine:** Every score multiplier is mapped to a human-readable text template. No LLM hallucinations—just pure, reproducible transparency.
*   **Premium Recruiter Command Center:** A beautiful Dark Mode Streamlit interface featuring Candidate Intelligence Cards, a Plotly Recruiter Trust Radar, and Career Timeline Gantt charts.

---

## 🛠️ Architecture

*   **`main.py`**: The core execution pipeline. Streams through `candidates.jsonl` in O(N) time with O(1) memory overhead.
*   **`feature_engineering.py`**: Extracts structured dates, calculates YoE, and normalizes redrob behavioral signals.
*   **`honeypot_detector.py`**: Evaluates candidates against strict anomaly rules.
*   **`scorer.py`**: Applies the `(Tier * 100) + (Loc * Notice * Behav)` optimization formula.
*   **`recruiter_trust.py`**: The explainability layer that generates deterministic "Why Selected" and "Potential Risks" logic.
*   **`app.py`**: The Streamlit frontend.

---

## 🚀 Getting Started

### 1. Installation

Ensure you have Python 3.9+ installed. Clone this repository and install the dependencies:

```bash
pip install -r requirements.txt
```

### 2. Generate the Submission CSV
To run the core ranking pipeline over the massive 100k dataset and generate the official `submission.csv` (which takes ~3 minutes):

```bash
python main.py
```
*(Make sure to update the `candidates_jsonl` path in `main.py` to point to your local dataset path).*

### 3. Generate UI Data
To pre-compute the Top-100 intelligence data for the Streamlit dashboard:

```bash
python generate_ui_data.py
```

### 4. Launch the Recruiter Command Center
Fire up the enterprise Streamlit UI:

```bash
streamlit run app.py
```
Navigate to `http://localhost:8501` to view the command center.

---

## 📊 Performance Specs
*   **100,000 Profiles** processed.
*   **42 Anomalies** detected and dropped.
*   **0 API Calls** required.
*   **100% CPU Execution.**
