# APIP_6page.tex internal notes

Moved out of the .tex header on 2026-11-01 (collaborator fix S8: the source may be posted publicly).

=====================================================================
 Your Agent is Underperforming: The Case for Agent Performance
 Improvement Plans  ---  IEEE ICA 2026, paper #238 (accepted)
 CAMERA-READY revision, due 2026-11-01. Branch: devel-apip-camera-ready.

 Lineage: the submitted version is commit bf572bd (2026-09-15); its PDF is
 papers/apip/submissions/ICA2026_paper_238_submitted.pdf. On 2026-10-26 the
 text was replaced wholesale by the collaborator's post-review rewrite
 (papers/apip/drafts/apip_paper_6pp_collab_2026-10-25.tex), which answers
 the three reviews in papers/apip/reviews/ (gitignored): single-seed caveats
 throughout, claims toned down, the mesh section removed, Fig. 1 added,
 Reviewer 1's operational-cost point and Reviewer 2's baseline point added
 to Limitations. 2026-10-27: the pre-registered replication (apip_simulations
 results/tau2-repl-20261025, OpenRouter fp8, seeds 21-23 + bridge + tool-misuse)
 is written into Sec. V-A/B/D (Table III) and Limitations.

 Fig. 1 is the collaborator's figure. Editable source:
 papers/apip/figures/fig1_apip_lifecycle.svg (1800x545, received
 2026-10-26 as apip_lifecycle.svg); typeset from the PDF export beside it,
 copied next to this file. If the SVG changes, re-export WITHOUT the
 "Figure 1: ..." label drawn inside the image -- LaTeX supplies the caption.
 It is 3.3:1, so it is placed as a two-column figure* at \textwidth.

 DO NOT RE-ADD / DO NOT UNHEDGE (carried over from the submission; each
 fixes a defect a reviewer would otherwise find):
  - Tool misuse routes to Tier 1 escalating to Tier 3 at BOTH sites (Table I
    and Sec. III). Never Tier 2 / "tool-context" (critique D12).
  - Sec. V-B's seed disclosure ("manifested in two of three seeds") reports a
    seed that produced no degradation. It ships inside the released artifact,
    so omitting it is a discovery risk (C5).
  - Limitations reports BOTH serving configurations of the vendor change:
    drift reproduces at 8-bit but the durable exit does not; nothing
    manifests at 4-bit (C6). "names are pinned", not "versions" (D11).
  - Sec. V-B's tick-20 sentence is the rebuttal to the by-construction
    objection; the re-breach is off-ladder and that is the whole point (C1).
  - Durable exit is defined by PROTOCOL PARAMETERS in Sec. IV-E (two
    consecutive in-envelope ticks, then a ten-tick observation window), never
    by observed tick counts (M11). \emph{Regressed} = "an envelope restored
    and then breached again" (the scored criterion).
  - Sec. II-A says MAST "failure clusters", NOT "14 failure-mode labels".
  - Sec. III's opening carries the M9 precedence rule (classify by actionable
    causal locus, not surface symptom; abstain when unresolved).
  - Mesh disruption is OUT as a result (Reviewer 2 #6, Reviewer 3). It
    survives only as the fifth taxonomy row, marked future work. Do not
    restore the null result to abstract, contributions, or conclusion.
  - Adversarial subversion is OUT entirely, with its references.

 PAGE STATE: the collaborator's PDF of this text ran to 7 pages. Check the
 ICA camera-ready page limit before trimming or paying for extra pages.
=====================================================================

\documentclass[conference]{IEEEtran}
\IEEEoverridecommandlockouts
