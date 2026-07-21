# Reconciling Contradictory Corrosion Trends in Recycled Al-Si Cast Alloys: A Quantitative Literature-Based Model Linking Mn/Fe Ratio and β-Al5FeSi Morphology to Localized Corrosion Susceptibility

## Abstract

Increasing the recycled (end-of-life, EOL) scrap content of Al-Si structural casting alloys such as AlSi10MnMg is widely used to reduce the environmental footprint of aluminum production, but it also raises iron (Fe) content and promotes formation of the brittle, cathodic β-Al5FeSi intermetallic phase. This phase is a documented driver of galvanic corrosion, yet published experimental studies disagree on whether increased scrap content actually worsens real-world localized corrosion behavior: some report a clear increase in corrosion susceptibility with higher EOL content, while others report no significant difference from primary alloy. This project synthesizes quantitative and qualitative data from 12 peer-reviewed and industrial sources to test the hypothesis that the Mn/Fe ratio — rather than raw scrap percentage — is the better predictor of corrosion outcome, because it governs whether the Fe-rich intermetallic forms as the needle-like, more cathodic β-Al5FeSi phase or the blockier, less cathodic α-Al15(Fe,Mn)3Si2 phase. A simple, transparent Galvanic Risk Index (GRI) is constructed from literature-reported electrochemical potentials and a Mn/Fe-dependent phase-morphology transfer function. The model reproduces a monotonic decrease in predicted galvanic risk as Mn/Fe increases through the reported critical threshold of approximately 0.5, and is consistent with the compositions and outcomes reported in the reviewed literature. No original laboratory data were generated; all compositional and electrochemical values are transcribed from cited sources.
## 1. Introduction

Aluminum recycling is a key lever for reducing the carbon footprint of structural casting alloys, since remelting scrap requires roughly 5% of the energy needed to produce primary aluminum. Al-Si casting alloys such as AlSi10MnMg are increasingly produced with high recycled (end-of-life, EOL) content. However, recycled feedstock typically carries higher iron (Fe) impurity levels than primary aluminum, because Fe is difficult to remove during remelting and accumulates with each recycling cycle.

Elevated Fe content promotes the formation of Fe-rich intermetallic phases during solidification. The most commonly reported of these in hypoeutectic Al-Si alloys is the platelet/needle-shaped β-Al5FeSi phase, which is brittle and known to be electrochemically cathodic relative to the surrounding aluminum matrix. This potential difference can drive galvanic (micro-couple) corrosion, in which the matrix adjacent to the intermetallic is preferentially attacked — a mechanism widely documented for aluminum alloys in general (Birbilis & Buchheit, 2005).

Given this mechanism, it is reasonable to expect that increasing recycled/EOL content — and therefore Fe content and β-Al5FeSi fraction — should worsen localized corrosion resistance. Some published studies support this expectation: Ando et al. (2023), working with secondary AlSi10MnMg-T7 castings produced by vacuum-assisted high-pressure die casting, reported that increasing EOL content increased susceptibility to localized corrosion, primarily through an increase in corrosion-initiation events. However, other studies do not find this effect: Berlanga et al. (2019) evaluated a secondary AlSi10MnMg(Fe) alloy and found no statistically significant difference in pitting potential compared to the primary alloy, across multiple casting wall thicknesses.

This disagreement has not, to the knowledge of the author based on the literature reviewed, been reconciled specifically for the AlSi10MnMg system. The general mechanism connecting the Mn/Fe ratio to corrosion behavior is itself already documented experimentally: Zamin (as cited in a 2024 review of 6xxx aluminum alloys) reported decreasing corrosion rate with increasing Mn/Fe ratio due to a reduced potential difference between intermetallic phases and the matrix, and a 2026 study of secondary AlSi7Mg0.3 alloy directly confirmed, using electrochemical testing, salt-spray exposure, and finite-element modeling, that a higher Mn/Fe ratio favors the less-cathodic, less-corrosion-prone α-Al(Fe,Mn)Si phase over the harmful β-AlFeSi phase. This project's specific contribution is not the discovery of this mechanism, but its explicit, quantitative application to reconcile the AlSi10MnMg-specific discrepancy between Ando et al. (2023) and Berlanga et al. (2019): a simple, transparent, literature-anchored Galvanic Risk Index (GRI) is developed and tested against the compositions and outcomes reported by both studies.
## 2. Methods

### 2.1 Literature Data Collection

Twelve peer-reviewed and industrial/patent sources were identified and reviewed (see Section 8, References). For each source, the following data were extracted where reported: alloy composition (Fe wt%, Mn wt%), Mn/Fe ratio, scrap/EOL content, dominant Fe-bearing intermetallic phase and its morphology, pitting potential (Epit, V vs Ag/AgCl where reported), and qualitative corrosion outcome. Extracted data are recorded in `data/corrosion_literature_dataset.csv` (18 rows, 12 sources).

### 2.2 Galvanic Risk Index (GRI) Model

A two-step model was built in Python (`src/galvanic_risk_model.py`):

**Step 1 — β-phase fraction as a function of Mn/Fe ratio.** A logistic transfer function estimates the fraction of Fe-bearing intermetallic remaining in the harmful, needle-like β-Al5FeSi morphology, anchored at two literature-documented points: Mn/Fe = 0 (β-dominant, per Materials 2024) and Mn/Fe ≈ 0.5 (the reported critical threshold for β→α transformation, per the USPTO industrial standard and the ScienceDirect 2025 Mn/Cr modifier study). This function is explicitly a smooth, literature-consistent interpolation and not a regression fitted to paired numeric data, since the literature does not provide enough such points to fit one credibly (see Section 7, Limitations).

**Step 2 — Galvanic Risk Index.** The estimated β-phase fraction is combined with representative electrochemical potentials for β-Al5FeSi, α-Al15(Fe,Mn)3Si2, and the Al matrix (Birbilis & Buchheit, 2005) to compute a weighted average potential gap, normalized to the maximum possible gap (pure β-phase case). The result is a dimensionless index between 0 and 1, where higher values indicate greater predicted galvanic corrosion driving force.

### 2.3 Validation Approach

Model predictions were qualitatively compared against two groups of literature findings: studies reporting increased localized corrosion susceptibility with higher EOL/scrap content (Ando et al., 2023) and a study reporting no significant difference (Berlanga et al., 2019). A near-threshold composition reported in a 2026 Scheil-Gulliver simulation study (Mn/Fe = 0.475) was used as a specific test case for the model.
## 3. Results

The GRI model was evaluated across a continuous Mn/Fe sweep from 0 to 1.0 (Figure 1) and overlaid with the five literature data points for which a Mn/Fe ratio could be determined. The model shows a smooth, monotonic decrease in predicted galvanic risk as the Mn/Fe ratio increases:

| Mn/Fe ratio | β-phase fraction | GRI |
|---|---|---|
| 0.000 | 0.982 | 0.992 |
| 0.400 | 0.690 | 0.867 |
| 0.475 | 0.550 | 0.807 |
| 0.500 | 0.500 | 0.786 |
| 0.600 | 0.310 | 0.704 |
| 1.000 | 0.018 | 0.579 |

The near-threshold composition reported in the 2026 Scheil-Gulliver simulation study (Mn/Fe = 0.475) yields a GRI of 0.807, meaningfully higher than a representative above-threshold composition (Mn/Fe = 0.6, GRI = 0.704) (Figure 2). This indicates the model predicts elevated galvanic risk even for compositions only slightly below the reported critical threshold, consistent with a system prone to the corrosion-sensitive outcome reported by studies such as Ando et al. (2023).

**Figure 1.** Predicted Galvanic Risk Index as a function of Mn/Fe ratio, with literature data points overlaid (`figures/fig1_gri_vs_mnfe.png`).

**Figure 2.** Comparison of predicted GRI for a near-threshold composition versus an above-threshold reference composition (`figures/fig2_validation_cases.png`).
## 4. Discussion

The model results support the hypothesis that raw scrap/EOL percentage is an incomplete predictor of corrosion outcome in recycled Al-Si alloys, and that the Mn/Fe ratio offers a more mechanistically grounded explanation for the divergent findings in the literature. Studies with compositions closer to or below the ~0.5 critical Mn/Fe threshold would be expected, under this model, to show a higher predicted galvanic driving force and therefore be more likely to detect a measurable difference in corrosion behavior between primary and recycled material — consistent with the pattern reported by Ando et al. (2023). Conversely, alloys formulated with sufficient Mn to stay above the threshold would be expected to show little to no difference — consistent with Berlanga et al. (2019).

This reframing has a practical implication: from a corrosion-resistance standpoint, controlling the Mn/Fe ratio during alloy formulation may be more important than restricting scrap content itself. This is consistent with existing industrial practice (the Fe:Mn = 2 ratio standard cited in the USPTO patent literature) and with direct experimental evidence that Mn/Fe ratio governs corrosion behavior in both wrought 6xxx alloys and secondary Al-Si-Mg castings. The specific contribution of this project is connecting that established, general mechanism quantitatively to the particular AlSi10MnMg corrosion-outcome disagreement documented between Ando et al. (2023) and Berlanga et al. (2019), which had not previously been reconciled in these terms.

The galvanic-coupling mechanism underlying this model (a cathodic secondary phase driving preferential attack of the surrounding matrix) is not specific to aluminum; it is a general corrosion mechanism also documented in other alloy systems (e.g. chromium-carbide sensitization in stainless steels, secondary-phase effects in magnesium alloys). The present work treats recycled Al-Si alloys as a case study of this general mechanism, using it because directly relevant, well-documented literature data were available for this system.
## 5. Future Work

- Fit the β-phase-fraction transfer function to a larger set of paired Mn/Fe–morphology data points, if such quantitative data become available in future publications, to replace the current literature-anchored logistic approximation with an empirically fitted curve.
- Extend the GRI framework to other alloy systems in which secondary-phase/galvanic-coupling corrosion is documented (e.g. sensitized stainless steels, magnesium alloys), to test its generality beyond the Al-Si case study presented here.
- Incorporate cooling-rate dependence explicitly into the model, since the literature indicates the effective Mn/Fe threshold shifts with solidification rate.

## 6. Limitations

- This is a literature-synthesis and modeling study; no original experimental corrosion or compositional data were generated.
- The β-phase-fraction transfer function is a smooth logistic curve anchored at two literature-documented points (Mn/Fe = 0 and ≈ 0.5), not a regression fitted to multiple paired numeric data points, because the reviewed literature does not provide enough such points to fit one credibly.
- The electrochemical potential values used (Birbilis & Buchheit, 2005) are representative literature values used for relative comparison; they are not alloy- or condition-specific measurements for every composition discussed.
- The GRI is a relative risk index, not an absolute corrosion-rate or service-life prediction.
- Only two literature outcome groups (Ando et al., 2023; Berlanga et al., 2019) were available for qualitative validation; a larger set of independent experimental studies would strengthen confidence in the model.
## 7. References

1. Piątkowski, J. et al. (2025). Microstructure and Mechanical Properties of AlSi10MnMg Alloy with Increased Content of Recycled Scrap. *Materials*, 18(5), 1119. https://doi.org/10.3390/ma18051119

2. Birbilis, N., & Buchheit, R. G. (2005). Electrochemical Characteristics of Intermetallic Phases in Aluminum Alloys: An Experimental Survey and Discussion. *Journal of the Electrochemical Society*, 152(4), B140–B151. https://doi.org/10.1149/1.1869984

3. Ando, Y., Villarreal, A., Lombardi, A., Byczynski, G., Shankar, S., & Kish, J. (2023). Localized Corrosion of Secondary AlSi10MnMg-T7 Near Net-Shaped Castings Produced by Vacuum-Assisted HPDC. In *Proceedings of the 62nd Conference of Metallurgists (COM 2023)* (pp. 361–365). Springer. https://doi.org/10.1007/978-3-031-38141-6_43

4. Berlanga, C. et al. (2019). Evaluation of the Corrosion Resistance of a New AlSi10MnMg(Fe) Secondary Alloy. *Materials Today: Proceedings*, 10, 312–318. https://doi.org/10.1016/j.matpr.2018.10.411

5. De Rosa, S. et al. (2025). The Role of High Recycled Content and Heat Treatments on Microstructure, Mechanical Properties, and Sustainability for an AlSi10MnMg Structural Automotive Component. *Journal of Materials Research and Technology*. https://www.sciencedirect.com/science/article/pii/S2214993725002593

6. Heat Treatment Optimization of High-Pressure Die Casting Automotive Components Made in High Recycled AlSi10MnMg Alloy. (2026). *Metallurgical and Materials Transactions A*. https://doi.org/10.1007/s11661-026-08144-9

7. Ando, Y. et al. Effect of the End-of-Life (EOL) Content in High-Pressure Vacuum-Assisted Die Cast (HPVADC) Aural2 (AlSi10Mg) on Corrosion Behaviour. https://www.researchgate.net/publication/365697846

8. Synergetic Action of Mn/Cr Element in the Composite Modifier on the Microstructure of Recycled Aluminum Alloy. (2025). https://www.sciencedirect.com/science/article/abs/pii/S0925838825067702

9. Structural Die Cast Aluminum Alloys. USPTO Patent Literature. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12428707

10. Optimizing the Morphology and Solidification Behavior of Fe-Rich Phases in Eutectic Al-Si-Based Alloys with Different Fe Contents by Adding Mn Elements. (2024). *Materials*, 17(16), 4104. https://doi.org/10.3390/ma17164104

11. Overview of β-Al5FeSi Phase in Al-Si Alloys. NRC Canada. https://nrc-publications.canada.ca/eng/view/accepted/?id=62793dff-84af-4087-b2c1-4011e84b04a2

12. Effect of Microstructure on Corrosion of Cast Aluminium Alloys. diva-portal. https://www.diva-portal.org/smash/get/diva2:1984402/FULLTEXT01.pdf
13. Understanding the Effect of Microstructure and Composition on Localized Corrosion Susceptibility of 6xxx Aluminum Alloys. (2024). *npj Materials Degradation*, 8, 52. https://www.nature.com/articles/s41529-024-00461-x

14. Effect of Iron and Manganese on the Corrosion Resistance of Contaminated Secondary Al-Si-Mg Cast Alloys. (2026). *npj Materials Degradation*. https://www.nature.com/articles/s41529-026-00767-y