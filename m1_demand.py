"""
Milestone 1 - Application demand and governing requirement
Team 6: Responder Tracking and Alert Network for Emergency Sites

Computes the baseline uplink application demand and the Task C sweep
over the number of simultaneous video streams K (Figure 8).
Application payload only; protocol overhead is handled in m3_backhaul.py.
"""
import os
import matplotlib.pyplot as plt

# ---- Parameters (Table 3 of the report) ----
N_UE = 50            # responder UEs
LOC_BYTES = 50       # location update payload [B]
LOC_RATE = 2         # location updates per second per UE
VIDEO_MBPS = 2.0     # video bitrate per stream [Mbps]
K_BASE = 5           # baseline number of video streams


def location_traffic_mbps(n_ue=N_UE):
    """Aggregate location-update traffic [Mbps]."""
    return n_ue * LOC_RATE * LOC_BYTES * 8 / 1e6


def uplink_demand_mbps(k):
    """Required uplink application throughput for k video streams [Mbps]."""
    return location_traffic_mbps() + k * VIDEO_MBPS


def main():
    r_loc = location_traffic_mbps()
    r_base = uplink_demand_mbps(K_BASE)
    per_ue_video = VIDEO_MBPS + LOC_RATE * LOC_BYTES * 8 / 1e6

    print("=== M1: Application demand ===")
    print(f"Location traffic (50 UEs)        : {r_loc:.2f} Mbps")
    print(f"Video traffic (K = {K_BASE})            : {K_BASE * VIDEO_MBPS:.2f} Mbps")
    print(f"Baseline uplink demand           : {r_base:.2f} Mbps")
    print(f"Video share of baseline          : {K_BASE * VIDEO_MBPS / r_base * 100:.1f} %")
    print(f"Per video-enabled UE requirement : {per_ue_video:.4f} Mbps")

    print("\nTask C sweep: K -> required uplink [Mbps]")
    ks = list(range(0, 11))
    demand = [uplink_demand_mbps(k) for k in ks]
    for k, d in zip(ks, demand):
        print(f"  K = {k:2d}: {d:6.2f}")

    # ---- Figure 8 ----
    os.makedirs("plots", exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(ks, demand, "o-", color="gray")
    ax.plot(K_BASE, r_base, "o", color="tab:blue", markersize=10,
            label=f"Baseline K = {K_BASE}: {r_base:.2f} Mbps")
    ax.set_xlabel("Simultaneous video streams, K")
    ax.set_ylabel("Required uplink throughput [Mbps]")
    ax.set_title("Fig. 8 (M1): Each video stream adds 2 Mbps of uplink demand")
    ax.set_xticks(ks)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("plots/fig8_m1_demand_vs_video.png", dpi=200)
    print("\nSaved plots/fig8_m1_demand_vs_video.png")


if __name__ == "__main__":
    main()
