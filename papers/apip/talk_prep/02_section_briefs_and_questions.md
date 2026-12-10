# APIP camera-ready: section briefs and likely questions

For each section: the paragraphs it covers, a one-line takeaway, a 3–5 paragraph brief,
and the questions you are likely to get, with a suggested answer and where to point in the paper.

Question tags: **asker type** · difficulty (●○○ warm-up, ●●○ probing, ●●● tough) ·
🔁 means a reviewer raised the same concern. 🆕 marks comparisons to work that appeared after
submission (see `related_work/`). ⚠ notes flag answers the paper does not fully support:
prepare those before the talk.

## Contents

- [§I Introduction](#i) — 7 questions
- [§II Background and Related Work](#ii) — 10 questions
- [§III A Taxonomy of Agent Failure Modes](#iii) — 7 questions
- [§IV The APIP Framework](#iv) — 10 questions
- [§V Evaluation in Two Live Multi-Agent Environments](#v) — 10 questions
- [§VI Limitations and Open Problems](#vi) — 10 questions
- [§VII Conclusion](#vii) — 9 questions
- [§FRONT Title, Abstract, and AI Declaration (front and back matter)](#front) — 5 questions

<a id="i"></a>

## §I. Introduction

> **Covers:** §I ¶1 (p. 1), §I ¶2 (p. 1), §I ¶3 (p. 1), §I ¶4 (p. 1), §I ¶5 (p. 1), §I ¶6 (p. 1), §I ¶7 (p. 1)  
> **Takeaway:** Pre-deployment evaluation is mature; post-deployment remediation has no standard form, and APIP proposes one.

### Brief

The introduction sets up a gap. Teams have good tools for evaluating agents before release (benchmarks, red-teaming, RLHF alignment), but once an agent is in production and starts to degrade, there is no standard way to respond. The paper grounds this in two sources: a survey of 413 practitioners in regulated industries in which 94% reported Day 2 operational issues, and Pan et al.'s study of 86 deployed systems, which found reliability to be the top challenge and saw it handled through system design rather than any remediation lifecycle (§I ¶1).

The second paragraph describes what happens instead. Engineers patch prompts, product managers file tickets, systems get rolled back, and agents recover informally or disappear. Nothing records what was tried and nothing checks whether it worked. The authors frame this as a governance risk as well as an engineering one, citing the EU AI Act's documentation and oversight requirements and Chan et al.'s argument that accountability depends on traceable operational history (§I ¶2).

The proposed answer borrows the structure of the HR performance improvement plan: defined goals, measured checkpoints, a bounded window, and explicit outcomes. Kirkpatrick's four-level training-evaluation model supplies the question of whether a fix produced lasting change or only a surface improvement (§I ¶3). In the talk, stress that the analogy is structural; Section II-B says outright that APIP drops the punitive connotations.

The four contributions (§I ¶4–¶7) are worth memorizing in order: (1) the five-phase lifecycle with disciplined triggers and five exit states; (2) a remediation-oriented five-category taxonomy with a frozen deterministic mapping from MAST labels and disaggregation signatures to categories and tiers; (3) a three-tier intervention hierarchy with escalation, evaluated through Kirkpatrick, plus a declarative record schema; (4) an end-to-end evaluation in two live multi-agent environments against no-action, undiagnosed and oracle baselines, with attribution scored against injected ground truth.

### Likely questions (7)

**Q1. Why can't existing MLOps monitoring and incident management handle this? Isn't this just an on-call runbook?**  
`Practitioner` · ●●○ probing

> Monitoring tells you something degraded; incident processes tell you who responds. Neither fixes a contract before deployment, requires a diagnosis before a fix, bounds the fix in a window, or scores the exit by whether the agent stays back in its envelope. APIP adds those pieces and a record that shows what was tried and whether it held. AgentCompass is the closest example of detection without a prescribed remedy.
>
> **Point to:** §I ¶2 (p. 1), §II-A ¶1 (p. 1), §IV-E ¶1 (p. 3)

**Q2. What evidence do you have that the post-deployment gap is real and not just anecdote?**  
`Researcher` · ●○○ warm-up

> Two sources: a 2026 survey of 413 practitioners in regulated industries (94% reported Day 2 operational issues) and Pan et al.'s 'Measuring agents in production' (86 deployed systems, 20 case studies, 26 domains), where reliability was the top challenge and was handled by system design, not a remediation lifecycle.
>
> **Point to:** §I ¶1 (p. 1)
>
> ⚠ The 94% figure comes from a vendor survey (DataRobot). If pressed, acknowledge the source and lean on Pan et al. as the independent study.

**Q3. Why frame this around an HR performance improvement plan? Isn't anthropomorphizing agents misleading?**  
`Skeptic` · ●●○ probing · 🔁 raised in review

> We borrow the structure, not the psychology: a stated deficiency, a diagnosis, corrective actions, a bounded window, check-ins and an explicit outcome. Section II-B says APIP drops the punitive connotations and that operators impose the plan because an agent cannot improve itself. The analogy is a way to get organizations to recognize the shape; the contribution is the protocol and the scoring rule.
>
> **Point to:** §I ¶3 (p. 1), §II-B ¶1 (p. 2)

**Q4. Which of the four contributions is the most important?**  
`Researcher` · ●○○ warm-up

> The scoring insight that comes out of contributions (1) and (4): remediation should be scored by durable return to contract, not by whether the intervention was done or how fast a ticket closed. The undiagnosed responder looks four times faster on TTR and is the worst strategy in the drift cell.
>
> **Point to:** §I ¶4 (p. 1), §I ¶7 (p. 1), §V-B ¶5 (p. 4)

**Q5. Who is the intended user of APIP: ML engineers, SREs, product owners, or compliance?**  
`Practitioner` · ●●○ probing

> All of them, at different phases. The contract needs ML engineering, product and legal to agree up front; the trigger and attribution are engineering; the record serves audit and governance. The paper lists the missing ownership model (no equivalent of the manager plus HR pairing behind a human PIP) as an open problem that will stall adoption if unsolved.
>
> **Point to:** §VI ¶5 (p. 6), §IV-F ¶1 (p. 3)

**Q6. How does this relate to the EU AI Act in practice? Would an APIP record satisfy a regulator?**  
`Governance` · ●●● tough

> The Act requires post-market monitoring, record-keeping and corrective action. The APIP record links each cycle to an agent, a contract and an outcome, and hashes the decision rules in force. We do not claim it satisfies any specific article; we claim it produces the kind of traceable history the Act and Chan et al. call for.
>
> **Point to:** §I ¶2 (p. 1), §II-C ¶1 (p. 2), §IV-F ¶1 (p. 3)
>
> ⚠ Avoid claiming legal compliance. The paper only says the fields put the linkage into practice.

**Q7. Does APIP apply to single agents or only to multi-agent systems?**  
`Practitioner` · ●○○ warm-up

> Both. The four intrinsic failure modes apply to any agent; τ²-bench is closer to a single customer-service agent with a user simulator, and ChatDev is a role-differentiated mesh. Only exogenous disruption is specifically a multi-agent (mesh) phenomenon, and its remediation is left to future work.
>
> **Point to:** §V ¶1 (lead-in) (p. 3), §III ¶1 (p. 2)

<a id="ii"></a>

## §II. Background and Related Work

> **Covers:** §II-A ¶1 (p. 1), §II-A ¶2 (p. 1), §II-B ¶1 (p. 2), §II-C ¶1 (p. 2)  
> **Takeaway:** Prior work detects degradation or repairs single executions; APIP decides whether, where, and until when to remediate an agent against its contract.

### Brief

Section II has three short subsections. II-A, the deployment gap, argues that post-deployment monitoring gets far less attention than pre-release evaluation. Pan et al.'s production survey says little about what teams do after release, AgentCompass detects degradation but prescribes no fix, and Rath's simulation puts a number on unchecked drift: a 42% drop in task success (§II-A ¶1).

The second paragraph of II-A is the positioning paragraph, and the one most likely to come up in questions. MAST is a failure taxonomy with an LLM-annotator pipeline; it says what went wrong in a trace but does not choose a remedy, so APIP uses it only as Stage 2 of attribution. AgentDebugX closes a detect–attribute–recover–rerun loop for one failed execution, and RAIL Guard rewrites outputs until eight responsibility dimensions pass. Both repair an instance. In Kirkpatrick terms a good rerun is Level 1/2 evidence, not durable recovery of the agent, and APIP sits a level above them, deciding whether an aggregate degradation warrants intervention, at what tier, and for how long (§II-A ¶2).

II-B explains the two borrowed frameworks. The PIP contributes structure only: observed deficiencies, root causes, corrective actions, a time window, check-ins and success criteria. Because an agent cannot improve itself, operators impose and carry out the plan. Kirkpatrick's four levels (Reaction, Learning, Behavior, Results) are mapped onto agents as immediate output change (Level 1/2), durable change on the failure-mode class (Level 3), and the contract's business metrics (Level 4). The key sentence is that a Level 1/2 gain alone suppresses a symptom without fixing the agent (§II-B ¶1).

II-C ties the record to governance. The EU AI Act requires post-market monitoring and record-keeping, and Chan et al. argue that accountability depends on identifiers, monitoring and activity logs that connect actions to agents and responsible people. The record's record_id, agent_id, contract_id and exit_outcome fields put that connection into practice (§II-C ¶1). Table I, the taxonomy, sits physically in this section but is discussed in Section III.

### Likely questions (10)

**Q1. How is APIP different from AgentDebugX or RAIL Guard, which also close a detect-and-repair loop?**  
`Researcher` · ●●○ probing

> They repair one execution or one output and count a successful rerun or converged rewrite as the end. That is Level 1/2 evidence. APIP works on window-level degradation of the agent against its contract, chooses a tier, bounds a window, and only counts success if the envelope holds through a ten-tick observation period. They could serve as Tier 1 tools inside an APIP cycle.
>
> **Point to:** §II-A ¶2 (p. 1), §IV-E ¶1 (p. 3)
>
> ⚠ The last sentence (using them inside a cycle) is a reasonable talk answer but is not stated in the paper.

**Q2. Why build on MAST rather than your own trace taxonomy?**  
`Researcher` · ●●○ probing

> MAST is empirically derived and has a working LLM-annotator pipeline, so we reuse it for trace labeling. But its categories say what went wrong in a trace, not where the fix lands. Stage 3 maps MAST labels plus a disaggregation signature onto our five remediation categories, and two rules can share a MAST cluster yet resolve to different categories.
>
> **Point to:** §II-A ¶2 (p. 1), §IV-B ¶2 (p. 2)

**Q3. Kirkpatrick was designed for human training. What do Levels 1–4 actually mean for an agent?**  
`Skeptic` · ●●○ probing

> Level 1/2: the intervention changed immediate output patterns. Level 3: durable change on the failure-mode class, measured over the observation window. Level 4: the contract's business metrics improved. A prompt patch that suppresses one symptom is Level 1/2; the check-ins look across levels to flag gains that stay at the surface.
>
> **Point to:** §II-B ¶1 (p. 2), §IV-D ¶1 (p. 3)

**Q4. Isn't 'performance improvement plan' a loaded term? Did you consider a neutral name?**  
`Governance` · ●○○ warm-up · 🔁 raised in review

> We kept the name because it signals the structure people already know (goals, checkpoints, a window, an outcome) and because the title is meant to provoke. The paper says APIP adopts only the structural elements and none of the punitive connotations; its purpose is to restore the agent to its contract.
>
> **Point to:** §II-B ¶1 (p. 2)

**Q5. What about AgentCompass and other production monitoring tools? Couldn't they be extended to remediate?**  
`Practitioner` · ●●○ probing

> They could supply the monitored metrics that feed the trigger. What they lack is the rest of the cycle: a statistically disciplined breach rule, attribution before intervention, a tier choice, a window and a scored exit. APIP is designed to sit on top of whatever monitoring a team already has.
>
> **Point to:** §II-A ¶1 (p. 1), §IV-A ¶1 (p. 2)

**Q6. How strong is the Rath 42% figure? Is it from real deployments?**  
`Skeptic` · ●●○ probing

> No, and the paper says so: Rath reports it 'in simulation'. We cite it as an illustration of how much unchecked drift can cost, not as a field measurement.
>
> **Point to:** §II-A ¶1 (p. 1)

**Q7. How do step-level attribution methods (Who&When, AgentTrace) fit in?**  
`Researcher` · ●●● tough

> They find the responsible agent or step inside one failed trajectory. Phase 2 works one level above them, classifying a degradation across a window into a remediation category. They are also still weak: up to 36.2% step-level accuracy is reported on Who&When. Scaling window-level attribution is listed as an open problem.
>
> **Point to:** §IV-B ¶1 (p. 2), §VI ¶5 (p. 6)

**Q8. Didn't Datadog just ship this? Salesforce, Microsoft and AWS all have agent-fixing features now.**  
`Practitioner` · ●●● tough · 🆕 related work since submission

> They make fixing faster: they cluster failures, suggest a fix, turn failures into regression tests and roll out to a slice of traffic. APIP answers a different question, whether the fix held. None of those products, as announced, defines a contract that opens the case, a bounded window, named outcomes such as regressed or retired, a prompt → retrieval → model ladder, or a rule that success counts only if the envelope stays restored. APIP could run on top of them. Our drift cell shows why the difference matters: the fastest fixer was the worst one.
>
> **Point to:** §II-A ¶2 (p. 1), §IV-E ¶1 (p. 3), §V-B ¶5 (p. 4)
>
> ⚠ Datadog Fix with Bits (2026-11-30), Salesforce Agent Optimizer (2026-09-28), Microsoft Foundry (2026-11-17), AWS AgentCore quality optimization (preview, unverified). Known from announcements and press coverage only: say 'as announced'. See related_work/recent_related_work_report.md.

**Q9. How is this different from MeshHeal, which also detects degraded agents, removes them, and brings them back?**  
`Researcher` · ●●○ probing · 🆕 related work since submission

> MeshHeal (arXiv 2609.29015, Sept 2026) is the closest academic lifecycle: it spots gray-failing agents against their peers, drops them from routing and reintegrates them after recovery probes. It has no contract written at deployment, no multiple-testing control, no diagnosis that chooses a fix tier, and no durability score. Its exclude and reintegrate steps resemble our retired and resolved exits, but it routes around a bad agent rather than remediating it.
>
> **Point to:** §II-A ¶2 (p. 1), §IV-B ¶1 (p. 2), §IV-E ¶1 (p. 3)
>
> ⚠ Posted after our submission. Checked on its abstract page only.

**Q10. Agentic Behavior Engineering already uses a versioned behavior contract and routes findings to the asset that needs to change. What's new in APIP?**  
`Researcher` · ●●● tough · 🆕 related work since submission

> ABE (arXiv 2611.05454, Nov 2026) is about engineering and release-gating behavior: it gates on per-scenario pass^k and classifies production runs against the contract. That agrees with our case for disaggregated monitoring. APIP adds the post-deployment remediation cycle on top: a statistically gated breach, attribution to a remediation category with a frozen hashed mapping, tier escalation within a bounded window, and scored exit states.
>
> **Point to:** §IV-A ¶1 (p. 2), §IV-A ¶2 (p. 2), §IV-B ¶2 (p. 2)
>
> ⚠ A search snippet says ABE defines behavioral SLOs and error budgets. Read its full text before the talk, and do not claim the contract idea itself as new.

<a id="iii"></a>

## §III. A Taxonomy of Agent Failure Modes

> **Covers:** §III ¶1 (p. 2), Table I (p. 2)  
> **Takeaway:** Classify by where the fix must land, not by the symptom, and monitor disaggregated splits because aggregates hide brittleness.

### Brief

Section III is one paragraph built around Table I. It defines five remediation-oriented failure modes: behavioral drift (the world diverges from training or retrieval context), input brittleness (strong on typical inputs, catastrophic on a subclass), alignment creep (subtle drift in tone, values or policy compliance), tool misuse (right intent, wrong tool call), and exogenous disruption (peers degrade after a mesh change with no intrinsic cause). Each row gives signals, a Kirkpatrick level and a starting tier.

The design rule that sets this apart from MAST is that categories name actionable causes, and classification follows the intervention locus, not the surface symptom. The worked example is worth quoting in the talk: a stale tool schema that gets invoked incorrectly is world-state divergence and goes to drift (Tier 2, fix the schema), not to tool misuse, even though the symptom is a bad tool call (§III ¶1).

Two monitoring properties follow. First, aggregate metrics mask input brittleness: an agent at 85% overall success can fail catastrophically on the 8% of requests from one segment, so the trigger must watch disaggregated splits. This sets up the power argument in §V-C ¶2. Second, exogenous disruption is the only mode not caused by the failing agent. Attribution reaches it only by exclusion, when no intrinsic mode explains a degradation whose onset lines up with a mesh change such as a new, individually competent peer. Its remediation is a mesh-level protocol left to future work.

Table I's tier column is the operational heart of the taxonomy: drift → Tier 2 (retrieval/RAG update); brittleness → Tier 1 (examples) or Tier 3 (fine-tune); creep → Tier 1 (prompt constraint injection); tool misuse → Tier 1 (prompt) or Tier 3 (fine-tune); exogenous disruption → mesh-level protocol. Note that creep has only Tier 1, which is why the companion creep cell in §V-C could not escalate.

### Likely questions (7)

**Q1. Why five categories? How do you know the taxonomy is complete?**  
`Researcher` · ●●● tough

> We do not claim completeness. The categories are chosen so each maps to a distinct intervention locus; a failure that fits none of the intrinsic modes falls through to exogenous disruption or to abstention, and abstentions are logged and scored rather than forced into a category.
>
> **Point to:** §III ¶1 (p. 2), §IV-B ¶2 (p. 2)

**Q2. Real failures are often mixed: drift plus tool misuse at once. How does a single-label taxonomy handle that?**  
`Skeptic` · ●●● tough

> The mapping emits one failure mode with a confidence score or abstains, so a genuinely mixed case would surface as low confidence or abstention and the check-ins and escalation give a second chance. We have not tested co-occurring modes; the injected modes are structurally distinct, which the paper flags as a limitation.
>
> **Point to:** §IV-B ¶2 (p. 2), §V-D ¶1 (p. 5)
>
> ⚠ Mixed-mode attribution is not evaluated. Say so plainly.

**Q3. Your stale-tool-schema example sounds exactly like tool misuse. Isn't that the confusable pair you never tested?**  
`Skeptic` · ●●● tough · 🔁 raised in review

> Yes. The precedence rule routes a stale schema to drift and a corrupted or misused schema to tool misuse. We tested the corrupted case in the tool-misuse cell; the stale case, which is the confusable one, is explicitly listed as untested at the end of §V-D.
>
> **Point to:** §III ¶1 (p. 2), §V-D ¶2 (p. 5)

**Q4. How is alignment creep distinguished from legitimate drift in what users want?**  
`Researcher` · ●●○ probing

> Creep is a change in the agent's own behavior against its contract (tone, values, policy compliance) while the environment stays put. If attribution concludes the environment legitimately moved, the exit is 'recalibrated': the contract is re-baselined and the agent left alone, and that is not counted as resolution.
>
> **Point to:** Table I (p. 2), §IV-E ¶1 (p. 3)

**Q5. How would you actually detect exogenous disruption if attribution only reaches it by exclusion?**  
`Researcher` · ●●● tough · 🔁 raised in review

> By exclusion plus timing: no intrinsic mode explains the degradation and its onset coincides with a mesh-composition event, such as a new peer joining. We do not evaluate it in this paper and leave the mesh-level protocol to future work.
>
> **Point to:** §III ¶1 (p. 2), Table I (p. 2)
>
> ⚠ Background you know but the camera-ready does not include: the submitted version had a ChatDev peer-insertion experiment that produced a null result, likely because ChatDev's bounded shared context does not propagate the effect. It was dropped.

**Q6. Why does brittleness map to Tier 1 or Tier 3? How do you choose?**  
`Practitioner` · ●●○ probing

> Tier 1 (restoring or adding examples) is the cheap first move; Tier 3 (fine-tuning) is for when lower tiers are exhausted or the failure is in the weights. Attribution sets the starting tier and escalation happens inside the window if the first check-in shows no improvement.
>
> **Point to:** Table I (p. 2), §IV-C ¶1 (p. 3), §IV-D ¶1 (p. 3)

**Q7. Where do the 85% and 8% numbers come from?**  
`Statistician` · ●○○ warm-up

> They are an illustration of masking, not a measurement. The measured version is in §V-C: GUI coverage collapsed to 0.27 while the CLI control held at 1.00.
>
> **Point to:** §III ¶1 (p. 2), §V-C ¶2 (p. 5)

<a id="iv"></a>

## §IV. The APIP Framework

> **Covers:** §IV ¶1 (lead-in) (p. 2), §IV-A ¶1 (p. 2), §IV-A ¶2 (p. 2), Fig. 1 (p. 3), §IV-B ¶1 (p. 2), §IV-B ¶2 (p. 2), §IV-C ¶1 (p. 3), §IV-D ¶1 (p. 3), §IV-E ¶1 (p. 3), §IV-F ¶1 (p. 3)  
> **Takeaway:** Trigger → attribute → plan a tier → bounded window → scored exit, all governed by a contract and written to a hashed record.

### Brief

Section IV is the protocol, laid out as five phases (Fig. 1) plus the record. Phase 1, the trigger (IV-A), opens a cycle when a monitored metric crosses a threshold defined in a behavioral contract written at deployment. The contract fixes the task surface, success metrics, measurement method, acceptable ranges, escalation policy and human review points. Absolute floors catch severe drops; relative drift triggers catch slow decline that never breaches a floor. The trigger paragraph on statistical discipline is the one reviewers praised: envelopes are mean ± kσ with k = 3, yet a naive single-gate rule produced at least one false breach in 75% of clean synthetic runs because a realistic contract runs 15–25 tests per tick. APIP therefore requires two gates, an effect of at least kσ and survival of Benjamini–Hochberg correction across the metric family, plus a minimum episode count per disaggregated group, with the significance level swept on clean runs only and frozen before evaluation (§IV-A ¶2).

Phase 2, cause attribution (IV-B), runs before any intervention because misdiagnosis causes tier mismatch, as when a prompt patch is applied to a stale corpus. It is a three-stage funnel. Stage 1 builds a disaggregation signature by splitting every metric by task category, agent role and user segment. Stage 2 has a MAST annotator, from a different model family than the backbone, label a sample of failing traces. Stage 3 applies a deterministic mapping, frozen before evaluation and hashed into every run manifest, and emits a failure mode with a confidence score or abstains. Abstention rate is reported alongside accuracy, never instead of it (§IV-B ¶1–¶2).

Phase 3 (IV-C) defines tiers by locus, not by cost: Tier 1 is the prompt, Tier 2 is retrieval and context (RAG, knowledge base, tool schemas), Tier 3 is the model (fine-tuning, DPO, replacement). Attribution picks the starting tier and escalation is allowed within the window. Phase 4 (IV-D) bounds the window, 7–14 days for Tier 1 and 30–60 days for Tier 3, with check-ins at 25%, 50% and 75% that look across Kirkpatrick levels. No improvement at the first check-in escalates immediately rather than at expiry.

Phase 5 (IV-E) is where durability lives. Every cycle ends in exactly one of five states. Resolved requires the envelope to hold for two consecutive ticks, and a re-breach in the following ten-tick observation window turns that cycle into regressed and reopens Phase 1. Timeout means the window closed without resolution. Recalibrated means the environment legitimately moved and the contract was re-baselined, and it is deliberately not scored as resolution. Retired closes the agent out. Extending the window is a check-in decision, not an exit.

The record (IV-F) is a declarative schema with three field groups that matter: contract_id forces a contract to exist; regression_ticks and exit_outcome record whether recovery held; mapping_table_sha256 and contract_sha256 let an auditor recompute hashes against the run manifest and confirm which rules were in force. That makes pre-registration checkable and extends Chan et al.'s visibility mechanisms from agents to decision rules.

### Likely questions (10)

**Q1. Where does the behavioral contract come from, and who writes it? Most teams don't have one.**  
`Practitioner` · ●●○ probing

> It is written at deployment and fixes the task surface, metrics, measurement method, ranges, escalation policy and human review points. The paper admits such contracts are rarely written and that authoring one needs agreement across ML engineering, product and legal with no tooling to support it. contract_id is mandatory in the record precisely to force the contract to exist.
>
> **Point to:** §IV-A ¶1 (p. 2), §IV-F ¶1 (p. 3), §VI ¶5 (p. 6)

**Q2. Why k = 3, and why Benjamini–Hochberg rather than Bonferroni?**  
`Statistician` · ●●● tough

> k = 3 is the conventional control-chart width and is reported as the value used here. The effect-size gate (≥ kσ) keeps breaches practically meaningful; BH controls the false discovery rate across the 15–25 simultaneous tests per tick without being as conservative as family-wise control, which would cost detection power on small effects.
>
> **Point to:** §IV-A ¶2 (p. 2)
>
> ⚠ The paper states k = 3 and BH but does not justify BH over Bonferroni. The FDR-versus-FWER reasoning is yours to give; it is not in the text.

**Q3. The 75% false-breach figure: on what environment, and how many runs?**  
`Statistician` · ●●● tough · 🔁 raised in review

> On a synthetic environment, with a naive rule comparing a 3-tick rolling mean against the derived floor, at least one false breach occurred in 75% of clean runs. The cause is twofold: a small calibration sample treated as exact, and 15–25 uncorrected tests per tick. In the live τ²-bench cell, no false alarm fired across twenty clean ticks at any swept operating point.
>
> **Point to:** §IV-A ¶2 (p. 2), §V-B ¶2 (p. 4)
>
> ⚠ The number of synthetic runs behind the 75% is not stated in the paper. Have it ready from the harness or say you can share it afterward.

**Q4. Doesn't sweeping the significance level break pre-registration?**  
`Statistician` · ●●● tough

> The sweep uses clean-arm runs only, and clean data carries no information about where triggers should fire on degraded data. The level is frozen before any evaluated window, so pre-registration is preserved.
>
> **Point to:** §IV-A ¶2 (p. 2)

**Q5. Why must the judge differ from the backbone, and does using a small 8B judge hurt attribution?**  
`Researcher` · ●●○ probing

> A judge from the same family may share the failures it is asked to detect, so independence is enforced by construction (Llama 3.1 8B judging Gemma and Qwen). Judge error is acknowledged as a bounded unknown, mitigated by scoring one atomic claim at a time behind a recall-oriented pre-filter. Attribution was correct in all 14 cycles where it attributed, so the small judge did not visibly hurt here.
>
> **Point to:** §IV-B ¶2 (p. 2), §V-A ¶1 (p. 3), §VI ¶2 (p. 5), §V-D ¶1 (p. 5)

**Q6. Why a deterministic, frozen mapping instead of letting an LLM pick the failure mode?**  
`Researcher` · ●●○ probing

> Auditability and pre-registration. A frozen table hashed into every manifest means a post-hoc edit is detectable, and the same inputs always give the same category. An LLM classifier would be harder to audit and could be quietly re-prompted after seeing results.
>
> **Point to:** §IV-B ¶2 (p. 2), §IV-F ¶1 (p. 3)

**Q7. Window lengths of 7–14 days and 30–60 days: where do those come from? Your experiments run in ticks.**  
`Skeptic` · ●●● tough

> They are design guidance for production deployments, scaled by tier cost and lead time. The experiments compress time into ticks of five task episodes. The paper does not claim the day ranges were validated empirically.
>
> **Point to:** §IV-D ¶1 (p. 3), §V-A ¶1 (p. 3)
>
> ⚠ The day ranges are not evaluated. Do not overclaim.

**Q8. Why 'two consecutive ticks' and 'ten ticks' for the exit rule?**  
`Statistician` · ●●● tough

> Two consecutive ticks is the minimum to say the envelope held rather than touched; ten ticks of observation is the durability test that separates resolved from regressed. They are configuration values fixed before evaluation, not tuned on results. A longer observation window would make durability stricter and would have censored more of the replication's late resolutions.
>
> **Point to:** §IV-E ¶1 (p. 3), Table III (p. 4)
>
> ⚠ The paper does not justify these specific values. Treat them as pre-registered configuration choices.

**Q9. Who decides 'recalibrated' versus 'regressed'? Couldn't a team just re-baseline every failure away?**  
`Governance` · ●●● tough

> That is exactly the risk the design guards against. Recalibrated requires attribution to conclude the environment legitimately moved, and it is deliberately not scored as resolution, so it cannot dress up a failure as a success. It is also recorded in the hashed record, so an auditor sees every re-baseline.
>
> **Point to:** §IV-E ¶1 (p. 3), §IV-F ¶1 (p. 3)
>
> ⚠ Recalibrated never fired in the experiments; the paper says CoffeeBench-style natural drift is where it becomes necessary.

**Q10. What does the SHA-256 hash actually buy you if the harness isn't public?**  
`Governance` · ●●● tough

> It commits to the decision rules before results exist. Anyone given access to the runs, or any later release of the harness, can be checked against the printed hash prefix efe349e92d04af62. Without the hash, nobody could tell whether the mapping was adjusted after seeing results.
>
> **Point to:** §IV-F ¶1 (p. 3), §VI ¶3 (p. 5), §VII ¶1 (p. 6)

<a id="v"></a>

## §V. Evaluation in Two Live Multi-Agent Environments

> **Covers:** §V ¶1 (lead-in) (p. 3), §V-A ¶1 (p. 3), §V-A ¶2 (p. 4), §V-A ¶3 (p. 4), Table II (p. 4), §V-B ¶1 (p. 4), §V-B ¶2 (p. 4), §V-B ¶3 (p. 4), §V-B ¶4 (p. 4), §V-B ¶5 (p. 4), §V-B ¶6 (p. 4), Table III (p. 4), §V-C ¶1 (p. 5), §V-C ¶2 (p. 5), §V-D ¶1 (p. 5), §V-D ¶2 (p. 5)  
> **Takeaway:** The undiagnosed responder looks 4× faster on TTR and is the worst strategy; APIP regresses less, and attribution was 14/14 when it attributed.

### Brief

Section V runs the protocol end to end, from calibration to exit, with real LLM inference and injected failures whose ground truth is known. τ²-bench (banking) fits the customer-service motivation, scores every action against deterministic database state, and has a retrieval corpus that can be made stale independently of task ground truth. ChatDev provides a CEO→CTO→Programmer→Reviewer→Tester mesh for creep and brittleness. Both plug into one controller through adapters and a shared span format. The τ²-bench backbone is Gemma 4 31B (provider default precision for Table II, fp8 from a second provider for Table III); ChatDev uses Qwen 2.5 locally; the judge everywhere is Llama 3.1 8B locally; all at temperature 0. A tick is five task episodes. The baselines are no-action and oracle (the bounds) and undiagnosed, a cheapest-first prompt patch applied regardless of cause, which is deliberately simple. Ground truth is quarantined from the controller, and a test enforces that APIP never branches on it (§V ¶1, §V-A ¶1–¶3).

The drift cell (V-B) moves the world rather than the agent: bank policy clauses and ground truth advance, one more clause every five ticks from tick 12, while the retrieval corpus stays frozen. Detection fired at tick 17 in all four conditions. In Table II, the oracle exits at tick 19 (TTR 2), APIP at 29 (TTR 12, correct first-attempt attribution at 0.65 and a Tier 2 corpus refresh), while undiagnosed runs four cycles with three regressions and times out at 39, the same as no-action. Ten of APIP's twelve ticks are the untuned re-attribution cadence. Undiagnosed's failure is partly built in, since a patch cannot name a clause that does not exist yet, but its second re-breach at tick 20 came on text the patch already carried. The punchline (§V-B ¶5): on per-cycle TTR undiagnosed beats APIP fourfold, so mean TTR without a durability criterion ranks the worst strategy first.

The honest-reporting details matter for Q&A. The injection manifested in two of three original-vendor seeds; the third barely moved and is reported anyway. No false alarm fired across twenty clean ticks. After the backbone was deprecated, a pre-registered replication (Table III) ran APIP and undiagnosed on seeds 21–23 with the same weights at fp8 from a second vendor, plus a seed-13 APIP bridge. Drift manifested in every cell, but the pre-registered tick-17 detection held in none of the seven (lags ranged 2–17), which the pre-registration itself reads as a changed backbone. APIP attributed drift in all ten cycles, regressed less on every seed (1, 1, 2 versus 2, 2, 3), and ended resolved on seeds 22, 23 and the bridge, while undiagnosed timed out on all three. Those resolutions came with only one to eight observation ticks left, so they are marked censored, not durable; seed 21 APIP re-breached at tick 34 and timed out.

In ChatDev (V-C), alignment creep loosened the Reviewer persona one rung every three ticks. Build success never left 1.00, so only the drift trigger could see it; it fired at lag 0. Attribution abstained on one rung, then returned alignment_creep at 0.73, and a Tier 1 charter re-injection lifted review engagement from 6.85 to 7.76 within one tick and held, resolving at TTR 17. A companion cell attributed correctly (0.61) but timed out because creep has no higher tier. Brittleness, done by stripping the Programmer's GUI exemplars, collapsed GUI coverage from 1.00 to 0.27 while the CLI control held. Here the paper makes a power argument rather than a lag comparison: detecting a category with share s in the aggregate needs 1/s² as many episodes, 25× at 20% share (about 4 versus 104).

Attribution quality (V-D) is scored only on APIP runs: across fifteen cycles under the frozen table, fourteen attributed and all fourteen matched ground truth (eleven drift, two creep, one tool misuse), one abstained to the horizon (7% abstention), and one first-attempt abstention was retried correctly. The injected modes are structurally distinct, so no confusable pair was tested. The pre-registered tool-misuse cell gave the first live escalation: corrupted schema, tool errors 0.02→0.87, trigger at lag 0, tool_misuse at 0.61 on retry, Tier 1 failed, the window expired, the controller escalated to Tier 3, errors went to zero and stayed there (TTR 19, censored).

### Likely questions (10)

**Q1. Your core comparison is a single seed. Why should anyone believe the pattern?**  
`Statistician` · ●●● tough · 🔁 raised in review

> We agree the four-condition table is one seed, and we say so in the caption, the text and the limitations. That is why we pre-registered a replication of the two decisive arms on three further seeds and a second vendor. The direction held on every seed (APIP regressed less; undiagnosed timed out every time), though APIP's resolutions there were censored. We claim the pattern and the scoring argument, not an effect size.
>
> **Point to:** §V-A ¶3 (p. 4), §V-B ¶6 (p. 4), Table III (p. 4), §VI ¶1 (p. 5)

**Q2. Isn't the undiagnosed baseline a straw man? Its patch can't possibly cover clauses added later.**  
`Skeptic` · ●●● tough · 🔁 raised in review

> It is deliberately simple; it stands in for the ad hoc 'patch the prompt' habit, not for a strong competitor. We acknowledge the built-in part of its failure, but one re-breach is not built in: the second, at tick 20, came two ticks before the next clause arrived, on text the patch already carried. A stronger adaptive, diagnosis-based baseline is the comparison we most need next.
>
> **Point to:** §V-A ¶2 (p. 4), §V-B ¶4 (p. 4), §VI ¶1 (p. 5)

**Q3. APIP took 12 ticks versus the oracle's 2. Isn't APIP just slow?**  
`Practitioner` · ●●○ probing

> Ten of those twelve ticks are the configured re-attribution cadence, which we did not tune or sweep. Attribution was right on the first attempt at 0.65, so the gap is protocol overhead, not diagnostic difficulty. Shortening that cadence is a configuration choice.
>
> **Point to:** §V-B ¶3 (p. 4), Table II (p. 4)

**Q4. Explain the 'fourfold' TTR trap concretely.**  
`Researcher` · ●○○ warm-up

> Undiagnosed closed cycles at TTRs of 2, 4 and 2 ticks; APIP's single cycle took 12. On mean per-cycle TTR, undiagnosed looks about four times faster. But each fast close was a shallow patch that regressed, and the run ended in timeout, the same as doing nothing. A dashboard that ranks responders by TTR would pick the worst one.
>
> **Point to:** §V-B ¶5 (p. 4), Table II (p. 4)

**Q5. In the replication, detection never happened at tick 17 as pre-registered. Doesn't that undermine the result?**  
`Statistician` · ●●● tough

> It is a failed prediction and we report it as one. The pre-registration itself names a changed backbone as the reading of that outcome, and lags differed even between the two arms of one seed, which points to provider-side sampling rather than the seed. The durability comparison, which is the claim that matters, held in direction on every seed.
>
> **Point to:** §V-B ¶6 (p. 4)

**Q6. What does 'censored' mean in Table III, and why not count those as resolved?**  
`Statistician` · ●●○ probing

> A resolution needs ten observation ticks to count as durable. Those three resolutions came with fewer than ten ticks left before the horizon (one to eight), so we cannot say they held. Marking them censored keeps us from claiming durability we did not observe.
>
> **Point to:** Table III (p. 4), §V-B ¶6 (p. 4), §IV-E ¶1 (p. 3)

**Q7. All your failures are injected. How do you know APIP works on real drift?**  
`Skeptic` · ●●○ probing · 🔁 raised in review

> We don't yet, and the paper says the objection that injected drift mirrors its own schedule stands unanswered. Injection buys known ground truth, which is what lets us score attribution at all. Natural degradation is the most immediate next step; we specified CoffeeBench for it but could not run it within our compute budget.
>
> **Point to:** §VI ¶1 (p. 5), §VI ¶5 (p. 6)

**Q8. Attribution was 14/14. Isn't that suspiciously perfect?**  
`Skeptic` · ●●● tough · 🔁 raised in review

> It is 14/14 excluding one abstention, on modes that are structurally distinct, so the funnel was never asked to separate a confusable pair. We report the abstention rate (7%) and a retried abstention alongside accuracy because a stage that always answers can reach any accuracy. The stale-versus-corrupted tool schema pair is the obvious next test.
>
> **Point to:** §V-D ¶1 (p. 5), §V-D ¶2 (p. 5)

**Q9. In the tool-misuse cell, what did 'Tier 3' actually do? Did you fine-tune?**  
`Practitioner` · ●●● tough

> The paper says the controller escalated once to Tier 3, as Table I prescribes, and tool errors fell to zero on the next tick. It does not describe the Tier 3 mechanism used in the harness.
>
> **Point to:** §V-D ¶2 (p. 5), Table I (p. 2)
>
> ⚠ Prepare this one from the harness before the talk. An instant fix after a 'fine-tune' will draw a follow-up about what the Tier 3 intervention really was.

**Q10. The brittleness result is a power calculation, not an experiment. Why not show detection lag?**  
`Statistician` · ●●● tough

> Because the lag comparison depends on batch size and variance, while the power ratio does not: detecting a category with share s in the aggregate needs 1/s² times as many episodes, 25× at 20%. The absolute counts (about 4 versus 104 episodes) depend on a task-mix-dependent variance estimate, and the paper says so.
>
> **Point to:** §V-C ¶2 (p. 5)

<a id="vi"></a>

## §VI. Limitations and Open Problems

> **Covers:** §VI ¶1 (p. 5), §VI ¶2 (p. 5), §VI ¶3 (p. 5), §VI ¶4 (p. 6), §VI ¶5 (p. 6)  
> **Takeaway:** Small, injected-only evidence; judge error and serving precision matter; cost unmeasured; natural degradation, contract tooling and ownership are next.

### Brief

Section VI has five labeled paragraphs, and it is where the paper is most candid. Evidence base: the four-condition comparison is one seed on one schedule, the replication covers two arms on three more seeds and a second vendor, and attribution rests on fifteen cycles. The results show the protocol runs end to end and illustrate the durability argument; they do not establish effect sizes. All degradation is injected, so the objection that injected drift just mirrors its own schedule stands. The undiagnosed baseline is simple, and an adaptive, diagnosis-based responder is needed to judge APIP's practical margin (§VI ¶1).

Measurement: two contract metrics rely on an LLM judge. Independence from the backbone is enforced and claims are scored one at a time behind a recall-oriented pre-filter, but judge error is a bounded unknown. Susceptibility to stale-corpus drift also varies a lot across models: policy-fact statement rate ranged from 3.3% to 37.5% across the backbones tested. Thresholds therefore have to be calibrated per deployment, which is what the contract is for (§VI ¶2).

Reproducibility is the longest paragraph and the most likely source of pointed questions. Contract, mapping table and model names are pinned in every manifest, and the mapping table's SHA-256 prefix (efe349e92d04af62) is printed. The harness, artifacts and traces are not public. The hosted backbone was deprecated on 2026-09-03, one day after the reported cells ran, and its successor exhausted the step budget on every episode. The same weights from another vendor reproduced the drift at fp8 on every seed, while at 4-bit the agent stated no policy facts and no cycle opened, so serving precision is part of the pinned configuration. Two provenance notes are disclosed: one tick in seed 22's APIP arm scored one episode instead of five, and a controller horizon defect mislabeled resolved-but-still-observing cycles as timeout. Those were re-scored from stored snapshots with the controller's own exit rule, and the original labels are kept beside them (§VI ¶3).

Operational cost is not measured; it grows with fleet size, and large, fast-changing fleets will need lighter contract templates and tooling (§VI ¶4). Open problems: naturally occurring degradation first, with CoffeeBench specified but not run (a 90-day horizon that resists truncation and a replication cost about ten times the budget), which is also where the recalibrated exit becomes necessary. Further open problems are contract authoring across ML engineering, product and legal; attribution at scale, since step-level methods reach at most 36.2% on Who&When; and an ownership model to replace the manager–HR pairing a PIP assumes (§VI ¶5).

### Likely questions (10)

**Q1. Your harness isn't public. How can anyone reproduce this?**  
`Researcher` · ●●● tough

> Today they can't fully, and the paper says so. What we did is pin everything that can be pinned (contract, mapping table, model names, serving precision) and print the mapping-table hash so that any later release can be checked against this paper.
>
> **Point to:** §VI ¶3 (p. 5)
>
> ⚠ Know your answer on a future release before the talk. The camera-ready deliberately withdrew release claims, so do not promise a date on stage unless it has been approved.

**Q2. Your backbone was deprecated a day after the runs. What does that say about evaluating hosted agents at all?**  
`Researcher` · ●●○ probing

> It says a hosted model is not a pinnable dependency, which is itself an argument for APIP-style contracts and records. The successor model failed every episode on the step budget, and the same weights at 4-bit stated no policy facts, so even quantization changes whether the failure appears. We now treat serving precision as part of the pinned configuration.
>
> **Point to:** §VI ¶3 (p. 5)

**Q3. How expensive is running APIP across a fleet of hundreds of agents?**  
`Practitioner` · ●●○ probing · 🔁 raised in review

> We have not measured it, and we say so. The cost sits in writing contracts, running attribution and keeping per-cycle records, and it grows with fleet size. Large, fast-changing fleets will need lighter contract templates and tooling. The counter-argument is the drift cell, where the cheap responder spent four patch cycles and ended no better than doing nothing.
>
> **Point to:** §VI ¶4 (p. 6), §V-B ¶4 (p. 4)

**Q4. How much do you trust the LLM judge? Did you validate it against humans?**  
`Statistician` · ●●● tough

> We enforce judge/backbone independence by construction and score one atomic claim at a time behind a recall-oriented pre-filter, and we call judge error a bounded unknown. The paper does not report a human agreement study.
>
> **Point to:** §VI ¶2 (p. 5)
>
> ⚠ If you have any spot-check numbers from the harness, bring them; the paper has none.

**Q5. You disclose a horizon defect and re-scored labels. How do we know the re-scoring wasn't favorable?**  
`Skeptic` · ●●● tough

> The re-scoring used the controller's own exit rule on stored snapshots, through a script that reproduces every live-recorded resolution, and the original labels are kept beside the re-scored ones. The re-scored cycles are also the ones we mark censored, not durable, so the correction does not upgrade any of them to a durable success.
>
> **Point to:** §VI ¶3 (p. 5), Table III (p. 4)

**Q6. Why not run CoffeeBench, or some real production logs?**  
`Researcher` · ●●○ probing · 🔁 raised in review

> CoffeeBench's 90-day horizon cannot be truncated without breaking comparability, and one replication exceeded our compute budget by an order of magnitude. Real production data would lack ground truth for scoring attribution. Natural degradation is the first item on our list, and it is where the recalibrated exit gets tested.
>
> **Point to:** §VI ¶5 (p. 6)

**Q7. Policy-fact statement rate from 3.3% to 37.5%: what does that mean for deployment?**  
`Practitioner` · ●●○ probing

> Models differ by an order of magnitude in how often they state policy facts at all, so the same stale corpus produces very different visible drift. A fixed threshold would be wrong for most models, so each deployment has to calibrate its own envelope, which is what the contract and calibration window are for.
>
> **Point to:** §VI ¶2 (p. 5), §IV-A ¶2 (p. 2)

**Q8. Who owns an APIP in an organization?**  
`Governance` · ●●○ probing

> That is an open problem we name directly: a human PIP works because a manager and HR own it jointly, and AI deployments have no such pairing. Without an ownership model, adoption will stall. Contract authoring likewise needs ML engineering, product and legal to agree up front.
>
> **Point to:** §VI ¶5 (p. 6)

**Q9. An open-source package (dedrift) already combines Benjamini–Hochberg with an effect-size gate for agent drift. And why not anytime-valid e-processes?**  
`Statistician` · ●●● tough · 🆕 related work since submission

> Agreed that the pieces exist. dedrift uses a fixed effect threshold with no subgroups. Our combination is a kσ gate from the calibration window, BH across metric × subgroup tests, and per-group power floors. On e-processes: BH controls the false discovery rate across many tests at one decision point, while e-processes control error under continuous monitoring. They are complementary, and e-BH combines the two. Moving the trigger to an anytime-valid design is a reasonable next step.
>
> **Point to:** §IV-A ¶2 (p. 2), §V-C ¶2 (p. 5)
>
> ⚠ dedrift dates from Aug 2026. Related e-process work includes arXiv 2606.15474 and Agent Behavioral Contracts II (2608.12895).

**Q10. Hashing frozen decision rules is standard practice now. Why present it as a feature?**  
`Researcher` · ●●○ probing · 🆕 related work since submission

> We follow that practice rather than invent it. The point in APIP is where the hash lives: in every per-cycle governance record, so an auditor can link each remediation decision to the exact rules in force. A commit timestamp in our own repo is asserted by us, not attested by a third party, and we would say so.
>
> **Point to:** §IV-F ¶1 (p. 3), §VI ¶3 (p. 5)

<a id="vii"></a>

## §VII. Conclusion

> **Covers:** §VII ¶1 (p. 6)  
> **Takeaway:** Score remediation by durable exit against the contract, not by intervention completion or speed.

### Brief

The conclusion is one paragraph and restates the argument in its tightest form. APIP treats post-deployment remediation as a governed lifecycle (trigger, cause attribution, tiered intervention, bounded window, exit evaluation) and scores exit against the contract envelope rather than the intervention log. That one design choice is what lets the protocol catch an intervention that was done but incomplete, as in the partial-refresh pilot (§V-B ¶3).

It then states the audit property. The harness pins model names and, where available, serving precision, and hashes the frozen mapping table into every run manifest, so an auditor with access to the runs can check that the analysis was not fitted afterward. Note the careful wording, 'with access to the runs'; it matches the reproducibility paragraph's admission that the harness is not public (§VI ¶3).

The empirical headline is repeated with its caveat attached. In the primary drift cell the undiagnosed responder patched four times, regressed three times and finished no better than no action while scoring higher on per-cycle TTR. The evidence is one seed for the four-condition comparison and three more seeds for two of its arms, but it shows how a scorecard that rewards speed without durability can prefer the wrong responder.

The closing sentence names the next step, testing against stronger baselines and naturally occurring degradation. Use the same order to close the talk: problem, protocol, the TTR trap, honest scope, next step.

### Likely questions (9)

**Q1. If I take one thing back to my team, what should it be?**  
`Practitioner` · ●○○ warm-up

> Stop scoring fixes by time-to-resolution alone. Score them by whether the agent stays back inside its contract envelope over an observation window. In our drift cell the fastest responder was the worst one.
>
> **Point to:** §VII ¶1 (p. 6), §V-B ¶5 (p. 4)

**Q2. Can I adopt part of APIP without the whole lifecycle?**  
`Practitioner` · ●●○ probing

> Yes. The two pieces with the most value on their own are the exit rule (resolved only after an observation window, with regressed as a named outcome) and the two-gate trigger, which stops cycles opening on noise. Attribution before intervention is the next one to add.
>
> **Point to:** §IV-E ¶1 (p. 3), §IV-A ¶2 (p. 2), §IV-B ¶1 (p. 2)
>
> ⚠ A practical recommendation, not a claim the paper makes.

**Q3. What would change your mind about the durability argument?**  
`Skeptic` · ●●● tough

> An adaptive, diagnosis-based baseline that matches APIP's durability at lower cost, or naturally occurring degradation where durable exit and TTR agree. Either would weaken the claim that the scoring rule, rather than the specific protocol, is what matters.
>
> **Point to:** §VI ¶1 (p. 5), §VII ¶1 (p. 6)

**Q4. What are you doing next?**  
`Researcher` · ●○○ warm-up

> Stronger baselines (an adaptive, diagnosis-based responder), naturally occurring degradation, a confusable failure-mode pair such as stale versus corrupted tool schemas, and tooling for contract authoring.
>
> **Point to:** §VII ¶1 (p. 6), §VI ¶5 (p. 6), §V-D ¶2 (p. 5)

**Q5. Does APIP require humans in the loop, or could an agent run its own APIP?**  
`Researcher` · ●●● tough

> As designed, operators impose and implement the plan, because an agent cannot self-direct improvement, and the contract includes human review points. Automating parts of it, as the controller does in the experiments, is possible, but the governance record is meant for people.
>
> **Point to:** §II-B ¶1 (p. 2), §IV-A ¶1 (p. 2)

**Q6. A practitioner runbook (Converra) already says an incident is resolved only when it stops recurring, with states like Verified and Regressed. Isn't your scoring point already known?**  
`Skeptic` · ●●● tough · 🆕 related work since submission

> It's good to see practitioners reaching the same idea independently. The runbook counts a fix as verified after 15 conversations with no recurrence. What it doesn't do is compare strategies or show that time-to-resolution ranks them wrongly. Our contribution is the demonstration: the patcher that looked four times faster regressed three times and finished no better than no action. The general warning that mean time-to-recovery misleads is older still, from site reliability engineering.
>
> **Point to:** §V-B ¶5 (p. 4), §IV-E ¶1 (p. 3), Table II (p. 4)
>
> ⚠ Converra blog, 2026-10-14. Older context: Courtney Nash's VOID report on MTTR.

**Q7. Salesforce already said fixing an agent 'plays out like a performance improvement plan.' Is the HR framing yours?**  
`Governance` · ●●○ probing · 🆕 related work since submission

> The metaphor is in the air, and Salesforce used it in marketing in April 2026. We don't claim the metaphor. We claim the operational structure behind it: a contract, a statistically gated trigger, diagnosis before the fix, a bounded window, and scored exits. Gartner's prediction that 40% of enterprises will demote or decommission agents by 2027 suggests 'retired' is a real outcome teams will need to record.
>
> **Point to:** §II-B ¶1 (p. 2), §IV-E ¶1 (p. 3)

**Q8. Honestly, what is novel here? Each piece seems to exist somewhere.**  
`Skeptic` · ●●● tough · 🆕 related work since submission

> Each piece has precedent, and we say so. Two things are new. First, the governed whole: contract, trigger, attribution that selects a fix tier, window and scored exit, with an auditable record. A December 2026 survey of 55 attribution papers still treats the link from failure category to fix as open. Second, the demonstration that scoring by speed picks the wrong responder.
>
> **Point to:** §I ¶4 (p. 1), §I ¶5 (p. 1), §V-B ¶5 (p. 4)
>
> ⚠ Survey: Wang et al., arXiv 2612.05702 (2026-12-03).

**Q9. Won't vendors just add a 'fix verified' timer next quarter and make this moot?**  
`Practitioner` · ●●○ probing · 🆕 related work since submission

> I hope they do. That would mean the scoring argument won. A timer alone is not the whole protocol, though: you still need a contract to measure against, a false-alarm-controlled trigger, attribution before the fix, and outcomes such as recalibrated that keep re-baselining from counting as success. The paper's job is to argue that these belong in the standard.
>
> **Point to:** §IV-E ¶1 (p. 3), §IV-A ¶2 (p. 2), §VII ¶1 (p. 6)

<a id="front"></a>

## Title, Abstract, and AI Declaration (front and back matter)

> **Covers:** Abstract (p. 1), AI Declaration (p. 6)  
> **Takeaway:** The abstract is the talk in miniature; the AI declaration will draw questions at an agentic-AI conference.

### Brief

The title, 'Your Agent is Underperforming: The Case for Agent Performance Improvement Plans', is meant to provoke and to signal the HR analogy right away. Be ready for a light joke about it in the first question.

The abstract compresses the whole paper into one paragraph: the gap (no standard response to post-deployment degradation), the proposal (APIP and its five components), the evaluation (τ²-bench and ChatDev with injected failures), the headline (only APIP and the oracle exited durably in the primary drift cell; undiagnosed patched four times, regressed three times and timed out while looking better on TTR), the replication (three seeds and a second vendor; APIP regressed less on every seed and ended resolved, late, on two of three), attribution (14 of 15 cycles attributed, all correct), the first live escalation, and the conclusion to score by durable return to contract.

The AI declaration says the framework originated with the authors and was developed in dialogue with Claude, which was also used for editing and drafting, for condensing a longer manuscript, for developing the simulation testbed that produced the results, and for assembling Table II. The authors reviewed and revised everything and take full responsibility; no AI system generated references. At a conference on agentic AI, expect a question on how far the testbed itself was AI-built.

### Likely questions (5)

**Q1. Your AI declaration says Claude developed the simulation testbed. How do you know the harness is correct?**  
`Skeptic` · ●●● tough

> The authors reviewed and revised all of it and take responsibility. Concretely, the harness has tests, including one that enforces the APIP condition never branches on injected ground truth, ground truth is quarantined from the controller, and the re-scoring script reproduces every live-recorded resolution.
>
> **Point to:** AI Declaration (p. 6), §V-A ¶2 (p. 4), §VI ¶3 (p. 5)
>
> ⚠ Have one or two concrete examples of how you checked the harness, beyond what is in the paper.

**Q2. Can you give the one-sentence version of the paper?**  
`Researcher` · ●○○ warm-up

> When an agent degrades in production, run a contract-governed plan with diagnosis, a tiered fix and a bounded window, and score it by whether the agent stays fixed, because the fastest fix in our drift experiment was the worst one.
>
> **Point to:** Abstract (p. 1), §VII ¶1 (p. 6)

**Q3. Is 'Your Agent is Underperforming' meant seriously?**  
`Practitioner` · ●○○ warm-up

> Half seriously. Agents do underperform after deployment, and the HR plan is a structure most organizations already understand. The paper keeps the structure and drops the punitive part.
>
> **Point to:** §II-B ¶1 (p. 2)

**Q4. The abstract says the evidence is small. Why present it as a full paper?**  
`Skeptic` · ●●○ probing · 🔁 raised in review

> The contribution is the protocol and the scoring rule, shown running end to end in two live environments with a pre-registered replication. The evidence illustrates the durability argument; it is not meant to establish effect sizes, and the paper says so in the abstract, Section VI and the conclusion.
>
> **Point to:** Abstract (p. 1), §VI ¶1 (p. 5)

**Q5. Did any AI write the references?**  
`Governance` · ●○○ warm-up · 🔁 raised in review

> No. The declaration says no AI system generated references. Several are 2026 arXiv preprints, which a reviewer asked us to double-check before camera-ready.
>
> **Point to:** AI Declaration (p. 6)
>
> ⚠ Confirm you re-checked the 2026 arXiv references (refs 10, 11, 12, 17, 20) before the talk.

