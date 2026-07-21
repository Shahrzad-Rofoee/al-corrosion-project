# Reconciling Contradictory Corrosion Trends in Recycled Al-Si Cast Alloys

A literature-based quantitative model explaining why some studies report increased localized corrosion susceptibility with higher recycled/end-of-life (EOL) content in Al-Si cast alloys, while others report no significant difference — using the Mn/Fe ratio and β-Al5FeSi phase morphology as the underlying explanatory variable, instead of raw scrap percentage.

## Overview

Increasing the recycled scrap content of Al-Si structural casting alloys (e.g. AlSi10MnMg) raises iron (Fe) content and promotes formation of the brittle, cathodic β-Al5FeSi intermetallic phase — a known driver of galvanic corrosion. However, published experimental studies disagree on whether this actually worsens real-world corrosion behavior. This project synthesizes data from 12 peer-reviewed sources into a simple, transparent **Galvanic Risk Index (GRI)** model to explain that disagreement.

**This is a fully literature-based / computational project — no laboratory work was performed.** All compositional and electrochemical values used are transcribed from cited peer-reviewed sources.
## Methodology

1. **Literature data mining** — quantitative and qualitative data extracted from 12 peer-reviewed/patent sources into `data/corrosion_literature_dataset.csv`.
2. **Modeling** — a Galvanic Risk Index (GRI) computed from the Mn/Fe ratio, combining a literature-anchored β-phase morphology transfer function with electrochemical potential data (Birbilis & Buchheit, 2005).
3. **Validation** — model output compared against reported outcomes from studies that found increased corrosion susceptibility (e.g. Ando et al., 2023) versus studies that found no significant difference (Berlanga et al., 2019).

## Repository Structure

```
al-corrosion-project/
├── data/                          # raw literature dataset + computed outputs
├── src/                           # Python analysis code
├── figures/                       # generated figures
├── report/                        # final paper-style report
├── README.md
├── LICENSE
└── requirements.txt
```
## How to Run

```bash
python -m venv venv
venv\Scripts\Activate      # Windows
pip install -r requirements.txt
cd src
python galvanic_risk_model.py
```

## Key References

- Piątkowski, J. et al. (2025). *Materials*, 18(5), 1119.
- Birbilis, N., & Buchheit, R. G. (2005). *J. Electrochem. Soc.*, 152(4), B140–B151.
- Ando, Y. et al. (2023). Proc. 62nd COM, Springer, pp. 361–365.
- Berlanga, C. et al. (2019). *Mater. Today Proc.*, 10, 312–318.

(Full reference list with all 12 sources is in `report/`.)

## Limitations

The Mn/Fe → β-phase-fraction transfer function is a literature-anchored logistic curve, not a regression fitted to numeric data — the literature does not provide enough paired data points to fit one credibly. See the full report for details.