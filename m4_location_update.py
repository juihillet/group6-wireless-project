"""
Milestone 4 - Mobility and location management
Team 6: Responder Tracking and Alert Network for Emergency Sites

Fluid mobility model: one-way crossing rate = v * rho * L / pi.
Responders on both sides of the location-area boundary can cross it,
and every crossing in either direction triggers one update, so the
total update rate is 2 * v * rho * L / pi.
Task C: sweep over walking speed (Figure 11).
"""
import math
import os
import matplotlib.pyplot as plt

# ---- Parameters (Table 3 of the report) ----
N_UE = 50
R_KM = 0.4                  # site radius
L_KM = 0.8                  # boundary length (one diameter)
V_BASE_MS = 1.0             # walking speed [m/s]
PERIODIC_MIN = 5            # periodic registration interval [min]


def density_per_km2():
    return N_UE / (math.pi * R_KM ** 2)


def update_rate_per_h(v_ms):
    v_kmh = v_ms * 3.6
    one_way = v_kmh * density_per_km2() * L_KM / math.pi
    return one_way, 2 * one_way


def main():
    rho = density_per_km2()
    one_way, total = update_rate_per_h(V_BASE_MS)
    periodic = N_UE / PERIODIC_MIN
    print("=== M4: Boundary-crossing rate ===")
    print(f"Density rho          : {rho:.2f} UEs/km^2")
    print(f"One-way crossings    : {one_way:.1f} per hour")
    print(f"Both directions      : {total:.1f} per hour = {total / 60:.2f} per minute")
    print(f"Periodic (every {PERIODIC_MIN} min): {periodic:.0f} updates per minute")
    print(f"Reduction vs periodic: {(1 - total / 60 / periodic) * 100:.0f} %")
    v_even = periodic / (total / 60) * V_BASE_MS
    print(f"Break-even speed     : {v_even:.2f} m/s")

    print("\nTask C sweep: speed -> updates per minute")
    speeds = [0.5, 1.0, 1.5]
    rates = [update_rate_per_h(v)[1] / 60 for v in speeds]
    for v, r in zip(speeds, rates):
        print(f"  {v:.1f} m/s: {r:.2f} updates/min")

    # ---- Figure 11 ----
    os.makedirs("plots", exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    labels = ["0.5 m/s\nslow", "1.0 m/s\nnormal (baseline)", "1.5 m/s\nbrisk"]
    colors = ["tab:blue" if v == V_BASE_MS else "gray" for v in speeds]
    bars = ax.bar(labels, rates, color=colors, width=0.45)
    ax.bar_label(bars, fmt="%.2f")
    ax.axhline(periodic, linestyle="--", color="black", linewidth=1,
               label=f"Periodic registration every {PERIODIC_MIN} min: {periodic:.0f} updates/min")
    ax.set_ylabel("Location updates per minute (50 UEs)")
    ax.set_title("Fig. 11 (M4): Boundary updates stay below periodic registration")
    ax.set_ylim(0, 12)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig("plots/fig11_m4_update_rate_vs_speed.png", dpi=200)
    print("\nSaved plots/fig11_m4_update_rate_vs_speed.png")


if __name__ == "__main__":
    main()
