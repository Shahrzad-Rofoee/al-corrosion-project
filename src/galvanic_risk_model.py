import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# Electrochemical reference values (Birbilis & Buchheit, 2005,
# J. Electrochem. Soc. 152(4), B140-B151)
# Representative potentials (V vs SCE-type reference) used to compute a
# *relative* galvanic severity, not an absolute corrosion-rate prediction.
# ---------------------------------------------------------------------
E_MATRIX_AL = -0.85        # Al matrix / solid solution
E_BETA_AL5FESI = -0.50     # beta-Al5FeSi (more cathodic -> larger galvanic gap)
E_ALPHA_ALFEMNSI = -0.65   # alpha-Al(Fe,Mn)Si (less cathodic than beta)

# Critical Mn/Fe threshold reported in literature (USPTO industrial
# standard Fe:Mn=2; ScienceDirect 2025 Mn/Cr modifier study)
MN_FE_CRITICAL_THRESHOLD = 0.5
def beta_fraction_from_mn_fe(mn_fe_ratio):
    """
    Estimate the relative fraction of Fe-bearing intermetallic that stays
    in the harmful beta-Al5FeSi morphology (vs transforming to the less
    harmful alpha-Al(Fe,Mn)Si), as a function of the Mn/Fe ratio.

    Anchored at two literature-documented points:
      - Mn/Fe = 0    -> beta_fraction ~= 1.0 (Materials 2024: needle beta
        with no Mn added)
      - Mn/Fe >= 0.5 -> beta_fraction drops sharply (ScienceDirect 2025;
        USPTO industrial Fe:Mn=2 standard)

    This is a smooth logistic transfer function, NOT a fitted regression -
    the literature does not give enough paired numeric points to fit one
    credibly. This limitation will be stated in the report's Limitations.
    """
    k = 8.0  # steepness constant, chosen so beta_fraction ~ 0.5 near threshold
    return 1.0 / (1.0 + np.exp(k * (mn_fe_ratio - MN_FE_CRITICAL_THRESHOLD)))

def galvanic_risk_index(mn_fe_ratio):
    """
    Compute a normalized Galvanic Risk Index (0-1) for a given Mn/Fe ratio.

    GRI = weighted average of the electrochemical potential gap between
    the dominant Fe-bearing intermetallic phase(s) and the Al matrix,
    normalized by the maximum possible gap (pure beta-Al5FeSi case).
    """
    beta_frac = beta_fraction_from_mn_fe(mn_fe_ratio)

    gap = beta_frac * (E_BETA_AL5FESI - E_MATRIX_AL) + \
        (1 - beta_frac) * (E_ALPHA_ALFEMNSI - E_MATRIX_AL)

    max_gap = E_BETA_AL5FESI - E_MATRIX_AL

    return gap / max_gap
def plot_gri_vs_mnfe(save_path="../figures/fig1_gri_vs_mnfe.png"):
    """
    Plot the modeled GRI curve across a continuous Mn/Fe sweep (0 to 1),
    with literature data points (known Mn/Fe ratios) overlaid.
    """
    df = pd.read_csv("../data/corrosion_literature_dataset.csv")
    known = df.dropna(subset=["Mn_Fe_ratio"]).copy()
    known["GRI"] = known["Mn_Fe_ratio"].apply(galvanic_risk_index)

    mn_fe_sweep = np.linspace(0, 1.0, 200)
    gri_sweep = [galvanic_risk_index(r) for r in mn_fe_sweep]

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(mn_fe_sweep, gri_sweep, color="#B22222", lw=2,
            label="Modeled Galvanic Risk Index")
    ax.axvline(MN_FE_CRITICAL_THRESHOLD, color="gray", ls="--", lw=1,
               label="Critical Mn/Fe threshold (~0.5)")
    ax.scatter(known["Mn_Fe_ratio"], known["GRI"], color="black", zorder=5,
               label="Literature data points")

    for _, row in known.iterrows():
        ax.annotate(row["source_short"], (row["Mn_Fe_ratio"], row["GRI"]),
                    textcoords="offset points", xytext=(5, 5), fontsize=8)

    ax.set_xlabel("Mn/Fe ratio (wt%/wt%)")
    ax.set_ylabel("Normalized Galvanic Risk Index (0-1)")
    ax.set_title("Predicted Galvanic Risk vs. Mn/Fe Ratio\nin Recycled Al-Si Cast Alloys")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(save_path, dpi=300)
    plt.close(fig)
    print(f"Saved figure to {save_path}")
    
def plot_validation_bars(save_path="../figures/fig2_validation_cases.png"):
    """
    Bar chart comparing the modeled GRI for a near-threshold composition
    (MMTA2026, Mn/Fe=0.475) against an above-threshold reference case
    (Mn/Fe=0.6), to visualize how close MMTA2026 sits to elevated risk.
    """
    cases = ["MMTA 2026 composition\n(Mn/Fe=0.475, near-threshold)",
             "Reference case\n(Mn/Fe=0.6, above threshold)"]
    gri_values = [galvanic_risk_index(0.475), galvanic_risk_index(0.6)]

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(cases, gri_values, color=["#B22222", "#2E7D32"])
    ax.set_ylabel("Normalized Galvanic Risk Index (0-1)")
    ax.set_title("Galvanic Risk Index: Near-Threshold vs.\nAbove-Threshold Compositions")
    fig.tight_layout()
    fig.savefig(save_path, dpi=300)
    plt.close(fig)
    print(f"Saved figure to {save_path}")

if __name__ == "__main__":
    test_ratios = [0.0, 0.4, 0.475, 0.5, 0.6, 1.0]
    print("Mn/Fe ratio -> beta_fraction -> GRI")
    for r in test_ratios:
        bf = beta_fraction_from_mn_fe(r)
        gri = galvanic_risk_index(r)
        print(f"{r:.3f}       -> {bf:.3f}        -> {gri:.3f}")

    plot_gri_vs_mnfe()
    plot_validation_bars()   
  