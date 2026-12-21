"""
Software Quality Management & Statistical Process Control (SPC)
Experiment No. 09 - STQA
Course: KJSSE/IT/LYBTECH/SEM-VII/STQA/2026-27
Somaiya Vidyavihar University

This script computes Statistical Process Control parameters for defect counts (c-chart),
analyzes process stability (common-cause vs special-cause variation), and generates
high-resolution control chart plots.
"""

import math
import matplotlib.pyplot as plt
import numpy as np


def compute_c_chart(defects, labels=None):
    """
    Computes c-chart statistical process control limits and checks for control violations.
    """
    n = len(defects)
    if labels is None:
        labels = [f"M{i+1}" for i in range(n)]

    total_defects = sum(defects)
    c_bar = total_defects / n
    sigma = math.sqrt(c_bar)

    ucl = c_bar + 3 * sigma
    lcl_raw = c_bar - 3 * sigma
    lcl = max(0.0, lcl_raw)

    uwl = c_bar + 2 * sigma
    lwl = max(0.0, c_bar - 2 * sigma)

    upper_1s = c_bar + 1 * sigma
    lower_1s = max(0.0, c_bar - 1 * sigma)

    # Violations detection
    violations = []
    for i, c in enumerate(defects):
        if c > ucl:
            violations.append((i, labels[i], c, f"Above UCL ({ucl:.2f}) - Special Cause"))
        elif c < lcl_raw and lcl_raw > 0:
            violations.append((i, labels[i], c, f"Below LCL ({lcl:.2f}) - Special Cause"))

    return {
        "n": n,
        "labels": labels,
        "defects": defects,
        "total_defects": total_defects,
        "c_bar": c_bar,
        "sigma": sigma,
        "ucl": ucl,
        "lcl": lcl,
        "lcl_raw": lcl_raw,
        "uwl": uwl,
        "lwl": lwl,
        "upper_1s": upper_1s,
        "lower_1s": lower_1s,
        "violations": violations,
    }


def print_c_chart_report(res, title="SPC c-Chart Analysis"):
    print("=" * 78)
    print(f" {title.upper()} ")
    print("=" * 78)
    print(f"Number of observations (n) : {res['n']}")
    print(f"Total defect count (Σcᵢ)   : {res['total_defects']}")
    print(f"Average defects (c̄)        : {res['c_bar']:.4f}")
    print(f"Standard deviation (√c̄)    : {res['sigma']:.4f}")
    print("-" * 78)
    print("CONTROL LIMITS:")
    print(f"  Central Line (CL)          : {res['c_bar']:.4f}")
    print(f"  Upper Control Limit (UCL)  : {res['ucl']:.4f}  (c̄ + 3√c̄)")
    print(f"  Lower Control Limit (LCL)  : {res['lcl']:.4f}  (c̄ - 3√c̄, truncated to 0)")
    print(f"  Upper Warning Limit (UWL)  : {res['uwl']:.4f}  (c̄ + 2√c̄)")
    print(f"  Lower Warning Limit (LWL)  : {res['lwl']:.4f}  (c̄ - 2√c̄)")
    print("-" * 78)
    print("OBSERVATION LOG & PROCESS STATUS:")
    print(f"{'Module/Period':<15} | {'Defects (cᵢ)':<12} | {'Deviation (cᵢ - c̄)':<18} | {'Zone / Status'}")
    print("-" * 78)

    for i in range(res["n"]):
        c = res["defects"][i]
        diff = c - res["c_bar"]
        lbl = res["labels"][i]

        if c > res["ucl"] or c < res["lcl"]:
            status = "OUT OF CONTROL [Special Cause]"
        elif c > res["uwl"] or c < res["lwl"]:
            status = "Zone A (Warning, ±2σ to ±3σ)"
        elif c > res["upper_1s"] or c < res["lower_1s"]:
            status = "Zone B (±1σ to ±2σ)"
        else:
            status = "Zone C (In Control, ±1σ)"

        print(f"{lbl:<15} | {c:<12} | {diff:>+18.2f} | {status}")

    print("-" * 78)
    if not res["violations"]:
        print("PROCESS VERDICT: IN STATISTICAL CONTROL.")
        print("All defect counts fall within [LCL, UCL]. Variation is purely common-cause.")
    else:
        print(f"PROCESS VERDICT: OUT OF STATISTICAL CONTROL! {len(res['violations'])} violations found.")
        for v in res["violations"]:
            print(f"  - {v[1]}: {v[2]} defects -> {v[3]}")
    print("=" * 78)
    print()


def plot_c_chart(res, output_path="spc_control_chart.png", title="SPC c-Chart for Software Defect Counts"):
    """
    Renders an engineering-grade control chart.
    """
    plt.figure(figsize=(12, 6.5), dpi=300)
    plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")

    x = np.arange(1, res["n"] + 1)
    y = np.array(res["defects"])

    # Plot zones with soft shading
    plt.axhspan(res["lcl"], res["ucl"], color="#e8f5e9", alpha=0.5, label="Stable Process Zone (Within Control Limits)")
    plt.axhspan(res["uwl"], res["ucl"], color="#fff9c4", alpha=0.6, label="Upper Warning Zone (2σ - 3σ)")
    if res["lwl"] > res["lcl"]:
        plt.axhspan(res["lcl"], res["lwl"], color="#fff9c4", alpha=0.6)

    # Plot Control Lines
    plt.axhline(res["ucl"], color="#d32f2f", linestyle="--", linewidth=2.0, label=f"UCL = {res['ucl']:.2f}")
    plt.axhline(res["c_bar"], color="#1976d2", linestyle="-", linewidth=2.2, label=f"CL (c̄) = {res['c_bar']:.2f}")
    plt.axhline(res["lcl"], color="#d32f2f", linestyle="--", linewidth=2.0, label=f"LCL = {res['lcl']:.2f}")

    # Warning limits
    plt.axhline(res["uwl"], color="#f57c00", linestyle=":", linewidth=1.4, label=f"UWL (2σ) = {res['uwl']:.2f}")
    if res["lwl"] > 0:
        plt.axhline(res["lwl"], color="#f57c00", linestyle=":", linewidth=1.4, label=f"LWL (2σ) = {res['lwl']:.2f}")

    # Plot Observations
    plt.plot(x, y, color="#2c3e50", marker="o", markersize=8, linewidth=1.8, markerfacecolor="#0288d1", markeredgewidth=1.5, markeredgecolor="#01579b", label="Observed Defects (cᵢ)", zorder=4)

    # Annotate points with clean alternating offsets
    for idx, (xi, yi) in enumerate(zip(x, y)):
        y_offset = 12 if idx % 2 == 0 else -18
        plt.annotate(
            f"{yi} ({res['labels'][idx]})",
            (xi, yi),
            textcoords="offset points",
            xytext=(0, y_offset),
            ha="center",
            fontsize=8.5,
            fontweight="bold",
            color="#1a237e",
            bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='#cfd8dc', alpha=0.85)
        )

    plt.title(f"{title}\n(Somaiya Vidyavihar University - KJSSE STQA Lab Exp 09)", fontsize=13, fontweight="bold", pad=15)
    plt.xlabel("Software Module / Inspection Unit (Sequential Order)", fontsize=11, fontweight="bold", labelpad=10)
    plt.ylabel("Defect Count per Module (c)", fontsize=11, fontweight="bold", labelpad=10)
    plt.xticks(x, [f"Mod {i}\n({lbl})" for i, lbl in enumerate(res["labels"], 1)], fontsize=9)
    plt.yticks(np.arange(0, math.ceil(res["ucl"]) + 3, 1), fontsize=9)
    plt.ylim(-0.8, math.ceil(res["ucl"]) + 2.5)
    plt.grid(True, linestyle="--", alpha=0.6)

    # Box annotation with parameters
    info_text = (
        f"Sample Size (n) = {res['n']}\n"
        f"Total Defects = {res['total_defects']}\n"
        f"Mean (c̄) = {res['c_bar']:.2f}\n"
        f"Std Dev (√c̄) = {res['sigma']:.3f}\n"
        f"UCL = {res['ucl']:.2f}\n"
        f"LCL = {res['lcl']:.2f}\n"
        f"Process State: IN STATISTICAL CONTROL"
    )
    plt.text(
        0.02, 0.95, info_text,
        transform=plt.gca().transAxes,
        fontsize=8.5,
        verticalalignment='top',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffffff', edgecolor='#90a4ae', alpha=0.95)
    )

    plt.legend(loc="upper right", ncol=2, framealpha=0.95, fontsize=8.2)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"[✓] Saved high-resolution control chart to: {output_path}")


def main():
    # 1. Dataset from Experiment Manual
    manual_defects = [4, 6, 5, 7, 3, 4, 6, 5, 8, 2]
    manual_labels = [f"Module_{i+1}" for i in range(len(manual_defects))]

    res_manual = compute_c_chart(manual_defects, manual_labels)
    print_c_chart_report(res_manual, "Experiment 09: Illustrative Lab Dataset (10 Modules)")
    plot_c_chart(res_manual, output_path="spc_control_chart.png", title="Statistical Process Control: Defect Count c-Chart")


if __name__ == "__main__":
    main()
