"""
Milestone 3 - Packet formation, routing and QoS
Team 6: Responder Tracking and Alert Network for Emergency Sites

Packet encapsulation (UDP/IPv4/Ethernet), total transmitted bytes,
backhaul load, end-to-end alert delay, candidate backhaul comparison,
and the Task C sweep over active video streams (Figure 10).
Video bitrate is 2 Mbps, consistent with M1 and M2.
"""
import math
import os
import matplotlib.pyplot as plt

# ---- Parameters (Table 3 of the report) ----
UDP_B, IP_B, ETH_B, MTU_B = 8, 20, 18, 1500   # RFC 768, RFC 791, IEEE 802.3
ALERT_PAYLOAD_B = 100
VIDEO_PAYLOAD_MAX_B = 1200
VIDEO_MBPS = 2.0
N_VIDEO = 5
N_UE = 50
ALERTS_PER_UE_PER_S = 1        # aggregate-load example
WIRELESS_PER_UE_MBPS = 4.0     # from M2
OTHER_DELAY_MS = 5.0           # scheduling, processing, propagation
CANDIDATES_MBPS = {"Candidate 1": 100.0, "Candidate 2": 10.0}


def ip_size(payload):
    return payload + UDP_B + IP_B


def frame_size(payload):
    return ip_size(payload) + ETH_B


def video_bytes_per_s(mbps=VIDEO_MBPS):
    """Ethernet bytes per second for one video stream."""
    app_bytes = mbps * 1e6 / 8
    full = math.floor(app_bytes / VIDEO_PAYLOAD_MAX_B)
    rest = app_bytes - full * VIDEO_PAYLOAD_MAX_B
    total = full * frame_size(VIDEO_PAYLOAD_MAX_B)
    if rest > 0:
        total += frame_size(rest)
    return total, full, rest


def alert_load_mbps():
    return N_UE * ALERTS_PER_UE_PER_S * frame_size(ALERT_PAYLOAD_B) * 8 / 1e6


def backhaul_load_mbps(n_video):
    per_stream = video_bytes_per_s()[0] * 8 / 1e6
    return n_video * per_stream + alert_load_mbps()


def alert_delay_ms(backhaul_mbps):
    wireless = ip_size(ALERT_PAYLOAD_B) * 8 / (WIRELESS_PER_UE_MBPS * 1e6) * 1e3
    backhaul = frame_size(ALERT_PAYLOAD_B) * 8 / (backhaul_mbps * 1e6) * 1e3
    return wireless, backhaul, wireless + backhaul + OTHER_DELAY_MS


def main():
    print("=== M3: Packet formation ===")
    for name, p in [("Alert", ALERT_PAYLOAD_B), ("Video", VIDEO_PAYLOAD_MAX_B)]:
        print(f"{name}: payload {p} B, IP packet {ip_size(p)} B, frame {frame_size(p)} B, "
              f"efficiency {p / frame_size(p) * 100:.2f} %, "
              f"fragmentation needed? {'Yes' if ip_size(p) > MTU_B else 'No'}")

    total, full, rest = video_bytes_per_s()
    per_stream = total * 8 / 1e6
    print(f"\nOne {VIDEO_MBPS} Mbps stream: {full} full packets + one {rest:.0f} B packet "
          f"= {total:,.0f} B/s = {per_stream:.4f} Mbps on the backhaul")
    load = backhaul_load_mbps(N_VIDEO)
    print(f"Alert load: {alert_load_mbps():.4f} Mbps")
    print(f"Total backhaul load ({N_VIDEO} streams + alerts): {load:.3f} Mbps")
    ip_rate = VIDEO_MBPS * ip_size(VIDEO_PAYLOAD_MAX_B) / VIDEO_PAYLOAD_MAX_B
    print(f"Per-UE IP-layer video rate: {ip_rate:.3f} Mbps vs {WIRELESS_PER_UE_MBPS} Mbps "
          f"wireless ({ip_rate / WIRELESS_PER_UE_MBPS * 100:.0f} %)")

    print("\n=== Candidate backhaul comparison ===")
    for name, cap in CANDIDATES_MBPS.items():
        w, b, d = alert_delay_ms(cap)
        spare = cap - load
        print(f"{name} ({cap:.0f} Mbps): spare {spare:+.2f} Mbps, "
              f"wireless {w:.3f} ms + backhaul {b:.4f} ms + {OTHER_DELAY_MS} ms = {d:.2f} ms")
        if spare < 0:
            growth_ms = -spare / cap * 1e3
            t_fail = (100 - d) / growth_ms
            print(f"   overloaded: queueing delay grows {growth_ms:.1f} ms per second; "
                  f"alert exceeds 100 ms after ~{t_fail:.1f} s")

    print("\nTask C sweep: active streams -> backhaul load [Mbps]")
    streams = [1, 2, 3, 4, 5]
    loads = [backhaul_load_mbps(s) for s in streams]
    for s, l in zip(streams, loads):
        status = "Supported" if l <= 10 else "Overloaded"
        print(f"  {s}: {l:6.3f} Mbps, 10 Mbps backhaul {l / 10 * 100:5.1f} % -> {status}; "
              f"100 Mbps backhaul {l:5.1f} %")

    # ---- Figure 10 ----
    os.makedirs("plots", exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    colors = ["tab:red" if l > 10 else "gray" for l in loads]
    bars = ax.bar(streams, loads, color=colors, width=0.5)
    ax.bar_label(bars, fmt="%.2f")
    ax.axhline(10, linestyle="--", color="black", linewidth=1,
               label="Candidate 2 backhaul: 10 Mbps")
    ax.set_xlabel("Active video streams")
    ax.set_ylabel("Offered backhaul load [Mbps]")
    ax.set_title("Fig. 10 (M3): A 10 Mbps backhaul overloads at five streams")
    ax.set_ylim(0, 12)
    ax.text(0.6, 11.4, f"Candidate 1 (100 Mbps): {loads[-1]:.1f} % used at 5 streams",
            fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(loc="upper left", bbox_to_anchor=(0, 0.93))
    fig.tight_layout()
    fig.savefig("plots/fig10_m3_backhaul_load.png", dpi=200)
    print("\nSaved plots/fig10_m3_backhaul_load.png")


if __name__ == "__main__":
    main()
