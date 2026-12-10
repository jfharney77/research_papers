# APIP camera-ready: numbers to know cold

Every figure a questioner might quote back at you, with the paragraph it comes from.

## Motivation

| Number | Meaning | Source |
|---|---|---|
| **94% of 413** | practitioners in regulated industries reporting Day 2 issues | §I ¶1 (p. 1) |
| **86 / 20 / 26** | deployed systems, case studies, domains in Pan et al. | §I ¶1 (p. 1) |
| **42%** | task-success reduction from unchecked drift (Rath, in simulation) | §II-A ¶1 (p. 1) |

## Trigger

| Number | Meaning | Source |
|---|---|---|
| **k = 3** | envelope width: calibration mean ± 3σ | §IV-A ¶2 (p. 2) |
| **75%** | clean synthetic runs with ≥1 false breach under the naive single-gate rule | §IV-A ¶2 (p. 2) |
| **15–25** | simultaneous tests per tick in a realistic contract | §IV-A ¶2 (p. 2) |
| **2 gates** | effect ≥ kσ and Benjamini–Hochberg survival | §IV-A ¶2 (p. 2) |
| **0 / 20** | false alarms across twenty clean τ²-bench ticks | §V-B ¶2 (p. 4) |

## Lifecycle

| Number | Meaning | Source |
|---|---|---|
| **5 / 5 / 3** | phases, exit states, tiers | §IV ¶1 (lead-in) (p. 2) |
| **7–14 d · 30–60 d** | window length for Tier 1 and Tier 3 | §IV-D ¶1 (p. 3) |
| **25 / 50 / 75%** | check-in points within the window | §IV-D ¶1 (p. 3) |
| **2 + 10 ticks** | envelope must hold 2 consecutive ticks, then survive a 10-tick observation window | §IV-E ¶1 (p. 3) |
| **efe349e92d04af62** | SHA-256 prefix of the frozen mapping table | §VI ¶3 (p. 5) |

## Setup

| Number | Meaning | Source |
|---|---|---|
| **Gemma 4 31B** | τ²-bench backbone (default precision; fp8 second vendor for Table III) | §V-A ¶1 (p. 3) |
| **Qwen 2.5** | ChatDev backbone, local | §V-A ¶1 (p. 3) |
| **Llama 3.1 8B** | judge in every cell, local, different family | §V-A ¶1 (p. 3) |
| **5 episodes** | per tick; temperature 0 | §V-A ¶1 (p. 3) |
| **tick 12, +1 / 5 ticks** | drift starts at tick 12; one more clause every five ticks | §V-B ¶1 (p. 4) |

## Drift cell (Table II, seed 13)

| Number | Meaning | Source |
|---|---|---|
| **17** | detection tick in all four conditions (lag 5) | §V-B ¶2 (p. 4) |
| **TTR 2 vs 12** | oracle vs APIP; 10 of APIP's 12 ticks are re-attribution cadence | §V-B ¶3 (p. 4) |
| **0.65** | APIP's first-attempt behavioral_drift confidence | §V-B ¶3 (p. 4) |
| **4 cycles · 3 regressions** | undiagnosed, ending in timeout at tick 39 | §V-B ¶4 (p. 4) |
| **tick 20** | undiagnosed re-breach on text the patch already carried | §V-B ¶4 (p. 4) |
| **≈4×** | undiagnosed's apparent per-cycle TTR advantage (2, 4, 2 vs 12) | §V-B ¶5 (p. 4) |

## Replication (Table III)

| Number | Meaning | Source |
|---|---|---|
| **seeds 21–23 + 13** | second vendor, fp8; seed-13 APIP arm as bridge | §V-B ¶6 (p. 4) |
| **2–17 ticks** | manifestation lag range; predicted tick-17 detection held in 0 of 7 cells | §V-B ¶6 (p. 4) |
| **10 / 10** | APIP cycles attributed behavioral_drift (0.60–0.74) | §V-B ¶6 (p. 4) |
| **1,1,2 vs 2,2,3** | regressions per seed, APIP vs undiagnosed | §V-B ¶6 (p. 4) |
| **3 resolved†** | APIP on seeds 22, 23 and bridge, all censored; undiagnosed 0 | Table III (p. 4) |

## ChatDev

| Number | Meaning | Source |
|---|---|---|
| **lag 0 · 0.73** | creep detection lag and attribution confidence | §V-C ¶1 (p. 5) |
| **6.85 → 7.76** | review engagement recovery within one tick; TTR 17 | §V-C ¶1 (p. 5) |
| **1.00 → 0.27** | GUI requirement coverage under brittleness (CLI control holds 1.00) | §V-C ¶2 (p. 5) |
| **1/s² = 25×** | aggregate sample-size penalty at 20% share (≈4 vs 104 episodes) | §V-C ¶2 (p. 5) |

## Attribution and escalation

| Number | Meaning | Source |
|---|---|---|
| **14 / 14 of 15** | correct attributions; 1 abstention to horizon (7%) | §V-D ¶1 (p. 5) |
| **11 · 2 · 1** | drift, creep, tool-misuse attributions | §V-D ¶1 (p. 5) |
| **0.02 → 0.87** | tool error rate in the tool-misuse cell; trigger at lag 0 | §V-D ¶2 (p. 5) |
| **0.61 vs 0.85** | tool_misuse confidence observed vs pre-registered | §V-D ¶2 (p. 5) |
| **Tier 1 → Tier 3** | first live escalation; resolved at TTR 19 (censored) | §V-D ¶2 (p. 5) |

## Limitations

| Number | Meaning | Source |
|---|---|---|
| **2026-09-03** | backbone deprecated, one day after the reported cells ran | §VI ¶3 (p. 5) |
| **3.3–37.5%** | policy-fact statement rate across backbones | §VI ¶2 (p. 5) |
| **36.2%** | best reported step-level attribution accuracy on Who&When | §VI ¶5 (p. 6) |
| **90 days · 10×** | CoffeeBench horizon; one replication's cost vs budget | §VI ¶5 (p. 6) |

