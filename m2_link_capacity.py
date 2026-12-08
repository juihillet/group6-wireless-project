"""
Milestone 2 - Wireless-link capability and feasibility
Team 6: Responder Tracking and Alert Network for Emergency Sites

Link budget (free-space path loss), SNR, Shannon and Nyquist capacity
for one cell-edge video UE, and the Task C sweep over the number of
simultaneously allocated video-rate UEs N (Figure 9).
"""
import math
import os
import matplotlib.pyplot as plt

# ---- Parameters (Table 3 of the report) ----
FC_HZ = 3.5e9          # carrier frequency
B_TOTAL_HZ = 20e6      # total uplink bandwidth
PT_DBM = 23.0          # UE transmit power
D_M = 400.0            # BS-UE distance (cell edge)
NF_DB = 7.0            # BS noise figure
N0_DBM_HZ = -174.0     # thermal noise density
M = 4                  # QPSK
N_BASE = 20            # base (stress) allocation
REQ_MBPS = 2.0008      # per video-UE requirement from M1


def fspl_db(d_m=D_M, fc_hz=FC_HZ):
    """Free-space path loss [dB]."""
    c = 3e8
    return 20 * math.log10(4 * math.pi * d_m * fc_hz / c)


def link(n_ue):
    """Return per-UE bandwidth, noise, SNR, Shannon and Nyquist for n_ue UEs."""
    b = B_TOTAL_HZ / n_ue
    pr = PT_DBM - fspl_db()
    noise = N0_DBM_HZ + 10 * math.log10(b) + NF_DB
    snr_db = pr - noise
    snr_lin = 10 ** (snr_db / 10)
    c_shannon = b * math.log2(1 + snr_lin) / 1e6
    c_nyquist = 2 * b * math.log2(M) / 1e6
    return {
        "B_MHz": b / 1e6, "Pr_dBm": pr, "noise_dBm": noise, "SNR_dB": snr_db,
        "C_S": c_shannon, "C_N": c_nyquist, "C_max": min(c_shannon, c_nyquist),
    }


def main():
    print("=== M2: Link budget at the base point ===")
    print(f"Free-space path loss : {fspl_db():.2f} dB")
    r = link(N_BASE)
    print(f"N = {N_BASE}: B/UE = {r['B_MHz']:.3f} MHz, Pr = {r['Pr_dBm']:.2f} dBm, "
          f"noise = {r['noise_dBm']:.1f} dBm, SNR = {r['SNR_dB']:.2f} dB")
    print(f"Shannon C_S = {r['C_S']:.2f} Mbps, Nyquist C_N = {r['C_N']:.2f} Mbps, "
          f"C_max = {r['C_max']:.2f} Mbps")
    print(f"Margin over {REQ_MBPS} Mbps requirement: {r['C_max'] / REQ_MBPS:.2f}x")
    print(f"Cell-level Nyquist limit: {2 * B_TOTAL_HZ * math.log2(M) / 1e6:.0f} Mbps "
          f"vs 10.04 Mbps baseline")

    # Largest N that still meets the requirement
    n_max = max(n for n in range(1, 200) if link(n)["C_max"] >= REQ_MBPS)
    print(f"Largest N meeting the requirement: {n_max} "
          f"(C_max = {link(n_max)['C_max']:.3f} Mbps)")

    print("\nTask C sweep: N -> SNR [dB], C_S, C_N, C_max [Mbps]")
    ns = [10, 15, 20, 25, 30, 35, 39, 40]
    rows = [link(n) for n in ns]
    for n, row in zip(ns, rows):
        ok = "Yes" if row["C_max"] >= REQ_MBPS else "No"
        print(f"  N = {n:2d}: SNR {row['SNR_dB']:5.2f}, C_S {row['C_S']:6.2f}, "
              f"C_N {row['C_N']:5.3f}, C_max {row['C_max']:5.3f}  meets? {ok}")

    # ---- Figure 9 ----
    os.makedirs("plots", exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(ns, [r["C_S"] for r in rows], "o-", color="gray", label="Shannon capacity C_S")
    ax.plot(ns, [r["C_N"] for r in rows], "o-", color="tab:blue",
            label="Nyquist capacity C_N = C_max (QPSK)")
    ax.axhline(REQ_MBPS, linestyle="--", color="black", linewidth=1,
               label=f"Required {REQ_MBPS} Mbps")
    ax.plot(n_max, link(n_max)["C_N"], "o", color="tab:blue", markersize=10)
    ax.annotate(f"Limit N = {n_max}", (n_max, link(n_max)["C_N"]),
                xytext=(n_max - 8, 5), arrowprops={"arrowstyle": "-"})
    ax.set_xlabel("Simultaneously allocated video-rate UEs, N")
    ax.set_ylabel("Per-UE capacity [Mbps]")
    ax.set_title("Fig. 9 (M2): QPSK supports up to 39 simultaneous video UEs")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("plots/fig9_m2_capacity_vs_users.png", dpi=200)
    print("\nSaved plots/fig9_m2_capacity_vs_users.png")


if __name__ == "__main__":
    main()
