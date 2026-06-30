# Candidate Intelligence Engine

An end-to-end candidate profile integration pipeline that ingests candidate information from structured (CSV) and unstructured (Recruiter Notes) sources, normalizes the data into a canonical schema, identifies duplicate candidates using weighted similarity matching, merges matching profiles, and exports configurable JSON and CSV outputs.

---

## Features

- Candidate data ingestion from multiple sources
- Candidate validation
- Data normalization
- Weighted similarity matching
- Intelligent profile merging
- Configurable output projection
- JSON and CSV export
- Logging support
- Command Line Interface (CLI)
- Streamlit Web UI

---

## Project Structure

```
candidate-intelligence-engine/

├── config/
├── data/
│   ├── input/
│   └── output/
├── docs/
├── logs/
├── src/
├── tests/
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Requirements

- Python 3.10 or above

Install the required packages:

```bash
pip install -r requirements.txt
```

---

# Running the Project

## Option 1 – Command Line (CLI)

Run using the default projection configuration:

```bash
python main.py
```

Run using the HR projection configuration:

```bash
python main.py --config config/hr_projection.json
```

---

## Option 2 – Streamlit Web UI

Launch the web interface:

```bash
streamlit run app.py
```

Using the UI:

1. Upload **recruiter.csv**
2. Upload **recruiter_notes.txt**
3. Select the projection configuration
4. Click **Run Pipeline**
5. Preview the merged profiles
6. Download the generated JSON and CSV files

---

## Output

The pipeline generates the following files:

```
data/output/merged_profiles.json
data/output/merged_profiles.csv
```

Execution logs are available in:

```
logs/pipeline.log
```

---

## Running Tests

```bash
python -m unittest discover tests
```

---

## Design Document

The project includes a one-page engineering design document describing:

- Problem Statement
- Goals
- Assumptions
- Architecture
- Data Flow
- Merge Algorithm
- Similarity Scoring
- Design Decisions
- Edge Cases
- Time Complexity
- Future Improvements

Location:

```
docs/design_document.pdf
```

---

## Technologies Used

- Python
- Streamlit
- JSON
- CSV
- Object-Oriented Programming (OOP)

---