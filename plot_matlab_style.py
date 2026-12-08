"""
Redraw Figures 8-12 in a MATLAB-like style (boxed axes, inward ticks,
grid, MATLAB default colors, boxed legend).
Uses the model functions from the milestone scripts so the numbers
match the report exactly. Output: plots/fig8..fig12 *_matlab.png
"""
import os
import matplotlib
import matplotlib.pyplot as plt

import m1_demand as m1
import m2_link_capacity as m2
import m3_backhaul as m3
import m4_location_update as m4
import m5_handoff as m5

# ---- MATLAB look ----
C1, C2, C3, C4 = "#0072BD", "#D95319", "#EDB120", "#7E2F8E"
plt.rcParams.update({
    "font.family": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 11,
    "axes.linewidth": 0.8,
    "axes.edgecolor": "#262626",
    "axes.grid": True,
    "grid.color": "#d9d9d9",
    "grid.linestyle": "-",
    "grid.linewidth": 0.6,
    "axes.axisbelow": True,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
    "xtick.major.size": 4,
    "ytick.major.size": 4,
    "legend.frameon": True,
    "legend.edgecolor": "#262626",
    "legend.fancybox": False,
    "legend.framealpha": 1.0,
    "lines.linewidth": 1.5,
    "lines.markersize": 6,
    "figure.facecolor": "white",
    "savefig.dpi": 300,
})


def new_fig():
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    return fig, ax


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join("plots", name))
    plt.close(fig)
    print("Saved plots/" + name)


def fig8():
    ks = list(range(0, 11))
    d = [m1.uplink_demand_mbps(k) for k in ks]
    fig, ax = new_fig()
    ax.plot(ks, d, "-o", color=C1, markerfacecolor=C1, label="Required uplink throughput")
    ax.plot(m1.K_BASE, m1.uplink_demand_mbps(m1.K_BASE), "s", color=C2, markersize=9,
            markerfacecolor=C2, label=f"Baseline K = {m1.K_BASE} (10.04 Mbps)")
    ax.set_xlabel("Number of simultaneous video streams, K")
    ax.set_ylabel("Required uplink throughput (Mbps)")
    ax.set_title("Figure 8. Uplink demand by number of video streams")
    ax.set_xlim(0, 10); ax.set_ylim(0, 22); ax.set_xticks(ks)
    ax.legend(loc="upper left")
    save(fig, "fig8_m1_demand_vs_video_matlab.png")


def fig9():
    ns = list(range(10, 41))
    rows = [m2.link(n) for n in ns]
    fig, ax = new_fig()
    ax.plot(ns, [r["C_S"] for r in rows], "-", color=C2, label="Shannon capacity")
    ax.plot(ns, [r["C_N"] for r in rows], "-", color=C1, label="Nyquist capacity (QPSK)")
    ax.axhline(m2.REQ_MBPS, color="k", linestyle="--", linewidth=1.2,
               label=f"Requirement {m2.REQ_MBPS} Mbps")
    ax.plot(39, m2.link(39)["C_N"], "o", color=C1, markersize=8, markerfacecolor="white", markeredgewidth=1.8)
    ax.annotate("N = 39: 2.05 Mbps", xy=(39, m2.link(39)["C_N"]), xytext=(30, 4.6),
                arrowprops={"arrowstyle": "->", "color": "k", "lw": 0.8})
    ax.set_xlabel("Number of simultaneous video-rate UEs, N")
    ax.set_ylabel("Per-UE capacity (Mbps)")
    ax.set_title("Figure 9. Per-UE capacity by number of simultaneous users")
    ax.set_xlim(10, 40); ax.set_ylim(0, 22)
    ax.legend(loc="upper right")
    save(fig, "fig9_m2_capacity_vs_users_matlab.png")


def fig10():
    streams = [1, 2, 3, 4, 5]
    loads = [m3.backhaul_load_mbps(s) for s in streams]
    fig, ax = new_fig()
    bars = ax.bar(streams, loads, width=0.6, color=[C2 if l > 10 else C1 for l in loads],
                  edgecolor="#262626", linewidth=0.6)
    for b, l in zip(bars, loads):
        ax.text(b.get_x() + b.get_width() / 2, l + 0.2, f"{l:.2f}", ha="center", va="bottom", fontsize=10)
    ax.axhline(10, color="k", linestyle="--", linewidth=1.2)
    ax.text(0.55, 10.25, "10 Mbps backhaul (Candidate 2)", fontsize=10, va="bottom")
    ax.set_xlabel("Number of active video streams")
    ax.set_ylabel("Offered backhaul load (Mbps)")
    ax.set_title("Figure 10. Backhaul load by number of active video streams")
    ax.set_xlim(0.4, 5.6); ax.set_ylim(0, 14); ax.set_xticks(streams)
    ax.grid(axis="x", visible=False)
    save(fig, "fig10_m3_backhaul_load_matlab.png")


def fig11():
    speeds = [0.5, 1.0, 1.5]
    rates = [m4.update_rate_per_h(v)[1] / 60 for v in speeds]
    periodic = m4.N_UE / m4.PERIODIC_MIN
    fig, ax = new_fig()
    ax.plot(speeds, rates, "-o", color=C1, markerfacecolor=C1, label="Boundary-triggered updates")
    ax.axhline(periodic, color=C2, linestyle="--", linewidth=1.5,
               label=f"Periodic registration (every {m4.PERIODIC_MIN} min)")
    for v, r in zip(speeds, rates):
        ax.text(v, r + 0.35, f"{r:.2f}", ha="center", fontsize=10)
    ax.set_xlabel("Average walking speed (m/s)")
    ax.set_ylabel("Location updates per minute (50 UEs)")
    ax.set_title("Figure 11. Location-update rate by walking speed")
    ax.set_xlim(0.4, 1.6); ax.set_ylim(0, 14); ax.set_xticks(speeds)
    ax.legend(loc="upper left")
    save(fig, "fig11_m4_update_rate_vs_speed_matlab.png")


def fig12():
    hs = list(range(0, 7))
    xs = [m5.handoff_position(h) for h in hs]
    ps = [m5.p_serving(x) for x in xs]
    xc = m5.handoff_position(0)
    fig, ax = new_fig()
    l1, = ax.plot(hs, xs, "-o", color=C1, markerfacecolor=C1, label="Handoff position")
    ax.axhline(xc, color="k", linestyle="--", linewidth=1.2, label=f"RSS crossover ({xc:.1f} m)")
    ax.plot(m5.H_SELECTED, m5.handoff_position(m5.H_SELECTED), "s", color=C1, markersize=9,
            markerfacecolor="white", markeredgewidth=1.8, label="Selected H = 3 dB (136.4 m)")
    ax.set_xlabel("Handoff margin H (dB)")
    ax.set_ylabel(r"Handoff position $x_{\mathrm{HO}}$ (m)")
    ax.set_xlim(0, 6); ax.set_ylim(115, 165); ax.set_xticks(hs)
    ax2 = ax.twinx()
    ax2.plot(hs, ps, "-^", color=C2, markerfacecolor=C2, label="Serving RSS at handoff")
    ax2.set_ylabel("Serving RSS at handoff (dBm)", color=C2)
    ax2.tick_params(axis="y", colors=C2, direction="in")
    ax2.set_ylim(-84, -77); ax2.grid(False)
    ax.tick_params(axis="y", right=False)
    ax.set_title("Figure 12. Handoff position and serving RSS by handoff margin")
    h1, lab1 = ax.get_legend_handles_labels()
    h2, lab2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, lab1 + lab2, loc="upper center", ncol=2, fontsize=8.5)
    save(fig, "fig12_m5_handoff_margin_matlab.png")


if __name__ == "__main__":
    os.makedirs("plots", exist_ok=True)
    fig8(); fig9(); fig10(); fig11(); fig12()
