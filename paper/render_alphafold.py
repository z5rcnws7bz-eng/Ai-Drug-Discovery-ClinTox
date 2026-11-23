"""
Render the AlphaFold prediction for hERG (KCNH2) coloured by confidence.

Source: AlphaFold Protein Structure Database, entry AF-Q12809-F1 (version 6,
model created 2025-08-01), https://alphafold.ebi.ac.uk/entry/Q12809
Jumper et al. (2021) and Varadi et al. (2024) are the citations AlphaFold DB
asks users to give; confirm them before publishing.

This is a PREDICTED structure. The panel is drawn in AlphaFold's own pLDDT
colour scheme precisely so the prediction's confidence is visible rather than
hidden: large parts of this protein are predicted with very low confidence,
and the figure says so.

    ~/miniforge3/envs/clintox/bin/python3 paper/render_alphafold.py <ca_plddt.json> <out.png>
"""

import json
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# AlphaFold DB's published pLDDT colour scheme
BANDS = [
    (90, 100, "#0053D6", "Very high (pLDDT > 90)"),
    (70, 90, "#65CBF3", "Confident (90 > pLDDT > 70)"),
    (50, 70, "#FFDB13", "Low (70 > pLDDT > 50)"),
    (0, 50, "#FF7D45", "Very low (pLDDT < 50)"),
]

# hERG landmarks, for orientation of the reader rather than of the structure
PORE = (548, 670)
FILTER = (624, 628)


def band_colour(p):
    for lo, hi, col, _ in BANDS:
        if p > lo:
            return col
    return BANDS[-1][2]


def smooth(xyz, passes=4):
    p = xyz.copy()
    for _ in range(passes):
        q = p.copy()
        q[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4.0
        p = q
    return p


def upright(xyz):
    """Longest extent vertical, second-longest horizontal."""
    c = xyz - xyz.mean(axis=0)
    _, _, vt = np.linalg.svd(c, full_matrices=False)
    # rows of vt are principal axes, largest first
    basis = np.vstack([vt[1], vt[2], vt[0]])   # -> x, y, depth=z... then z up
    out = c @ basis.T
    return out[:, [0, 2, 1]]                   # put principal axis on y


def main():
    data = json.load(open(sys.argv[1]))
    out = sys.argv[2]

    xyz = np.column_stack([data["x"], data["y"], data["z"]]).astype(float)
    plddt = np.asarray(data["plddt"], dtype=float)
    resi = np.asarray(data["resi"], dtype=int)

    p = smooth(upright(xyz))

    fig = plt.figure(figsize=(11.5, 5.9), dpi=260)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.05, 1.0], wspace=0.12)

    # ---- panel A: structure, depth-sorted, coloured by confidence ---------
    ax = fig.add_subplot(gs[0, 0])
    segs = []
    for i in range(len(p) - 1):
        if resi[i + 1] - resi[i] != 1:
            continue
        depth = 0.5 * (p[i, 2] + p[i + 1, 2])
        conf = 0.5 * (plddt[i] + plddt[i + 1])
        segs.append((depth, p[i, 0], p[i, 1], p[i + 1, 0], p[i + 1, 1],
                     band_colour(conf), conf))
    d = np.array([s[0] for s in segs])
    lo, hi = d.min(), d.max()
    span = max(hi - lo, 1e-6)

    for dep, x0, y0, x1, y1, col, conf in sorted(segs, key=lambda s: s[0]):
        t = (dep - lo) / span
        c = min(max((conf - 30.0) / 60.0, 0.0), 1.0)      # 0 at pLDDT 30
        rgb = np.array(matplotlib.colors.to_rgb(col))
        shade = rgb * (0.55 + 0.45 * t) + (1 - (0.55 + 0.45 * t))
        ax.plot([x0, x1], [y0, y1], color=shade,
                lw=(0.5 + 2.6 * c) * (0.55 + 0.45 * t),
                alpha=0.45 + 0.55 * c,
                solid_capstyle="round", zorder=1 + t + 2 * c)

    sel = (resi >= FILTER[0]) & (resi <= FILTER[1])
    if sel.any():
        ax.scatter(p[sel, 0], p[sel, 1], s=58, facecolor="none",
                   edgecolor="#111111", linewidths=1.6, zorder=60)
        ax.annotate("K$^+$ selectivity filter\n(S624–G628)",
                    xy=(p[sel, 0].mean(), p[sel, 1].mean()),
                    xytext=(0.03, 0.92), textcoords="axes fraction",
                    fontsize=8.5, color="#111111",
                    arrowprops=dict(arrowstyle="-", color="#111111", lw=1.0))

    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.set_title("A   Predicted structure, coloured by confidence",
                 loc="left", fontsize=11, fontweight="bold")

    counts = {lab: float(((plddt > lo_) & (plddt <= hi_)).mean() * 100)
              for lo_, hi_, _, lab in BANDS}
    ax.legend(handles=[Patch(facecolor=c, edgecolor="none",
                             label=f"{lab}  —  {counts[lab]:.0f}%")
                       for _, _, c, lab in BANDS],
              loc="lower left", fontsize=7.6, frameon=True, framealpha=0.95,
              borderpad=0.6, labelspacing=0.5)

    # ---- panel B: confidence along the sequence --------------------------
    ax2 = fig.add_subplot(gs[0, 1])
    for lo_, hi_, col, _ in BANDS:
        ax2.axhspan(lo_, hi_, color=col, alpha=0.16, lw=0)
    ax2.fill_between(resi, plddt, 0, color="#2E5E8E", alpha=0.20, lw=0)
    ax2.plot(resi, plddt, color="#1A3C63", lw=0.8)
    ax2.axvspan(*PORE, color="#9D2235", alpha=0.10, lw=0)
    ax2.text(np.mean(PORE), 101, "pore domain", ha="center", fontsize=8.5,
             color="#9D2235")
    ax2.axvline(FILTER[0], color="#111111", lw=0.8, ls="--")
    ax2.set_xlim(resi.min(), resi.max())
    ax2.set_ylim(0, 108)
    ax2.set_yticks([0, 50, 70, 90, 100])
    ax2.set_xlabel("Residue number", fontsize=9.5)
    ax2.set_ylabel("pLDDT", fontsize=9.5)
    ax2.tick_params(labelsize=8.5)
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    ax2.set_title("B   Confidence along the sequence",
                  loc="left", fontsize=11, fontweight="bold")
    ax2.text(0.99, 0.04,
             f"mean pLDDT {plddt.mean():.1f} over {len(plddt)} residues",
             transform=ax2.transAxes, ha="right", fontsize=8.2, color="#555B66")

    fig.suptitle("hERG (KCNH2) — AlphaFold prediction, not an experimental "
                 "structure", fontsize=12.5, fontweight="bold", y=0.985)
    fig.text(0.5, 0.055,
             "AlphaFold Protein Structure Database entry AF-Q12809-F1 (v6), "
             "https://alphafold.ebi.ac.uk/entry/Q12809",
             ha="center", fontsize=7.8, color="#555B66")
    fig.text(0.5, 0.020,
             "Thinner, paler trace means lower confidence; nothing is removed. "
             "Large low-confidence regions are predicted disorder, not drawing "
             "errors.",
             ha="center", fontsize=7.8, color="#555B66")
    fig.subplots_adjust(top=0.88, bottom=0.17)
    fig.savefig(out, facecolor="white")
    print(f"wrote {out}")
    print(f"  residues {len(plddt)}, mean pLDDT {plddt.mean():.1f}")
    for lab, pct in counts.items():
        print(f"  {lab}: {pct:.1f}%")


if __name__ == "__main__":
    main()
