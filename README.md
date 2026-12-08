# Responder Tracking and Alert Network for Emergency Sites

Wireless Networks — Integrated Team Project, Fall 2026
College of Engineering, Hanyang University
**Team 6:** Woongbin Doh, Yunha Choi, Jieun Choi

This repository contains the calculation scripts and analysis plots used in the
final project report (Milestone 6). Each script reproduces one milestone's base
calculation and its Task C parameter sweep, prints the numbers used in the
report, and saves the corresponding figure to `plots/`.

## Files

| File | Milestone | What it computes | Report figure |
| --- | --- | --- | --- |
| `m1_demand.py` | M1 | Uplink application demand; sweep over video streams K = 0–10 | Fig. 8 |
| `m2_link_capacity.py` | M2 | Path loss, SNR, Shannon and Nyquist capacity; sweep over simultaneous UEs N = 10–40 | Fig. 9 |
| `m3_backhaul.py` | M3 | UDP/IPv4/Ethernet packet formation, backhaul load, alert delay, 10 vs 100 Mbps backhaul; sweep over active streams 1–5 | Fig. 10 |
| `m4_location_update.py` | M4 | Fluid-model boundary-crossing rate, boundary vs periodic updating; sweep over walking speed 0.5–1.5 m/s | Fig. 11 |
| `m5_handoff.py` | M5 | Controller utilization and headroom; RSS crossover and handoff position; sweep over handoff margin H = 0–6 dB | Fig. 12 |
| `plot_matlab_style.py` | M1–M5 | Redraws Figs. 8–12 in MATLAB style for the final report (uses the five scripts above) | Figs. 8–12 |
| `plots/` | — | PNG output; files ending in `_matlab.png` are the figures used in the report | Figs. 8–12 |

## Key assumptions

- 50 responder UEs, 5 of them streaming video at **2 Mbps** each (consistent across all milestones).
- 20 MHz uplink at 3.5 GHz, QPSK, 23 dBm UE power, 400 m cell edge, free-space path loss, 7 dB noise figure.
- Header sizes: UDP 8 B (RFC 768), IPv4 20 B (RFC 791), Ethernet 18 B and MTU 1500 B (IEEE 802.3).
- Fluid mobility model `v·ρ·L/π` per direction; updates are counted for crossings in both directions.
- Controller budget 3,600 transactions/h; 2 transactions and 0.6 s per location update.
- Linear RSS model: `P_S(x) = −65 − 0.12x dBm`, `P_T(x) = −92 + 0.10x dBm`.

## How to run

Requires Python 3.8+ and matplotlib.

```bash
pip install matplotlib
python m1_demand.py
python m2_link_capacity.py
python m3_backhaul.py
python m4_location_update.py
python m5_handoff.py
python plot_matlab_style.py   # report figures (Figs. 8–12)
```

Each script prints its results to the terminal and writes its figure to `plots/`.

## Main results

| Metric | Result |
| --- | --- |
| Baseline uplink demand | 10.04 Mbps |
| Per-UE link ceiling (N = 20) | 4 Mbps vs 2.0008 Mbps required (2× margin) |
| Max simultaneous video UEs | 39 |
| Backhaul load after encapsulation | 10.44 Mbps → 100 Mbps backhaul selected |
| Nominal alert delay | ≈ 5.3 ms (target ≤ 100 ms) |
| Location updates (1 m/s) | 3.04 per min vs 10 per min periodic |
| Controller utilization | 10.1 % (89.9 % headroom) |
| Handoff (3 dB margin) | 136.4 m, 13.6 m after crossover |
