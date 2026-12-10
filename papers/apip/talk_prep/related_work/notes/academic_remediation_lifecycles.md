# Recent academic work on structured post-deployment remediation of LLM agents (Sept–Dec 2026)

Scope note: searched arXiv via web search (6 searches) and opened 11 arXiv abstract pages on 2026-12-10. Items marked **[verified]** had their arXiv abstract page opened and title, authors and date read there. Items marked **[search-only]** turned up in search results with an arXiv URL, but their abstract pages were not opened, so their dates and content claims are unconfirmed. Closeness is rated against the APIP idea: (a) contract/SLO triggers with effect-size gate + BH correction, (b) window-level attribution into remediation categories that select a tier, (c) tiered prompt → retrieval/tool → fine-tune/replace escalation, (d) bounded window with formal exit states, (e) durable-recovery scoring.

**Bottom line:** I found no Sept–Dec 2026 paper that combines (a) through (e). No paper I opened uses BH/FDR-controlled triggers against a deployment-time contract, tiered escalation with formal exit states, or durability (no re-breach) scoring. The closest items are MeshHeal for lifecycle shape and the gray-failure framing, Agentic Behavior Engineering for the deployment contract and routing findings to the asset that must change, and the repair-evaluation papers (Repair or Resample?, Repairs for Whom?, AgentFaultBench), which show that apparent fixes are often illusory.

## Which recent papers propose end-to-end detect→diagnose→repair→verify loops for deployed agents?

### Takeaway
One Sept–Dec 2026 paper has a real lifecycle for *degraded deployed agents*: MeshHeal, a slow-timescale layer that detects persistent degradation, excludes the agent, and reintegrates it via recovery probes. Its scope is peer-review-based routing in a decentralized mesh, not tiered remediation. The other "self-healing" papers are either earlier in 2026 or apply LLM agents to heal *other* systems.

### Cited Findings
- **MeshHeal: Two-Timescale Self-Healing for Gray Failures in Decentralized LLM Agent Networks.** Keru Chen, Sen Lin, Yingbin Liang, Nathaniel D. Bastian, Shaofeng Zou. arXiv:2609.29015, submitted 2026-09-24. [verified] It targets "gray failures", where an agent stays responsive but its output quality declines. A fast layer escalates low-scoring outputs from a single reviewer to committee deliberation. A slow layer detects persistent degradation relative to peers, removes degraded agents from routing, and reintegrates recovered agents through recovery probes. On BBH/MATH/MMLU-Pro it reports 0.839 degraded-phase accuracy at 51k tokens/task, against 0.807 at 115k for the Symphony baseline. **Closeness: partial.** It covers (a)-like detection, an exclusion/reintegration life cycle similar to (d)'s retired/resolved states, and the multi-agent mesh-disruption category. It has no deployment-time contract, no multiple-testing control, no intervention tiers, and no durability scoring. — [arXiv](https://arxiv.org/abs/2609.29015)
- **Agentic Behavior Engineering: A Design-by-Contract Methodology for Specifying, Verifying, and Governing Enterprise AI Agents.** Yang Song. arXiv:2611.05454 (cs.SE), submitted 2026-11-03. [verified] It treats a version-controlled, specification-only *behavior contract* with stable rule IDs as the engineering artifact. A scenario library, tests, runtime policies and telemetry all point back to the contract. Releases are gated on per-scenario pass^k, and production runs are classified against the contract "so each finding routes to the asset that needs to change." The abstract does not mention SLOs, error budgets, statistical tests, drift, or remediation. A search snippet claimed it tracks "behavioral SLOs" and error budgets, but the abstract page does not confirm this. **Closeness: partial.** It is the strongest match for the contract written at deployment and for routing findings to the asset that must change, a loose analogue of attribution selecting a tier. It has no statistical false-alarm control, no bounded window, no exit states, and no durability scoring. — [arXiv](https://arxiv.org/abs/2611.05454)
- **AegisFlow: A Multi-Agent Agentic AI Framework for Autonomous Remediation and Self-Healing in Fragile Data Ecosystems.** Muhammad Bilal Awan, Zubair Hussain, Abdul Shahid. arXiv:2610.06971, submitted 2026-10-03. [verified] A Watchdog agent collects telemetry, and an LLM Repair agent writes, tests and deploys patches through "Parallel Shadow Patching" in replica environments, using a MAPE-K loop. It reports mean repair time falling from about 170 min to 3.2 min with a 92% patch success rate across five failure scenarios. **Closeness: adjacent.** The thing being healed is a *data pipeline*, not the agent. It uses time-to-repair as its metric, the opposite of the durability scoring in (e). — [arXiv](https://arxiv.org/abs/2610.06971)
- **Software Engineering for LLM-Based Agents: A Lifecycle-Oriented Survey.** Yifei Ge, Yalin Feng, Weisong Sun, Junjie Shi, Zhenpeng Chen, Chunrong Fang, Zhihong Zhao, Zhenyu Chen, Yang Liu, Zhi Jin. arXiv:2611.23260. [verified, with a date anomaly: the fetched page gave v1 as 2026-10-03, which does not fit a 2611 ID, so treat the exact date as uncertain] It surveys 355 papers across five lifecycle stages, including "maintenance and evolution", and notes that changes to prompts, models or interfaces can alter previously accepted behavior. A search snippet said it describes automated repair as future work, but the abstract page did not confirm this. **Closeness: adjacent.** It is useful as a citation showing that maintenance-stage work is thin. — [arXiv](https://arxiv.org/abs/2611.23260)
- **Earlier 2026, close in shape [search-only].** These were not opened, so their dates and content come only from search snippets:
  - *Self-Healing Agentic Orchestrators for Reliable Tool-Augmented LLM Systems*, arXiv:2606.01416 (about May/June 2026). Snippet: a runtime monitor→detect→diagnose→recover→verify loop that treats reliability as a bounded control problem. — [arXiv](https://arxiv.org/html/2606.01416v1)
  - *A Self-Healing Framework for Reliable LLM-Based Autonomous Agents*, arXiv:2605.06737 (May 2026). Snippet: replanning and corrective prompting. — [arXiv](https://arxiv.org/abs/2605.06737)
  - *Agent System Operations: Categorization, Challenges, and Future Directions*, arXiv:2606.01581. Snippet: a four-stage AgentOps lifecycle of detection, localization, root cause, and recovery via checkpoint rollback. — [arXiv](https://arxiv.org/html/2606.01581)
  - *AgentTether*, arXiv:2607.06273. Snippet: graph-guided diagnosis that injects repair guidance into the next run. — [arXiv](https://arxiv.org/pdf/2607.06273)
  - *Real-Time Detection and Repair of LLM Agent Failures*, arXiv:2608.02464 (Aug). Snippet: rolls back flagged episodes and re-runs them under repair policies, with a resampling control. — [arXiv](https://arxiv.org/pdf/2608.02464)
  - *EvoUndo: Recoverability-Constrained Self-Evolution for LLM Agent Harnesses*, arXiv:2608.28363 (Aug). Title only. — [arXiv](https://arxiv.org/pdf/2608.28363)
- **Contract/drift monitoring, earlier 2026 [search-only]:**
  - *Agent Behavioral Contracts*, arXiv:2602.22302 (Feb 2026). Snippet: a probabilistic compliance notion and a drift bound, where recovery rate above the drift rate keeps drift bounded. — [arXiv](https://arxiv.org/html/2602.22302v1)
  - *Skill Drift Is Contract Violation: Proactive Maintenance for LLM Agent Skill Libraries* (SkillGuard), arXiv:2605.10990 (May 2026). Snippet: reports drift only when it matches an operational contract, with zero false alarms on 599 negative controls. Of everything found, this is the closest to the false-alarm-control element (a), but it is a single benchmark and has no BH correction. — [arXiv](https://arxiv.org/html/2605.10990)

### Inferences
- The "self-healing agent" literature mostly does *within-episode* recovery: replan, retry, roll back a step. APIP does *across-window* remediation of a deployed agent's standing behavior. MeshHeal's slow timescale is the only verified Sept–Dec work at that granularity.
- No verified paper defines formal exit states such as resolved, regressed, timeout, recalibrated or retired. MeshHeal's exclude/reintegrate is the nearest analogue.

### Gaps
- I did not fully search OpenReview (ICLR 2027 submissions), the NeurIPS 2026 workshop proceedings, or the ACL Anthology. Coverage is web search over arXiv only.
- I did not read any full texts, so contract or SLO detail beyond the abstracts is unconfirmed, including Agentic Behavior Engineering's possible SLOs and error budgets.

## Which recent papers go from failure attribution/taxonomies to choosing a fix or intervention level?

### Takeaway
Failure-attribution work kept growing in Sept–Dec 2026, but it still stops at locating the faulty agent or step. The December survey that bridges attribution and enhancement does not, in its abstract, map attribution categories to intervention tiers. Nothing verified selects a remediation *tier* from an attribution category.

### Cited Findings
- **A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement.** Junjie Wang, Yawen Wang, Mengzhuo Chen, Xiaofei Xie, Chunyang Chen, Fangwen Mu, Zhe Liu, Qing Wang. arXiv:2612.05702, submitted 2026-12-03. [verified] It reviews 55 papers from early 2025 to April 2026 along five dimensions: failure taxonomy, attribution, system enhancement, monitoring tools, and datasets. It notes that "step-level attribution accuracy remains limited" and proposes fault localization and program repair as the bridge to improvement. The abstract does not give a category→intervention mapping. **Closeness: partial/adjacent.** It is the best survey to cite for the claim that the attribution→fix link is still open. — [arXiv](https://arxiv.org/abs/2612.05702)
- **Repair or Resample? Rethinking Failure Debugging in LLM Multi-Agent Systems.** Zhongwen Luan, Xiaoyu Zhang, Ming Hu, Yue Yang, Jiongchi Yu, Xiaohong Chen. arXiv:2608.25920, v1 2026-08-26 (late August, just outside the window). [verified] SymTrace logs execution and sets intervention points, so replay regenerates only the steps after an intervention. The authors also release SymFail, 536 human-annotated failure trajectories. Unguided reruns reproduced failures 67.97% of the time and repaired them only 6.90% of the time. Symptom-driven intervention repaired 20.15%, which they report as +191.89% over the prior SOTA. **Closeness: partial.** It links diagnosed symptoms to targeted interventions and argues that apparent fixes from reruns reflect sampling luck. That supports APIP's case for verifying against a control. It works per trajectory, not per deployment window, and has no tiers. — [arXiv](https://arxiv.org/abs/2608.25920)
- **Attribution-only methods, Sept–Dec 2026 [search-only, not opened]:**
  - *CoLFA: Collaboration-Guided Lightweight Failure Attribution for LLM-Based MAS*, arXiv:2611.14980. — [arXiv](https://arxiv.org/pdf/2611.14980)
  - *Can Failed Trajectories Reveal Where Agents Go Wrong? Agentic Failure Attribution Without Step-Level Labels*, arXiv:2610.13105. — [arXiv](https://arxiv.org/pdf/2610.13105)
  - Late August items: *Adaptive Influence Graphs for Failure Attribution in MAS*, arXiv:2608.24361 ([arXiv](https://arxiv.org/pdf/2608.24361)), and *Cascade Failure Attribution for MAS*, arXiv:2608.29646 ([arXiv](https://arxiv.org/pdf/2608.29646)).
  - All of these are **adjacent**. From their titles and snippets they are about attribution accuracy and cost, not remediation choice.
- **Do Tool Calls Execute as Intended? Measuring and Repairing Intent-Execution Correspondence in LLM Agents**, arXiv:2610.04375. [search-only] This bears on the tool-misuse category. — [arXiv](https://arxiv.org/pdf/2610.04375)

### Inferences
- APIP's step (b), window-level attribution into remediation-oriented categories that selects a tier, appears to be unclaimed. Existing taxonomies are diagnostic in the style of MAST: they describe where a failure happened, not which fix it calls for.

### Gaps
- I did not open CoLFA or 2610.13105 to check whether either recommends fixes.

## Which papers handle knowledge/policy drift in RAG agents with corpus refresh vs prompt patch comparisons?

### Takeaway
No verified paper compares corpus refresh with prompt patching head-to-head as a remediation for a drifted RAG agent. ChurnBench (Sept 2026) is the closest: it studies refresh scheduling against staleness in agentic systems, but it does not compare refresh with prompt-level fixes.

### Cited Findings
- **ChurnBench: A Drift-Aware Benchmark Demonstrating That Refresh Scheduling, Not Cache Age, Governs Staleness in Agentic AI.** Vivek Kumar Singh, Preeti Priyam, Gautam Bhowmick. arXiv:2609.11515, v1 2026-09-10, v2 2026-09-20. [verified] It simulates a four-source enterprise data environment as an evolving timeline and derives gold answers from a change log, which separates staleness errors from reasoning errors. Under scheduled refresh, cache age does not predict staleness. Removing tiered refresh substantially increases errors at 28 days. **Closeness: partial** for the knowledge-drift category and the retrieval/context tier. There is no prompt-patch arm and no remediation lifecycle. — [arXiv](https://arxiv.org/abs/2609.11515)
- Practitioner sources only (not academic): one blog says "if the model lacks facts, use retrieval; if it knows the facts but behaves wrong, fine-tune", with prompting as the first, cheapest step. This matches APIP's tiering logic, but it is informal. — [haal-lab blog](https://haal-lab.solutions/en/blog/fine-tuning-vs-rag-2026)

### Inferences
- APIP's corpus-refresh vs prompt-patch result for knowledge drift does not appear to have an academic precedent in this period.

### Gaps
- I did not search ACL Anthology / EMNLP 2026 findings for RAG temporal-drift remediation papers.

## Did anyone report that fast fixes regress, or measure recovery durability / regression after repair for agents?

### Takeaway
Several Sept–Dec 2026 papers report that repairs which *look* successful often are not real. Causes they identify include rerun luck, evaluator–executor mismatch, residual bypasses, and advice no better than a neutral control. None measures *durability over a post-fix observation window* (no re-breach). That durability metric remains APIP-specific.

### Cited Findings
- **Repairs for Whom? Evaluator-Executor Mismatch in Selecting Repairs for Failed LLM Agents.** Yijun Liao, Fanwei Liang. arXiv:2610.38610, v1 2026-10-28, v2 2026-11-12. [verified] Repair evaluators that are not the deployed agent pick worse repairs:
  - Greedy replay loses about 0.08–0.13 expected success gain on ALFWorld and 0.06–0.13 net reward on WebShop.
  - Using 14B rollouts to choose repairs for a 7B agent loses 0.25 on ALFWorld.
  - The agent's own fine-tuned successor is worst, losing 0.55–0.60.

  The authors recommend verifying with the actual executor and recording the executor version. **Closeness: partial.** This is directly relevant to the replace/fine-tune tier: a replaced or fine-tuned agent invalidates earlier repair evidence. It supports APIP's recalibrated exit state and its re-verification. — [arXiv](https://arxiv.org/abs/2610.38610)
- **From Approval to Execution: Reconstruction-Aware Repair Analysis for LLM-Agent Software.** Junchi Zhu, Zhenguang Liu, Shaojing Fan, Jianhai Chen, Qinming He. arXiv:2609.26529, submitted 2026-09-22. [verified] A repair can look complete while leaving an authorization bypass, because the executed action is reconstructed after approval. With APAS-Finder, five repairs blocked all 60 out-of-scope effects, but three mechanism contrasts still exposed residual effects. **Closeness: adjacent.** It is a security-repair counterpart to "the fix appeared to work but did not hold". — [arXiv](https://arxiv.org/abs/2609.26529v1)
- **AgentFaultBench: State-Verified Evaluation of Tool-Fault Recovery.** Sachin Gupta. arXiv:2611.20711, submitted 2026-11-16. [verified] LangGraph and CrewAI agents faced injected tool faults in an isolated GitLab environment, with outcomes checked against the resulting state. Over 1,944 planned runs, recovery advice changed success only slightly compared with a neutral reminder, and some comparisons were inconclusive. A revised policy helped GPT-4o mini but not the other models. A separate 624-run study found guided feedback beat neutral feedback. The authors conclude that recovery advice must be tested against explicit controls. **Closeness: partial** for the tool-misuse category and APIP's insistence on controlled verification. It does not measure durability. — [arXiv](https://arxiv.org/abs/2611.20711)
- **Repair or Resample?** (arXiv:2608.25920, Aug 2026, above): unguided reruns repair only 6.90% of failures, so apparent fixes are largely sampling noise. — [arXiv](https://arxiv.org/abs/2608.25920)
- **Earlier 2026 [search-only]:** *From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws* (HarnessFix), arXiv:2606.06324 (June 2026). Snippet: it accepts harness patches only after regression validation, because a fix to one failure can introduce regressions elsewhere. This is the closest earlier-2026 statement that fixes regress. — [arXiv](https://arxiv.org/html/2606.06324v1)
- **[search-only]** *If It's Not Buggy, Don't Fix It: On the Dynamics of Iterative Bug-fixing with LLMs*, arXiv:2609.10123. The title suggests that iterative LLM fixes introduce regressions, but it concerns code repair, not deployed agents, and was not opened. — [arXiv](https://arxiv.org/pdf/2609.10123)

### Inferences
- The literature in this window supports APIP's claim that you must verify against a control or the actual executor. It does not anticipate APIP's specific finding that *fast* fixes regress over a later observation window, or its scoring of durable recovery instead of time-to-resolution. AegisFlow, by contrast, uses time-to-repair as its headline metric, which shows the time-based scoring convention APIP argues against.

### Gaps
- I did not open HarnessFix or 2609.10123, so their regression-rate numbers are unconfirmed.

## Any paper using the phrase "performance improvement plan" for AI agents, or Kirkpatrick's four levels for evaluating agent interventions?

### Takeaway
I found nothing academic. No search surfaced "performance improvement plan" applied to AI agents. The only Kirkpatrick-for-agents mapping found is a single practitioner blog.

### Cited Findings
- The agenttrainer.eu blog maps Kirkpatrick's levels to agents: Reaction to user satisfaction, Learning to rubric-score gains, Behavior to production performance, and Results to organizational impact. It is not peer-reviewed. — [agenttrainer.eu](https://agenttrainer.eu/blog/rubrics-based-evaluation/)
- Kirkpatrick Partners' canonical definitions are Reaction, Learning, Behavior and Results, and they describe the levels as linked but not linear. EBSCO instead calls the model sequential, so the two sources conflict on this point. — [Kirkpatrick Partners](https://www.kirkpatrickpartners.com/the-kirkpatrick-model/); contradicted by [EBSCO](https://www.ebsco.com/research-starters/education/kirkpatrick-model-evaluation-model/)

### Inferences
- APIP's HR-style framing ("performance improvement plan") appears to be novel in the academic agent literature, as far as this search could tell.

### Gaps
- I ran only one search for this question. Exact-phrase searches on Google Scholar and Semantic Scholar were not done.
