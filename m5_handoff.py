"""
Milestone 5 - Mobility capacity and handoff
Team 6: Responder Tracking and Alert Network for Emergency Sites

Part 1: location-update workload, controller utilization and headroom.
Part 2: RSS crossover and handoff position for a margin H.
Task C: sweep over the handoff margin H = 0..6 dB (Figure 12).
"""
import os
import matplotlib.pyplot as plt

# ---- Parameters (Table 3 of the report) ----
LU_PER_MIN = 3.04       # from m4_location_update.py at 1 m/s
T_LU_S = 0.6            # signaling-resource holding time per update
TX_PER_LU = 2           # processing transactions per update
C_PROC_PER_H = 3600     # controller budget (1 transaction/s)

# RSS model over the overlap region, x in metres
PS0, PS_SLOPE = -65.0, 0.12     # serving:  P_S(x) = -65 - 0.12 x  [dBm]
PT0, PT_SLOPE = -92.0, 0.10     # target:   P_T(x) = -92 + 0.10 x  [dBm]
H_SELECTED = 3.0


def p_serving(x):
    return PS0 - PS_SLOPE * x


def p_target(x):
    return PT0 + PT_SLOPE * x


def handoff_position(h_db):
    """x where P_T - P_S = H."""
    return (PS0 - PT0 + h_db) / (PS_SLOPE + PT_SLOPE)


def main():
    n_lu = LU_PER_MIN * 60
    a_lu = n_lu * T_LU_S / 3600
    n_tx = n_lu * TX_PER_LU
    util = n_tx / C_PROC_PER_H * 100
    print("=== M5 Part 1: Mobility capacity ===")
    print(f"Location updates : {n_lu:.1f} per hour")
    print(f"Signaling load   : A_LU = {a_lu:.4f} Erlang")
    print(f"Transactions     : {n_tx:.1f} per hour")
    print(f"Utilization      : {util:.1f} %  (headroom {100 - util:.1f} %)")

    xc = handoff_position(0)
    x_sel = handoff_position(H_SELECTED)
    print("\n=== M5 Part 2: Handoff ===")
    print(f"Crossover x_c = {xc:.1f} m, P_S = {p_serving(xc):.2f} dBm")
    print(f"H = {H_SELECTED:.0f} dB: handoff at {x_sel:.1f} m "
          f"({x_sel - xc:.1f} m after crossover), P_S = {p_serving(x_sel):.2f} dBm")
    print(f"Example x = 130 m: P_S = {p_serving(130):.1f} dBm, P_T = {p_target(130):.1f} dBm")

    print("\nTask C sweep: H [dB] -> x_HO [m], distance after crossover [m], P_S [dBm]")
    hs = list(range(0, 7))
    xs = [handoff_position(h) for h in hs]
    for h, x in zip(hs, xs):
        print(f"  H = {h}: {x:6.1f} m, {x - xc:5.1f} m ({x - xc:4.1f} s at 1 m/s), "
              f"{p_serving(x):7.2f} dBm")

    # ---- Figure 12 ----
    os.makedirs("plots", exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(hs, xs, "o-", color="gray")
    ax.plot(H_SELECTED, x_sel, "o", color="tab:blue", markersize=10,
            label=f"Selected {H_SELECTED:.0f} dB: {x_sel:.1f} m, {p_serving(x_sel):.2f} dBm")
    ax.axhline(xc, linestyle="--", color="black", linewidth=1,
               label=f"Crossover P_S = P_T at {xc:.1f} m")
    ax.set_xlabel("Handoff margin H [dB]")
    ax.set_ylabel("Handoff position x_HO [m]")
    ax.set_title("Fig. 12 (M5): A 3 dB margin hands off 13.6 m after the crossover")
    ax.set_xticks(hs)
    ax.grid(alpha=0.3)
    ax.legend(loc="upper left")
    fig.tight_layout()
    fig.savefig("plots/fig12_m5_handoff_margin.png", dpi=200)
    print("\nSaved plots/fig12_m5_handoff_margin.png")


if __name__ == "__main__":
    main()
