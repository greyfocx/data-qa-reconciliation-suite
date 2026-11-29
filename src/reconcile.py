"""Baseline detail-to-summary reconciliation script (Week 1)."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE_PATH = PROJECT_ROOT / "data" / "raw" / "source_transactions.csv"
DEFAULT_TARGET_PATH = PROJECT_ROOT / "data" / "raw" / "target_summary.csv"


def load_datasets(source_path: Path, target_path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load source transaction details and target summary CSV files."""
    if not source_path.exists():
        raise FileNotFoundError(f"Source file not found: {source_path}")
    if not target_path.exists():
        raise FileNotFoundError(f"Target file not found: {target_path}")

    source_df = pd.read_csv(source_path)
    target_df = pd.read_csv(target_path)
    return source_df, target_df


def run_baseline_reconciliation(
    source_df: pd.DataFrame,
    target_df: pd.DataFrame,
    tolerance: float = 0.01,
) -> dict[str, object]:
    """Compare source and target row counts, group counts, and total amounts."""
    source_row_count = len(source_df)
    target_row_count = len(target_df)

    source_account_count = int(source_df["account_id"].nunique())
    target_reported_tx_count = int(target_df["transaction_count"].sum())

    source_total_amount = round(float(source_df["amount"].sum()), 2)
    target_total_amount = round(float(target_df["total_amount"].sum()), 2)
    amount_variance = round(target_total_amount - source_total_amount, 2)

    source_grouped = (
        source_df.groupby("account_id", as_index=False)
        .agg(
            source_tx_count=("transaction_id", "count"),
            source_amount=("amount", "sum"),
        )
    )
    merged = source_grouped.merge(
        target_df[["account_id", "transaction_count", "total_amount"]],
        on="account_id",
        how="outer",
    )

    mismatches: list[dict[str, object]] = []
    for _, row in merged.iterrows():
        account_id = row["account_id"]
        if pd.isna(row["total_amount"]):
            mismatches.append(
                {
                    "account_id": account_id,
                    "issue": "MISSING_IN_TARGET",
                    "source_amount": round(float(row["source_amount"]), 2),
                    "target_amount": 0.0,
                    "variance": round(-float(row["source_amount"]), 2),
                }
            )
        elif pd.isna(row["source_amount"]):
            mismatches.append(
                {
                    "account_id": account_id,
                    "issue": "ORPHANED_IN_TARGET",
                    "source_amount": 0.0,
                    "target_amount": round(float(row["total_amount"]), 2),
                    "variance": round(float(row["total_amount"]), 2),
                }
            )
        else:
            src_amt = round(float(row["source_amount"]), 2)
            tgt_amt = round(float(row["total_amount"]), 2)
            diff = round(tgt_amt - src_amt, 2)
            cnt_diff = int(row["transaction_count"]) - int(row["source_tx_count"])
            if abs(diff) > tolerance or cnt_diff != 0:
                mismatches.append(
                    {
                        "account_id": account_id,
                        "issue": "AMOUNT_OR_COUNT_MISMATCH",
                        "source_amount": src_amt,
                        "target_amount": tgt_amt,
                        "variance": diff,
                    }
                )

    group_count_match = source_account_count == target_row_count
    tx_count_match = source_row_count == target_reported_tx_count
    amount_match = abs(amount_variance) <= tolerance

    return {
        "source_row_count": source_row_count,
        "target_row_count": target_row_count,
        "source_account_count": source_account_count,
        "target_reported_tx_count": target_reported_tx_count,
        "source_total_amount": source_total_amount,
        "target_total_amount": target_total_amount,
        "amount_variance": amount_variance,
        "group_count_match": group_count_match,
        "tx_count_match": tx_count_match,
        "amount_match": amount_match,
        "mismatches": mismatches,
        "overall_pass": group_count_match and tx_count_match and amount_match and not mismatches,
    }


def print_reconciliation_summary(results: dict[str, object]) -> None:
    """Print a structured console summary of the baseline reconciliation checks."""
    group_status = "PASS" if results["group_count_match"] else "FAIL"
    tx_status = "PASS" if results["tx_count_match"] else "FAIL"
    amount_status = "PASS" if results["amount_match"] else "FAIL"
    overall_status = "PASS" if results["overall_pass"] else "FAIL"

    print("=" * 64)
    print("DATA QA RECONCILIATION SUMMARY (BASELINE)")
    print("=" * 64)
    print(
        f"[{group_status}] Summary Group Count  | "
        f"Source Accounts: {results['source_account_count']} | "
        f"Target Rows: {results['target_row_count']} | "
        f"Diff: {results['target_row_count'] - results['source_account_count']:+d}"
    )
    print(
        f"[{tx_status}] Detail Record Count  | "
        f"Source Rows: {results['source_row_count']} | "
        f"Target Tx Sum: {results['target_reported_tx_count']} | "
        f"Diff: {results['target_reported_tx_count'] - results['source_row_count']:+d}"
    )
    print(
        f"[{amount_status}] Total Amount Check   | "
        f"Source: ${results['source_total_amount']:,.2f} | "
        f"Target: ${results['target_total_amount']:,.2f} | "
        f"Variance: ${results['amount_variance']:+,.2f}"
    )
    print("-" * 64)

    mismatches = results["mismatches"]
    if mismatches:
        print(f"Detected {len(mismatches)} account-level discrepancy(ies):")
        for item in mismatches:
            print(
                f"  - {item['account_id']} [{item['issue']}]: "
                f"Source=${item['source_amount']:,.2f}, "
                f"Target=${item['target_amount']:,.2f}, "
                f"Variance=${item['variance']:+,.2f}"
            )
    else:
        print("No account-level discrepancies detected.")

    print("=" * 64)
    print(f"OVERALL STATUS: {overall_status}")
    print("=" * 64)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for source/target file paths."""
    parser = argparse.ArgumentParser(description="Run baseline detail-to-summary reconciliation.")
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE_PATH, help="Path to source CSV")
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET_PATH, help="Path to target CSV")
    parser.add_argument("--tolerance", type=float, default=0.01, help="Numeric variance tolerance")
    return parser.parse_args()


def main() -> int:
    """Execute baseline reconciliation and print the summary report."""
    args = parse_args()
    source_df, target_df = load_datasets(args.source, args.target)
    results = run_baseline_reconciliation(source_df, target_df, tolerance=args.tolerance)
    print_reconciliation_summary(results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
