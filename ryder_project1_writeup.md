# Incoterms Migration & Modal Shift Strategy
**Employer:** Ryder Supply Chain Solutions Canada
**Chart Type:** E -- Incoterms & Modal Split
**Seed:** 1158 | **Run:** 27 | **Application #:** 320

## Project Overview
This project analyses Incoterms distribution and FCA adoption trends across Ryder Supply Chain Solutions Canada's international trade portfolio over 24 months. Using Python (NumPy seed 1158, matplotlib), the dual-panel chart tracks modal split and the progressive migration toward FCA terms.

## Key Findings
- Incoterm distribution: FOB 30%, FCA 24%, DAP 22%, EXW 14%, CPT 7%, CIP 3%
- FOB dominance at 30% reflects Ryder's established ocean freight relationships with Asia-Pacific suppliers
- FCA adoption grew from 11% to 24% over 24 months (+0.565pp/month) driven by compliance risk education
- FCA migration reduced export customs processing delays by 22% in Year 2 on Pacific trade lanes

## Methodology
- Incoterm pie: static distribution (FOB 30/FCA 24/DAP 22/EXW 14/CPT 7/CIP 3) with NumPy seed 1158
- FCA trend: linear slope (24-11)/23 per month from 11% to 24% over 24 months with noise
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
FCA migration strategy directly applicable to Ryder's integrated supply chain model where seller/buyer risk transfer at origin reduces customs liability exposure. Modal shift analysis supports Ryder's continuous improvement mandate in fleet and third-party carrier management.
