# Investment Fund Consistency Analysis

Analyzes 100 investment funds to identify the top 3 with the most consistent growth based on 12 months of returns. Uses Coefficient of Variation (CV) as the primary metric for risk-adjusted consistency.

## Approach

**Metric:** Coefficient of Variation (CV) = Standard Deviation / Mean Return

**Why CV over standard deviation?**
- Standard deviation alone doesn't account for return magnitude
- A fund with 2% volatility and 10% returns is better than one with 0.5% volatility and 1% returns
- CV normalizes volatility per unit of return, enabling fair comparison

**Filtering Criteria:**
- Only funds with positive average returns (mean > 0) qualify
- Funds with invalid or missing data are excluded

## Implementation Details

### Key Features

**Data Validation:**
- Explicit month column handling ensures chronological order
- Validates all 12 months present
- Handles missing/malformed data gracefully

**Error Handling:**
- File not found detection
- Empty file validation
- Invalid value handling
- Graceful degradation

**No External Dependencies:**
- Uses only Python built-in modules (`csv`, `math`, `sys`)
- Runs immediately without installation

## Usage

```bash
python fund_analysis.py
```

### Example Output

```
===========================================================================
  TOP 3 MOST CONSISTENT FUNDS (Best Risk-Adjusted Performance)
===========================================================================
Rank   Fund Name       Std Dev      Mean Return    CV        
---------------------------------------------------------------------------
#1     Fund_9            2.5719%        6.3950%       0.4022
#2     Fund_55           2.3036%        4.0950%       0.5625
#3     Fund_10           3.4743%        5.4117%       0.6420
===========================================================================
```

## Project Structure

```
fund-consistency-analyzer/
├── fund_analysis.py              # Main analysis script
├── investment_fund_returns_100.csv  # Sample data (100 funds × 12 months)
├── requirements.txt              # Documentation only
└── README.md                     # This file
```

## Technical Notes

**Coefficient of Variation Interpretation:**
- CV < 0.5: Excellent risk-adjusted consistency
- CV 0.5-1.0: Good consistency
- CV > 1.0: Higher volatility relative to returns

**Why Population Variance (not Sample)?**
- We have complete data (all 12 months), not a sample
- Using population formula (divide by n, not n-1) is appropriate

---

**Requirements Satisfied:**
- ✅ Defined method to measure consistency (Coefficient of Variation)
- ✅ Returns top 3 most consistent funds
- ✅ Filters for positive growth
- ✅ Handles edge cases and invalid data
- ✅ Clear, maintainable code structure
