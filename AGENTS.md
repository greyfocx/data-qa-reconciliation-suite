# Project Rules — Data QA Reconciliation Suite

## Environment & Code Standards
- Always use the active `.venv` Python environment when running scripts or `pytest`.
- Use vectorized `pandas` operations (`merge`, `isin`, boolean masks) instead of `for` loops over rows.
- Write clear, beginner-friendly docstrings and comments explaining *why* a check exists.

## Data Privacy & Git Hygiene
- Never commit real client or employer data to the `greyfocx` repository.
- Verify that `data/raw/` and `data/output/` contain only synthetic test CSVs before running `git add` or `git commit`.

## Safety Guardrails
- Ask for explicit confirmation before deleting files, overwriting `.pbip` files, or running destructive SQL commands (`DROP`, `TRUNCATE`, `DELETE`).