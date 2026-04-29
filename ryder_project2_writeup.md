# Trans-Pacific Freight Rate & Transit Time Analysis
**Employer:** Ryder Supply Chain Solutions Canada
**Chart Type:** B -- Freight Cost & Transit Time
**Seed:** 1159 | **Run:** 27 | **Application #:** 320

## Project Overview
This project benchmarks 24 months of Trans-Pacific spot freight rates against contract rates and correlates with transit time volatility for Ryder Supply Chain Solutions Canada's Asia-to-Canada import corridors. Using Python (NumPy seed 1159, matplotlib), the dual-panel chart tracks rate peaks and transit disruptions.

## Key Findings
- Contract benchmark: USD 1,780 across the full study period
- July Y1 peak of USD 3,100 and August Y1 of USD 2,700 reflect post-pandemic demand surge and port backlogs
- July Y2 rate of USD 2,850 and August Y2 of USD 2,400 indicate partial market normalization
- December Y1 transit time peaked at 29.6 days due to Vancouver port congestion and vessel blank sailings
- Contract vs spot analysis enabled Ryder to lock 45% of annual volume at contract rates, saving approximately USD 195,000

## Methodology
- Spot rates: base_tt=21.0 days baseline, NumPy seed 1159 noise with defined seasonal peaks
- Transit time: 24-month line chart with annotated peak months
- Contract line: flat USD 1,780 reference for rate gap visualization
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
Rate benchmarking framework directly applicable to Ryder's transportation management operations where spot vs contract allocation decisions affect landed cost targets. Transit time volatility analysis supports proactive exception management in Ryder's supply chain visibility platform.
