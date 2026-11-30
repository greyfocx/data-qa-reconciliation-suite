# December 2026 Build Sprint: Python Data QA Reconciliation Suite

**Goal:** Build and publish an automated detail-to-summary reconciliation framework using `pandas` and `pytest` as portfolio proof for Q1–Q2 2027 international roles.

---

## Week 1 (Dec 1–6): Repository Setup and Baseline Script
*Schedule note: Keep Dec 1–3 limited to setup tasks due to evening Spanish A2 classes.*

- [x] Initialize Git repository (`data-qa-reconciliation-suite`) under `greyfocx` and add `.gitignore` (exclude `.venv/` and `__pycache__/`).
- [x] Create project folders (`data/raw/`, `data/output/`, `src/`, `tests/`) and install `pandas` and `pytest` inside `.venv`.
- [x] Generate synthetic source and target CSV datasets containing intentional row-count and total-amount mismatches.
- [x] Write `src/reconcile.py` to load both datasets and verify row counts and column sums.
- [x] **Sunday Gate (Dec 6):** Push baseline script and sample data to GitHub.

## Week 2 (Dec 7–13): Core Reconciliation Rules
- [ ] Add primary-key join checks to flag missing, duplicate, and orphaned records.
- [ ] Add field-level value comparison with configurable numeric tolerance thresholds.
- [ ] Output a structured discrepancy report (`data/output/discrepancies.csv`) summarizing pass/fail status per rule.
- [ ] **Sunday Gate (Dec 13):** Verify discrepancy report catches 100% of injected test errors.

## Week 3 (Dec 14–20): Automated `pytest` Suite
- [ ] Convert reconciliation checks into parameterized `pytest` functions inside `tests/test_reconciliation.py`.
- [ ] Add edge-case fixtures (null values, schema drift, and date format mismatches).
- [ ] Run `pytest -v` locally and confirm clear failure messages for bad data.
- [ ] **Sunday Gate (Dec 20):** Commit full test suite with passing clean-data tests and failing dirty-data tests.

## Week 4 (Dec 21–31): CI Automation and Portfolio Polish
- [ ] Add a GitHub Actions workflow (`.github/workflows/ci.yml`) so `pytest` runs automatically on every `git push`.
- [ ] Write `README.md` covering the business problem, architecture, sample discrepancy output, and local setup commands.
- [ ] Link the live GitHub repository in your resume and Job Application Tracker before January 1, 2027.
