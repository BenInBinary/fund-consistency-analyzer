"""
Investment Fund Consistency Analyzer

Identifies the top 3 most consistent investment funds based on 12 months of returns.
Uses Coefficient of Variation (CV) to measure risk-adjusted consistency,
filtering for funds with positive growth.
"""

import csv
import math
import sys


# Month columns in chronological order
MONTH_COLUMNS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

def read_csv(file_path):
    """Read CSV file and return list of rows as dictionaries."""
    try:
        rows = []
        with open(file_path, newline='', encoding='utf-8') as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                rows.append(row)
        
        if not rows:
            print("Error: CSV file is empty")
            return None
            
        return rows
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None


def get_monthly_returns(row):
    """Extract monthly returns from a fund row in chronological order."""
    returns = []
    
    for month in MONTH_COLUMNS:
        if month not in row:
            print(f"Warning: Missing column '{month}' in fund data")
            return None
        try:
            value = float(row[month])
            returns.append(value)
        except ValueError:
            print(f"Warning: Invalid value '{row[month]}' for {month} in fund {row.get('Fund', 'Unknown')}")
            return None
    
    if len(returns) != 12:
        print(f"Warning: Expected 12 months of data, got {len(returns)}")
        return None

    return returns


def calculate_mean(values):
    """Calculate arithmetic mean of values."""
    return sum(values) / len(values)


def calculate_variance(values, mean):
    """Calculate population variance."""
    squared_diffs = [(v - mean) ** 2 for v in values]
    return sum(squared_diffs) / len(values)


def calculate_std_dev(variance):
    """Calculate standard deviation from variance."""
    return math.sqrt(variance)


def analyze_all_funds(rows):
    """
    Analyze all funds and calculate consistency metrics.
    Returns list of tuples: (fund_name, std_dev, mean, cv)
    Only includes funds with positive growth (mean > 0).
    """
    fund_results = []
    skipped_count = 0

    for row in rows:
        fund_name = row['Fund']
        monthly_returns = get_monthly_returns(row)
        
        if monthly_returns is None:
            print(f"Skipping {fund_name}: Invalid data")
            skipped_count += 1
            continue

        mean = calculate_mean(monthly_returns)
        
        # Filter out funds without positive growth
        if mean <= 0:
            print(f"Skipping {fund_name}: No positive growth (mean = {mean:.2f}%)")
            skipped_count += 1
            continue

        variance = calculate_variance(monthly_returns, mean)
        std_dev = calculate_std_dev(variance)
        cv = std_dev / mean if mean != 0 else float('inf')

        fund_results.append((fund_name, std_dev, mean, cv))
    
    print(f"\nProcessed {len(rows)} funds: {len(fund_results)} qualified, {skipped_count} skipped")
    return fund_results


def sort_by_consistency(fund_results):
    """Sort funds by Coefficient of Variation (ascending)."""
    return sorted(fund_results, key=lambda fund: fund[3])


def print_top_funds(sorted_funds, top_n=3):
    """Display top N funds with best consistency (lowest CV)."""
    if len(sorted_funds) < top_n:
        print(f"\nWarning: Only {len(sorted_funds)} funds qualified, showing all.")
        top_n = len(sorted_funds)
    
    if len(sorted_funds) == 0:
        print("\nNo funds met the criteria (positive growth with measurable consistency).")
        return
    
    print("\n" + "=" * 75)
    print(f"  TOP {top_n} MOST CONSISTENT FUNDS (Best Risk-Adjusted Performance)")
    print("=" * 75)
    print(f"{'Rank':<6} {'Fund Name':<15} {'Std Dev':<12} {'Mean Return':<14} {'CV':<10}")
    print("-" * 75)

    for rank in range(top_n):
        fund_name, std_dev, mean, cv = sorted_funds[rank]
        print(f"#{rank + 1:<5} {fund_name:<15} {std_dev:>8.4f}%    {mean:>10.4f}%     {cv:>8.4f}")

    print("=" * 75)
    print("\nKey Metrics:")
    print("  • Std Dev: Measures volatility (lower = more stable)")
    print("  • Mean Return: Average monthly return (must be positive)")
    print("  • CV: Std Dev / Mean (lower = better risk-adjusted consistency)")
    print("=" * 75)


def main():
    """Main entry point."""
    file_path = 'investment_fund_returns_100.csv'

    print("\n" + "=" * 75)
    print("  INVESTMENT FUND CONSISTENCY ANALYZER")
    print("=" * 75)
    print(f"\nReading data from: {file_path}")

    rows = read_csv(file_path)
    
    if rows is None:
        print("\nFailed to load data. Exiting.")
        sys.exit(1)
    
    print(f"Loaded {len(rows)} funds.\n")

    fund_results = analyze_all_funds(rows)
    
    if not fund_results:
        print("\nNo funds qualified for analysis. Check data quality.")
        sys.exit(1)

    sorted_funds = sort_by_consistency(fund_results)
    print_top_funds(sorted_funds, top_n=3)
if __name__ == '__main__':
    main()
