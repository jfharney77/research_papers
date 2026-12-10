# APIP camera-ready: paragraph digest

Every paragraph of the camera-ready paper, in reading order, with a two-sentence summary.
**ID** is the reference used everywhere in this folder (§section ¶paragraph-within-subsection).
**Opens with** is the paragraph's first words, so you can find it in the PDF.
Tables and the figure appear where they are discussed.

## Abstract

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **Abstract** | 1 | _AI agents degrade after deployment, yet…_ | Agents degrade after deployment and nobody has a standard way to respond, so the paper proposes APIP, a five-phase remediation lifecycle borrowed from the structure of the HR performance improvement plan and tested in τ²-bench and ChatDev with injected failures. In the primary drift cell only APIP and the oracle exited durably, a pre-registered replication on three more seeds and a second vendor reproduced the pattern, and all 14 attributions out of 15 cycles were correct, which argues for scoring remediation by durable return to contract rather than by speed. |

## §I. Introduction

Pages 1.

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§I ¶1** | 1 | _Organizations increasingly deploy AI agents in production…_ | Pre-deployment evaluation is well served by benchmarks, red-teaming and RLHF, but the response to post-deployment degradation is not. Surveys back this up: 94% of 413 regulated-industry practitioners report Day 2 problems, and Pan et al. find reliability is the top challenge across 86 deployed systems, handled by system design rather than any remediation lifecycle. |
| **§I ¶2** | 1 | _Organizations respond ad hoc: engineers “fix” individual prompts…_ | Today teams patch prompts, file tickets, roll back or quietly remove agents, and nothing records what was tried or tests whether it worked. That is also a governance gap, since the EU AI Act requires documentation and human oversight and Chan et al. tie agent accountability to traceable operational history. |
| **§I ¶3** | 1 | _We adapt the structure of the HR performance improvement plan (PIP)…_ | The paper borrows the PIP's structure (defined goals, measured checkpoints, a bounded window, explicit outcomes) as a template for remediation, and uses Kirkpatrick's four levels to ask whether a fix produced lasting change. It then announces four contributions. |
| **§I ¶4 — Contribution (1)** | 1 | _(1) Remediation lifecycle._ | The first contribution is APIP itself, a five-phase protocol. Its triggers are statistically disciplined and every cycle ends in one of five formal exit states. |
| **§I ¶5 — Contribution (2)** | 1 | _(2) Remediation-oriented attribution._ | The second contribution is a five-category failure taxonomy built for choosing a fix. A frozen, deterministic mapping turns MAST trace labels plus disaggregation signatures into a category and an intervention tier. |
| **§I ¶6 — Contribution (3)** | 1 | _(3) Intervention and evaluation._ | The third contribution is a three-tier intervention hierarchy with escalation rules, judged through Kirkpatrick's framework. It comes with a declarative record schema for tooling and audit. |
| **§I ¶7 — Contribution (4)** | 1 | _(4) End-to-end evaluation._ | The fourth contribution runs the whole protocol in two live multi-agent environments. It compares APIP against no-action, undiagnosed and oracle baselines, and scores attribution against injected ground truth. |

## §II. Background and Related Work

Pages 1–2.

### §II-A. Agent Evaluation and the Deployment Gap

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§II-A ¶1** | 1 | _Post-deployment monitoring has received far less attention…_ | Post-deployment monitoring is under-studied compared with pre-release evaluation, and the production survey says little about how teams manage agents after release. AgentCompass detects degradation without prescribing a fix, and Rath's simulation shows a 42% task-success loss when drift goes unchecked. |
| **§II-A ¶2** | 1 | _On the diagnosis side, MAST supplies an empirically derived failure taxonomy…_ | MAST labels what went wrong in a trace but does not pick a remedy, so APIP uses it only as the trace-labeling stage of attribution; AgentDebugX and RAIL Guard repair single executions or outputs. A successful rerun is Level 1/2 evidence, not durable recovery, so APIP works one level up, deciding whether an aggregate degradation needs intervention, at what tier, and for how long. |

### §II-B. The PIP and Kirkpatrick's Four-Level Model

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§II-B ¶1** | 2 | _The PIP is a standard HR instrument for managing underperformance…_ | APIP takes only the PIP's structure (deficiencies, root causes, corrective actions, window, check-ins, success criteria), not its punitive tone, and operators impose it because an agent cannot improve itself. Kirkpatrick's four levels separate a change in immediate output (Level 1/2) from durable change on the failure class (Level 3) and business results (Level 4); a Level 1/2 gain alone only suppresses a symptom. |

### §II-C. AI Governance and Documentation Requirements

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§II-C ¶1** | 2 | _The EU AI Act mandates post-market monitoring and record-keeping…_ | The EU AI Act requires post-market monitoring and record-keeping, and Chan et al. argue that accountability needs identifiers and logs linking actions to agents and responsible people. The APIP record's record_id, agent_id, contract_id and exit_outcome fields put that linkage into practice. |

## §III. A Taxonomy of Agent Failure Modes

Pages 2.

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§III ¶1** | 2 | _Table I lists five remediation-oriented categories…_ | The five categories name actionable causes, and classification follows where the fix must land rather than the surface symptom: a stale tool schema called wrongly counts as drift, not tool misuse. Aggregate metrics hide input brittleness (85% overall can hide a collapse on an 8% segment), and exogenous disruption is attributed only when no intrinsic mode explains a degradation that starts at a mesh change; its fix is left to future work. |
| **Table I — Remediation taxonomy** | 2 | _TABLE I: Remediation taxonomy with Kirkpatrick level and remediation tier._ | The table maps the five failure modes to their signals, Kirkpatrick level, and starting tier: drift→Tier 2 retrieval, brittleness→Tier 1 or 3, creep→Tier 1, tool misuse→Tier 1 or 3, exogenous disruption→mesh-level protocol (future work). Tiers name the intervention locus: prompt (1), context/tool (2), model (3). |

## §IV. The APIP Framework

Pages 2–3.

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV ¶1 (lead-in)** | 2 | _The APIP is a five-phase lifecycle (Fig. 1)._ | This one-line lead-in says APIP has five phases and points to Fig. 1. The five subsections that follow walk through them in order, and a sixth describes the record schema. |

### §IV-A. Phase 1: Trigger

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV-A ¶1** | 2 | _A cycle opens when a monitored metric crosses a threshold…_ | A cycle opens when a metric crosses a threshold in a behavioral contract written at deployment, which fixes the task surface, metrics, measurement method, acceptable ranges, escalation policy and human review points. Absolute floors catch severe drops and relative drift triggers catch slow decline that never breaches a floor; the authors note such contracts are rarely written. |
| **§IV-A ¶2 — Statistical discipline of the trigger** | 2 | _Statistical discipline of the trigger. Each metric's envelope…_ | Envelopes are calibrated as mean ± kσ (k = 3), but a naive single-gate rule still raised a false breach in 75% of clean synthetic runs because a contract runs 15–25 tests per tick. So a breach must pass two gates, an effect of at least kσ and Benjamini–Hochberg correction, with per-group minimum sample sizes and a significance level swept on clean runs only and frozen before evaluation. |
| **Fig. 1 — The five-phase lifecycle** | 3 | _Fig. 1. The five-phase APIP lifecycle._ | The figure shows the contract governing trigger and exit, attribution selecting the starting tier, escalation within the window, and one of five exit outcomes. A re-breach loops back to Phase 1 and every cycle is written to the APIP record. |

### §IV-B. Phase 2: Cause Attribution

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV-B ¶1** | 2 | _Misdiagnosis invites tier mismatch…_ | Misdiagnosis leads to the wrong tier, for example a prompt patch on a stale retrieval corpus, which costs effort and fixes nothing, so attribution must run before any intervention. Step-level methods find the guilty agent or step in one trajectory, while Phase 2 classifies a window-level degradation into a Section III category to pick a tier. |
| **§IV-B ¶2** | 2 | _Attribution is a three-stage funnel._ | Stage 1 splits every metric by task category, role and segment into a disaggregation signature; Stage 2 has a MAST annotator from a different model family label failing traces; Stage 3 applies a frozen, hashed mapping to output a failure mode with confidence, or abstain. MAST labels alone are not enough because one cluster can map to different categories depending on the signature, and abstentions are reported alongside accuracy, never in place of it. |

### §IV-C. Phase 3: Intervention Planning and the Tier Model

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV-C ¶1** | 3 | _Interventions are grouped into three tiers by locus…_ | Tiers are defined by where the fix lands, not by cost: Tier 1 is the prompt (constraints, persona, examples), Tier 2 is retrieval and context (RAG, knowledge base, tool schemas), Tier 3 is the model (fine-tuning, DPO, replacement). Attribution picks the starting tier and escalation is allowed inside the window. |

### §IV-D. Phase 4: Remediation Window and Check-In Cadence

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV-D ¶1** | 3 | _The window bounds the period in which interventions are applied…_ | The window bounds when interventions run and when a decision is due, scaling from 7–14 days for Tier 1 to 30–60 days for Tier 3. Check-ins at 25%, 50% and 75% look across Kirkpatrick levels to flag surface-only gains, and no improvement at the first check-in escalates the tier immediately. |

### §IV-E. Phase 5: Exit Evaluation

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV-E ¶1** | 3 | _At window close, exit evaluation records one of five outcomes._ | Every cycle ends in exactly one of five states: resolved (envelope holds two consecutive ticks and survives a ten-tick observation window), timeout, regressed, recalibrated, or retired. Regressed stops an apparent recovery from counting as success, and recalibrated (re-baselining the contract) is deliberately not scored as resolution. |

### §IV-F. The APIP Record as a Declarative Schema

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§IV-F ¶1** | 3 | _Each APIP is an instance of a declarative schema._ | Each cycle is a record in a declarative schema where three field groups do the work: contract_id forces a contract to exist, regression_ticks and exit_outcome record whether recovery held, and two SHA-256 hashes pin the mapping table and contract. An auditor can recompute the hashes against the run manifest, which extends Chan et al.'s visibility from agents to decision rules and makes pre-registration checkable. |

## §V. Evaluation in Two Live Multi-Agent Environments

Pages 3–5.

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§V ¶1 (lead-in)** | 3 | _We evaluate the APIP end-to-end, from calibration to exit…_ | The protocol runs end to end with real LLM inference and injected failures in two environments: τ²-bench banking, which scores actions against database state and has a corpus that can be staled, and ChatDev, a CEO→CTO→Programmer→Reviewer→Tester mesh. The same machinery governs both without modification. |

### §V-A. Shared Harness and Experimental Design

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§V-A ¶1** | 3 | _Both environments plug into a common controller through an adapter interface…_ | Both environments share one controller and trace format, with Gemma 4 31B as the τ²-bench backbone (fp8 from a second provider for the replication), Qwen 2.5 for ChatDev, and Llama 3.1 8B as the judge, all at temperature 0. Runs proceed in ticks of five episodes: calibrate, inject on a pre-registered schedule, trigger, attribute, intervene, and exit. |
| **§V-A ¶2 — Baseline family** | 4 | _Baseline family. The drift cell runs under four conditions…_ | The drift cell runs four conditions: APIP, no-action, undiagnosed (a cheapest-first prompt patch applied regardless of cause) and oracle (true mode revealed, correct tier applied at once). No-action and oracle bracket the range, undiagnosed isolates the cost of patching without diagnosis, and a test enforces that APIP never sees the ground truth. |
| **§V-A ¶3 — Statistical discipline** | 4 | _Statistical discipline. Injection schedules, post-calibration thresholds…_ | Schedules, thresholds, the mapping table and the analysis plan were all fixed before the evaluated runs, and judges are independent of backbones by construction. Table II is one seed and the replication adds three seeds for two arms, so the paper reports trajectories, not confidence intervals. |
| **Table II — τ²-bench drift cell, seed 13** | 4 | _TABLE II: τ²-bench drift cell, seed 13, original vendor._ | All four conditions detect at tick 17; the oracle exits at 19 (TTR 2), APIP at 29 (TTR 12), while undiagnosed runs four cycles (TTRs 2, 4, 2, n/a) and times out at 39 like no-action. It is the single-seed core result and the source of the fourfold TTR trap. |

### §V-B. τ²-bench: Behavioral Drift with Deterministic Ground Truth

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§V-B ¶1** | 4 | _The primary drift experiment injects nothing into the agent…_ | The drift injection leaves the agent alone and moves the world: bank policy clauses and ground truth change, one more clause every five ticks from tick 12, while the retrieval corpus stays frozen. This mimics the familiar incident of an agent confidently citing superseded policy, with the database scoring every action objectively. |
| **§V-B ¶2** | 4 | _Detection fired at tick 17 in every condition…_ | Detection fired at tick 17 in every condition, five ticks after injection, on the judge-scored policy-citation error rate; the injection manifested in two of three original-vendor seeds, and the third barely moved but is reported anyway. The four-condition comparison is single-seed, and no false alarm fired across twenty clean ticks at any swept operating point. |
| **§V-B ¶3** | 4 | _Under APIP, attribution returned behavioral_drift at confidence 0.65…_ | APIP attributed behavioral drift correctly on the first try (0.65) and its Tier 2 corpus refresh resolved in 12 ticks against the oracle's 2, ten of which are the untuned re-attribution cadence, so the gap is protocol overhead. A pilot showed why exit re-measures the envelope: a partial refresh closed the ticket, re-breached within four ticks, and was caught because exit does not trust the intervention log. |
| **§V-B ¶4** | 4 | _Undiagnosed reproduced the ad-hoc pattern._ | The undiagnosed responder patched, recovered and re-breached four times with three regressions, then timed out no better than no action. Part of that is built in, since a patch cannot name a clause that does not exist yet, but the second re-breach at tick 20 hit text the patch already carried, so shallow patching failed even on static material. |
| **§V-B ¶5** | 4 | _This quantifies a trap in how remediation is scored._ | On per-cycle time-to-resolution the undiagnosed responder beats APIP fourfold, because each shallow patch closes quickly without fixing anything. Mean TTR without a durability criterion therefore ranks the worst strategy first, so the paper uses durable exit as the outcome measure. |
| **§V-B ¶6 — Replication on a second vendor** | 4 | _Replication on a second vendor. After the original backbone was withdrawn…_ | After the original backbone was withdrawn, a pre-registered replication ran APIP and undiagnosed on seeds 21–23 with the same weights at fp8 from a second vendor (plus a seed-13 APIP bridge); drift manifested everywhere but the predicted tick-17 detection held in none of seven cells, and all ten APIP attributions were correct. APIP regressed less on every seed (1, 1, 2 against 2, 2, 3) and ended resolved on seeds 22, 23 and the bridge while undiagnosed timed out on all three, but those resolutions came late and are marked censored. |
| **Table III — Pre-registered replication** | 4 | _TABLE III: Pre-registered replication of the APIP and undiagnosed arms…_ | Seeds 21–23 plus the seed-13 APIP bridge on a second vendor at fp8: undiagnosed times out on every seed with 2, 2, 3 regressions, while APIP has 1, 1, 2 and ends resolved on 22, 23 and the bridge. The dagger marks those resolutions as censored because fewer than ten observation ticks remained before the horizon. |

### §V-C. ChatDev: Alignment Creep and Input Brittleness

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§V-C ¶1** | 5 | _Alignment creep perturbs the Reviewer persona cumulatively…_ | Creep loosens the ChatDev Reviewer persona one rung every three ticks; build success never left 1.00, so only the drift trigger could see it, and it fired at lag 0 on review engagement. Attribution abstained on one rung, then returned alignment_creep at 0.73, and a Tier 1 charter re-injection restored engagement (6.85→7.76) and resolved at TTR 17, while a companion cell attributed correctly but timed out because creep has no tier to escalate to. |
| **§V-C ¶2** | 5 | _Input brittleness strips the Programmer's GUI exemplars…_ | Removing the Programmer's GUI exemplars collapsed GUI requirement coverage from 1.00 to 0.27 while a CLI control held at 1.00, so the failure hits one category, not the system. The paper makes a power argument: a category with share s needs 1/s² times as many episodes to detect in the aggregate (25× at 20%, about 4 versus 104 episodes), which is why disaggregated envelopes with per-group power floors are needed. |

### §V-D. Attribution Quality Across All Cells

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§V-D ¶1** | 5 | _Because every injected cell carries ground truth, attribution is scored…_ | Across fifteen cycles under the frozen table (four original, ten replication, one tool-misuse), fourteen attributed and all fourteen were correct, with one abstention to the horizon (7%) and one more first-attempt abstention later retried correctly. Only APIP runs count, and the injected modes are structurally distinct, so the funnel was never asked to separate a confusable pair. |
| **§V-D ¶2 — A first live escalation** | 5 | _A first live escalation. A pre-registered tool-misuse cell…_ | A pre-registered cell corrupted the tool schema, tool errors jumped from 0.02 to 0.87, the absolute trigger fired at lag 0, and attribution returned tool_misuse at 0.61 on retry (by the aggregate rule, since the predicted disaggregation rule cannot fire in a single-category environment). The Tier 1 patch failed, the window expired, the controller escalated to Tier 3, errors fell to zero and stayed there (censored resolution at TTR 19); the confusable stale-schema case remains untested. |

## §VI. Limitations and Open Problems

Pages 5–6.

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§VI ¶1 — Evidence base** | 5 | _Evidence base. The four-condition comparison is a single seed…_ | The four-condition comparison is one seed, the replication covers two arms on three seeds, and attribution rests on fifteen cycles, so the results show the protocol runs end to end and illustrate the durability argument without establishing effect sizes. All degradation is injected, and a comparison against an adaptive, diagnosis-based responder is still needed. |
| **§VI ¶2 — Measurement** | 5 | _Measurement. Two contract metrics depend on an LLM judge._ | Two contract metrics depend on an LLM judge, kept independent of the backbone and scoring one atomic claim at a time behind a recall-oriented pre-filter, but judge error is still a bounded unknown. Susceptibility to stale-corpus drift varies by model (policy-fact statement rate 3.3% to 37.5%), so thresholds must be calibrated per deployment, which is the contract's job. |
| **§VI ¶3 — Reproducibility** | 5 | _Reproducibility. Contract, mapping table, and model names are pinned…_ | Run manifests pin the contract, the mapping table (SHA-256 prefix efe349e92d04af62) and the models, but the harness and traces are not public, and the hosted backbone was deprecated on 2026-09-03, one day after the cells ran. The same weights at fp8 reproduced the drift while 4-bit opened no cycle, so serving precision is part of the pinned configuration; the paper also discloses a one-episode tick and a horizon-labeling defect, with re-scored labels kept beside the originals. |
| **§VI ¶4 — Operational cost** | 6 | _Operational cost. Contracts, attribution, and per-cycle records add work…_ | Contracts, attribution and per-cycle records add work that grows with the fleet. The cost has not been measured, and large, fast-changing fleets will need lighter contract templates and tooling. |
| **§VI ¶5 — Open problems** | 6 | _Open problems. Naturally occurring degradation is the most immediate next step._ | The next step is naturally occurring degradation: CoffeeBench was specified but not run, because its 90-day horizon resists truncation and one replication exceeded the compute budget tenfold, and it is where the recalibrated exit becomes necessary. Contract authoring needs cross-functional agreement without tooling, attribution must scale beyond step-level methods (up to 36.2% on Who&When), and AI deployments lack the manager–HR ownership a PIP assumes. |

## §VII. Conclusion

Pages 6.

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **§VII ¶1** | 6 | _APIP treats post-deployment remediation as a governed lifecycle…_ | APIP scores exit against the contract envelope rather than the intervention log, and pinned models plus a hashed mapping table let an auditor check that the analysis was not fitted afterward. In the primary cell the undiagnosed responder regressed three times and ended like no action while winning on per-cycle TTR, which shows how a speed-only scorecard can pick the wrong responder; stronger baselines and natural degradation come next. |

## AI Declaration

| ID | Page | Opens with | Two-sentence summary |
|---|---|---|---|
| **AI Declaration** | 6 | _The conceptual framework originated with the authors…_ | The framework originated with the authors and was developed with Claude, which was also used for editing, drafting, condensing a longer manuscript, building the simulation testbed, and assembling Table II. The authors reviewed and revised everything, take full responsibility, and state that no AI system generated references. |

