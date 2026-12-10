#!/usr/bin/env python3
"""Render the ICA 2026 talk-prep folder for the APIP paper.

Reads papers/apip/talk_prep/data/{paragraphs,sections,numbers}.json and writes,
into papers/apip/talk_prep/:

  README.md                          index, source pin, ID scheme
  01_paragraph_digest.md             two-sentence summary of every paragraph
  02_section_briefs_and_questions.md section briefs + likely questions
  03_numbers_cheatsheet.md           every number worth memorizing
  study_guide.html                   self-contained interactive version

Usage:  python3 scripts/papers/apip/build_talk_prep.py
"""
from __future__ import annotations

import hashlib
import html
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PREP = ROOT / "papers/apip/talk_prep"
DATA = PREP / "data"
TEX = ROOT / "papers/apip/latex/APIP_6page.tex"
PDF = ROOT / "papers/apip/submissions/ICA2026_paper_238_camera_ready.pdf"

SUBSECTIONS = {
    "II-A": "Agent Evaluation and the Deployment Gap",
    "II-B": "The PIP and Kirkpatrick's Four-Level Model",
    "II-C": "AI Governance and Documentation Requirements",
    "IV-A": "Phase 1: Trigger",
    "IV-B": "Phase 2: Cause Attribution",
    "IV-C": "Phase 3: Intervention Planning and the Tier Model",
    "IV-D": "Phase 4: Remediation Window and Check-In Cadence",
    "IV-E": "Phase 5: Exit Evaluation",
    "IV-F": "The APIP Record as a Declarative Schema",
    "V-A": "Shared Harness and Experimental Design",
    "V-B": "τ²-bench: Behavioral Drift with Deterministic Ground Truth",
    "V-C": "ChatDev: Alignment Creep and Input Brittleness",
    "V-D": "Attribution Quality Across All Cells",
}
WHO_HINT = {
    "Skeptic": "challenges the evidence or the framing",
    "Statistician": "probes seeds, thresholds, power, pre-registration",
    "Practitioner": "wants to run this in production",
    "Researcher": "places it against related work",
    "Governance": "cares about audit, accountability, regulation",
}
LEVEL = {1: "warm-up", 2: "probing", 3: "tough"}
DOTS = {1: "●○○", 2: "●●○", 3: "●●●"}


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def source_pin():
    commit = subprocess.run(
        ["git", "log", "-1", "--format=%h %ad", "--date=short", "--", str(TEX)],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.strip()
    sha = hashlib.sha256(PDF.read_bytes()).hexdigest()
    return commit, sha


def subsec_of(pid):
    head = pid.split(".")[0]
    return head if head in SUBSECTIONS else None


def ref_label(pid, P):
    p = P[pid]
    lab = p["label"].split(" — ")[0]
    return f"{lab} (p. {p['page']})"


# ----------------------------------------------------------------- markdown
def md_digest(sections, P):
    out = [
        "# APIP camera-ready: paragraph digest",
        "",
        "Every paragraph of the camera-ready paper, in reading order, with a two-sentence summary.",
        "**ID** is the reference used everywhere in this folder (§section ¶paragraph-within-subsection).",
        "**Opens with** is the paragraph's first words, so you can find it in the PDF.",
        "Tables and the figure appear where they are discussed.",
        "",
    ]
    order = ["FRONT:ABS.1"] + [s["id"] for s in sections if s["id"] != "FRONT"] + ["FRONT:AID.1"]
    S = {s["id"]: s for s in sections}
    for key in order:
        if key.startswith("FRONT:"):
            pid = key.split(":")[1]
            p = P[pid]
            out += [f"## {p['label']}", "", "| ID | Page | Opens with | Two-sentence summary |",
                    "|---|---|---|---|",
                    f"| **{p['label']}** | {p['page']} | _{p['opens']}_ | {p['summary']} |", ""]
            continue
        s = S[key]
        out += [f"## §{s['id']}. {s['title']}", "", f"Pages {s['pages']}.", ""]
        current = None
        rows = []

        def flush():
            if rows:
                out.extend(["| ID | Page | Opens with | Two-sentence summary |", "|---|---|---|---|", *rows, ""])
                rows.clear()

        for pid in s["paragraphs"]:
            sub = subsec_of(pid)
            if sub and sub != current:
                flush()
                out += [f"### §{sub}. {SUBSECTIONS[sub]}", ""]
                current = sub
            p = P[pid]
            rows.append(f"| **{p['label']}** | {p['page']} | _{p['opens']}_ | {p['summary']} |")
        flush()
    return "\n".join(out) + "\n"


def md_sections(sections, P):
    out = [
        "# APIP camera-ready: section briefs and likely questions",
        "",
        "For each section: the paragraphs it covers, a one-line takeaway, a 3–5 paragraph brief,",
        "and the questions you are likely to get, with a suggested answer and where to point in the paper.",
        "",
        "Question tags: **asker type** · difficulty (●○○ warm-up, ●●○ probing, ●●● tough) ·",
        "🔁 means a reviewer raised the same concern. 🆕 marks comparisons to work that appeared after",
        "submission (see `related_work/`). ⚠ notes flag answers the paper does not fully support:",
        "prepare those before the talk.",
        "",
        "## Contents",
        "",
    ]
    for s in sections:
        anchor = f"{s['id'].lower()}"
        out.append(f"- [§{s['id']} {s['title']}](#{anchor}) — {len(s['questions'])} questions")
    out.append("")
    for s in sections:
        out += [f'<a id="{s["id"].lower()}"></a>', "",
                f"## §{s['id']}. {s['title']}" if s["id"] != "FRONT" else f"## {s['title']}", ""]
        covers = ", ".join(ref_label(pid, P) for pid in s["paragraphs"])
        out += [f"> **Covers:** {covers}  ", f"> **Takeaway:** {s['takeaway']}", "", "### Brief", ""]
        for para in s["brief"]:
            out += [para, ""]
        out += [f"### Likely questions ({len(s['questions'])})", ""]
        for i, q in enumerate(s["questions"], 1):
            tags = f"`{q['who']}` · {DOTS[q['level']]} {LEVEL[q['level']]}"
            if q.get("review"):
                tags += " · 🔁 raised in review"
            if q.get("related"):
                tags += " · 🆕 related work since submission"
            out += [f"**Q{i}. {q['q']}**  ", f"{tags}", "",
                    f"> {q['answer']}", ">",
                    "> **Point to:** " + ", ".join(ref_label(r, P) for r in q["refs"])]
            if q.get("note"):
                out += [">", f"> ⚠ {q['note']}"]
            out.append("")
    return "\n".join(out) + "\n"


def md_numbers(numbers, P):
    out = ["# APIP camera-ready: numbers to know cold", "",
           "Every figure a questioner might quote back at you, with the paragraph it comes from.", ""]
    for g in numbers:
        out += [f"## {g['group']}", "", "| Number | Meaning | Source |", "|---|---|---|"]
        for num, meaning, pid in g["items"]:
            out.append(f"| **{num}** | {meaning} | {ref_label(pid, P)} |")
        out.append("")
    return "\n".join(out) + "\n"


def md_readme(sections, P, commit, sha):
    nq = sum(len(s["questions"]) for s in sections)
    tough = sum(1 for s in sections for q in s["questions"] if q["level"] == 3)
    rev = sum(1 for s in sections for q in s["questions"] if q.get("review"))
    warn = sum(1 for s in sections for q in s["questions"] if q.get("note", "").strip())
    new = sum(1 for s in sections for q in s["questions"] if q.get("related"))
    return f"""# APIP talk prep: IEEE ICA 2026 (paper #238)

Preparation material for presenting *Your Agent is Underperforming: The Case for Agent
Performance Improvement Plans* at ICA 2026, Kumamoto, Dec 14–17.

## Source

Everything here is written from the **camera-ready** version:

- PDF: `papers/apip/submissions/ICA2026_paper_238_camera_ready.pdf`
  (SHA-256 `{sha[:16]}…`, identical to `papers/apip/latex/APIP_6page.pdf`)
- Source: `papers/apip/latex/APIP_6page.tex`, last changed in commit `{commit}`

Not the submitted PDF, and not the untracked `APIP_6page_fixes1.tex` at the repo root.

## What's here

| File | What it gives you | Use it for |
|---|---|---|
| `study_guide.html` | Everything below in one page: a page-by-page paper map, searchable paragraph cards, section briefs, a flashcard drill with progress tracking, and the numbers sheet | Daily practice. Open it in a browser; it works offline |
| `01_paragraph_digest.md` | All {len(P)} paragraphs, tables and the figure, each with ID, page, opening words, and a two-sentence summary | Knowing where every claim lives |
| `02_section_briefs_and_questions.md` | A 3–5 paragraph brief per section and {nq} likely questions with suggested answers and paragraph pointers | Rehearsing Q&A |
| `03_numbers_cheatsheet.md` | Every number worth memorizing, with its source paragraph | The night before |
| `related_work/recent_related_work_report.md` | Search of Sept–Dec 2026 work that overlaps APIP (papers, vendor launches, governance), with closeness ratings; raw notes in `related_work/notes/` | Answering "hasn't someone already done this?" |
| `data/*.json` | The content behind all of the above | Editing. Change the JSON, then rebuild |

## How paragraphs and sections are referenced

- Sections use the paper's IEEE numbering: §I … §VII, subsections §IV-A, §V-B, and so on.
- Paragraphs are numbered **within their subsection**: **§V-B ¶5** is the fifth paragraph of
  Section V-B (*"This quantifies a trap in how remediation is scored."*).
- Sections with a lead-in sentence before their first subsection get their own ¶1
  (**§IV ¶1**, **§V ¶1**).
- Run-in headings are kept in the label: **§VI ¶3 — Reproducibility**.
- Floats: **Table I**, **Table II**, **Table III**, **Fig. 1**.
- Every reference also gives the PDF page, e.g. *§V-B ¶5 (p. 4)*.

## Question bank at a glance

- {nq} questions across {len(sections)} sections; {tough} marked tough (●●●).
- {rev} overlap with concerns the ICA reviewers raised (🔁). Expect these from the floor too.
- {new} are 🆕: comparisons to work that appeared after submission (from `related_work/`).
- {warn} carry a ⚠ note where the paper does not fully support a confident answer. Settle those
  before the talk.
- Asker types: Skeptic, Statistician, Practitioner, Researcher, Governance.

## Rebuild

```bash
python3 scripts/papers/apip/build_talk_prep.py
```

The 🔁 flags draw on the private reviews in `papers/apip/reviews/` (gitignored). This folder
does not quote them, but think twice before committing it to a shared remote.
"""


# --------------------------------------------------------------------- html
def build_html(paragraphs, sections, numbers, commit, sha):
    payload = json.dumps({
        "paragraphs": paragraphs, "sections": sections, "numbers": numbers,
        "subsections": SUBSECTIONS, "who": WHO_HINT,
        "pin": {"commit": commit, "sha": sha[:16]},
    }, ensure_ascii=False).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("/*__DATA__*/", payload)


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>APIP @ ICA 2026: talk study guide</title>
<style>
:root{
  --bg:#f6f7f9; --card:#fff; --ink:#1b1f24; --muted:#5b6470; --line:#e3e6ea; --accent:#0b5cad;
  --s-front:#6b7280; --s-I:#2563eb; --s-II:#7c3aed; --s-III:#db2777; --s-IV:#d97706;
  --s-V:#059669; --s-VI:#dc2626; --s-VII:#0891b2; --s-FLOAT:#475569; --s-AID:#6b7280; --s-ABS:#6b7280;
}
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:var(--bg);color:var(--ink)}
header{background:var(--card);border-bottom:1px solid var(--line);padding:18px 28px 0;position:sticky;top:0;z-index:5}
h1{font-size:19px;margin:0 0 2px}
.sub{color:var(--muted);font-size:13px;margin-bottom:12px}
nav{display:flex;gap:4px;flex-wrap:wrap}
nav button{border:0;background:none;padding:9px 14px;font:inherit;color:var(--muted);cursor:pointer;border-bottom:3px solid transparent}
nav button.on{color:var(--ink);border-bottom-color:var(--accent);font-weight:600}
main{max-width:1180px;margin:0 auto;padding:24px 28px 80px}
.view{display:none}.view.on{display:block}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin-bottom:14px}
.chip{display:inline-block;font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px;color:#fff;cursor:pointer;margin:2px 3px 2px 0;white-space:nowrap}
.muted{color:var(--muted)}
input[type=search],select{font:inherit;padding:8px 11px;border:1px solid var(--line);border-radius:8px;background:#fff}
input[type=search]{width:min(420px,100%)}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:16px}
/* paper map */
.pages{display:grid;grid-template-columns:repeat(6,1fr);gap:12px}
.page{background:var(--card);border:1px solid var(--line);border-radius:6px;min-height:300px;padding:10px;position:relative}
.page h3{margin:0 0 8px;font-size:12px;color:var(--muted);text-transform:none;font-weight:600}
.page .chip{display:block;margin:0 0 5px;text-align:left;white-space:normal}
.legend{display:flex;flex-wrap:wrap;gap:12px;margin:14px 0 0;font-size:13px}
.legend span::before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;background:var(--c);margin-right:6px}
#mapDetail{margin-top:16px}
@media (max-width:900px){.pages{grid-template-columns:repeat(3,1fr)}}
/* paragraph cards */
.pcard{border-left:5px solid var(--c)}
.pcard .head{display:flex;justify-content:space-between;gap:12px;align-items:baseline}
.pcard .id{font-weight:700}
.pcard .opens{font-style:italic;color:var(--muted);font-size:13.5px;margin:2px 0 8px}
.sectionhead{margin:26px 0 10px;font-size:17px}
.subhead{margin:16px 0 8px;font-size:14px;color:var(--muted);font-weight:600}
/* sections */
.secgrid{display:grid;grid-template-columns:240px 1fr;gap:20px}
.seclist button{display:block;width:100%;text-align:left;border:1px solid var(--line);background:#fff;border-left:5px solid var(--c);border-radius:8px;padding:10px 12px;margin-bottom:8px;font:inherit;cursor:pointer}
.seclist button.on{background:#eef4fb}
.take{background:#f1f5f9;border-radius:8px;padding:10px 14px;margin:8px 0 16px}
.q{border-top:1px solid var(--line);padding:12px 0}
.q summary{cursor:pointer;font-weight:600;list-style:none}
.q summary::-webkit-details-marker{display:none}
.q summary::before{content:"+ ";color:var(--accent)}
.q[open] summary::before{content:"− "}
.tags{font-size:12.5px;color:var(--muted);margin:4px 0 0 14px}
.ans{margin:10px 0 0 14px}
.note{margin:8px 0 0 14px;padding:8px 12px;background:#fff7e6;border-radius:6px;font-size:13.5px}
@media (max-width:820px){.secgrid{grid-template-columns:1fr}}
/* flashcards */
.fc{max-width:760px;margin:0 auto}
.flash{min-height:260px;display:flex;flex-direction:column;justify-content:center;border-top:6px solid var(--c)}
.flash .meta{font-size:13px;color:var(--muted);margin-bottom:10px}
.flash .qq{font-size:20px;font-weight:600;line-height:1.4}
.flash .aa{margin-top:16px;display:none}
.flash.rev .aa{display:block}
.btns{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin-top:14px}
.btn{font:inherit;padding:9px 16px;border-radius:8px;border:1px solid var(--line);background:#fff;cursor:pointer}
.btn.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
.btn.good{background:#059669;color:#fff;border-color:#059669}
.progress{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin-top:22px}
.bar{height:7px;background:var(--line);border-radius:4px;overflow:hidden;margin-top:5px}
.bar i{display:block;height:100%;background:var(--c)}
/* numbers */
.numgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:14px}
.num{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;align-items:baseline}
.num b{font-size:16px;white-space:nowrap}
.num .src{grid-column:2;font-size:12px;color:var(--muted);margin-top:-3px;margin-bottom:6px;cursor:pointer}
.hl{animation:hl 1.6s ease}
@keyframes hl{from{box-shadow:0 0 0 4px #93c5fd}to{box-shadow:none}}
</style>
</head>
<body>
<header>
  <h1>Your Agent is Underperforming: talk study guide</h1>
  <div class="sub" id="pin"></div>
  <nav id="nav"></nav>
</header>
<main>
  <section class="view" id="v-map"></section>
  <section class="view" id="v-paras"></section>
  <section class="view" id="v-secs"></section>
  <section class="view" id="v-flash"></section>
  <section class="view" id="v-nums"></section>
</main>
<script>
const D = /*__DATA__*/;
const P = Object.fromEntries(D.paragraphs.map(p => [p.id, p]));
const SEC_ORDER = ["ABS","I","II","III","IV","V","VI","VII","AID"];
const SEC_NAME = {ABS:"Abstract",I:"I. Introduction",II:"II. Background and Related Work",III:"III. Taxonomy",IV:"IV. The APIP Framework",V:"V. Evaluation",VI:"VI. Limitations",VII:"VII. Conclusion",AID:"AI Declaration",FLOAT:"Tables and figure",FRONT:"Title, Abstract, AI Declaration"};
const color = s => `var(--s-${s})`;
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const secOf = p => p.section === "FLOAT" ? floatHome(p.id) : p.section;
function floatHome(id){ for (const s of D.sections) if (s.paragraphs.includes(id)) return s.id; return "FLOAT"; }
const shortLabel = id => P[id].label.split(" — ")[0];
const refLink = id => `<a href="#" class="ref" data-id="${id}">${esc(shortLabel(id))} (p. ${P[id].page})</a>`;

document.getElementById("pin").textContent =
  `Camera-ready, IEEE ICA 2026 paper #238 · source commit ${D.pin.commit} · PDF sha256 ${D.pin.sha}…`;

const VIEWS = [["map","Paper map"],["paras","Paragraphs"],["secs","Sections & questions"],["flash","Flashcards"],["nums","Numbers"]];
const nav = document.getElementById("nav");
VIEWS.forEach(([k,l]) => { const b = document.createElement("button"); b.textContent = l; b.dataset.v = k; b.onclick = () => show(k); nav.appendChild(b); });
function show(k){
  document.querySelectorAll(".view").forEach(v => v.classList.toggle("on", v.id === "v-"+k));
  nav.querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.v === k));
  location.hash = k;
}
document.addEventListener("click", e => {
  const a = e.target.closest(".ref"); if (!a) return;
  e.preventDefault(); show("paras");
  const el = document.getElementById("p-"+a.dataset.id);
  if (el){ el.scrollIntoView({behavior:"smooth",block:"center"}); el.classList.remove("hl"); void el.offsetWidth; el.classList.add("hl"); }
});

/* ---------- paper map ---------- */
(function(){
  const v = document.getElementById("v-map");
  let h = `<p class="muted">Each column is one page of the camera-ready PDF, with its paragraphs in reading order. Click a paragraph to see its summary.</p><div class="pages">`;
  for (let pg = 1; pg <= 6; pg++){
    h += `<div class="page"><h3>Page ${pg}</h3>`;
    const onPage = D.paragraphs.filter(p => p.page === pg);
    // IEEE top floats ([!t]) sit at the head of their page
    [...onPage.filter(p => p.section === "FLOAT"), ...onPage.filter(p => p.section !== "FLOAT")].forEach(p => {
      h += `<span class="chip" style="background:${color(p.section)}" data-id="${p.id}">${esc(shortLabel(p.id))}</span>`;
    });
    h += `</div>`;
  }
  h += `</div><div class="legend">` + ["ABS","I","II","III","IV","V","VI","VII","FLOAT"].map(s => `<span style="--c:${color(s)}">${SEC_NAME[s]}</span>`).join("") + `</div><div id="mapDetail"></div>`;
  v.innerHTML = h;
  v.querySelectorAll(".page .chip").forEach(c => c.onclick = () => {
    const p = P[c.dataset.id];
    document.getElementById("mapDetail").innerHTML = `<div class="card pcard" style="--c:${color(p.section)}"><div class="head"><span class="id">${esc(p.label)}</span><span class="muted">p. ${p.page}</span></div><div class="opens">${esc(p.opens)}</div>${esc(p.summary)}<div style="margin-top:8px">${refLink(p.id)}</div></div>`;
  });
})();

/* ---------- paragraphs ---------- */
(function(){
  const v = document.getElementById("v-paras");
  v.innerHTML = `<div class="toolbar"><input type="search" id="pq" placeholder="Search summaries, e.g. censored, Benjamini, tick 20"><span class="muted" id="pcount"></span></div><div id="plist"></div>`;
  const groups = [["ABS",["ABS.1"]], ...D.sections.filter(s => s.id !== "FRONT").map(s => [s.id, s.paragraphs]), ["AID",["AID.1"]]];
  function render(q){
    q = q.trim().toLowerCase(); let n = 0, h = "";
    for (const [sid, ids] of groups){
      const hits = ids.filter(id => !q || (P[id].summary + P[id].opens + P[id].label).toLowerCase().includes(q));
      if (!hits.length) continue;
      h += `<h2 class="sectionhead" style="color:${color(sid)}">${esc(SEC_NAME[sid])}</h2>`;
      let cur = null;
      for (const id of hits){
        const sub = id.split(".")[0];
        if (D.subsections[sub] && sub !== cur){ h += `<div class="subhead">§${sub}. ${esc(D.subsections[sub])}</div>`; cur = sub; }
        const p = P[id]; n++;
        h += `<div class="card pcard" id="p-${id}" style="--c:${color(p.section === "FLOAT" ? "FLOAT" : sid)}"><div class="head"><span class="id">${esc(p.label)}</span><span class="muted">page ${p.page}</span></div><div class="opens">“${esc(p.opens)}”</div>${esc(p.summary)}</div>`;
      }
    }
    document.getElementById("plist").innerHTML = h || `<p class="muted">No paragraph matches.</p>`;
    document.getElementById("pcount").textContent = `${n} of ${D.paragraphs.length} paragraphs, tables and figures`;
  }
  document.getElementById("pq").oninput = e => render(e.target.value);
  render("");
})();

/* ---------- sections ---------- */
(function(){
  const v = document.getElementById("v-secs");
  const secColor = s => s.id === "FRONT" ? color("front") : color(s.id);
  v.innerHTML = `<div class="secgrid"><div class="seclist" id="slist"></div><div id="sbody"></div></div>`;
  const list = document.getElementById("slist");
  D.sections.forEach((s,i) => {
    const b = document.createElement("button");
    b.style.setProperty("--c", secColor(s));
    b.innerHTML = `<strong>${s.id === "FRONT" ? "" : "§"+s.id+" "}${esc(s.title)}</strong><br><span class="muted" style="font-size:12.5px">pp. ${s.pages} · ${s.questions.length} questions</span>`;
    b.onclick = () => { list.querySelectorAll("button").forEach(x => x.classList.remove("on")); b.classList.add("on"); render(s); };
    list.appendChild(b); if (i === 0) b.click();
  });
  function render(s){
    let h = `<div class="card" style="border-top:5px solid ${secColor(s)}"><h2 style="margin:0 0 4px">${s.id === "FRONT" ? "" : "§"+s.id+". "}${esc(s.title)}</h2>`;
    h += `<div class="muted" style="font-size:13.5px">Covers: ${s.paragraphs.map(refLink).join(" · ")}</div>`;
    h += `<div class="take"><strong>Takeaway.</strong> ${esc(s.takeaway)}</div>`;
    h += s.brief.map(p => `<p>${esc(p)}</p>`).join("") + `</div>`;
    h += `<div class="card"><h3 style="margin:0 0 6px">Likely questions</h3>`;
    s.questions.forEach((q,i) => {
      h += `<details class="q"><summary>Q${i+1}. ${esc(q.q)}</summary>`;
      h += `<div class="tags">${esc(q.who)} (${esc(D.who[q.who])}) · ${"●".repeat(q.level)}${"○".repeat(3-q.level)}${q.review ? " · 🔁 raised in review" : ""}${q.related ? " · 🆕 related work since submission" : ""}</div>`;
      h += `<div class="ans">${esc(q.answer)}<div class="muted" style="margin-top:6px;font-size:13.5px">Point to: ${q.refs.map(refLink).join(" · ")}</div></div>`;
      if (q.note) h += `<div class="note">⚠ ${esc(q.note)}</div>`;
      h += `</details>`;
    });
    h += `</div>`;
    document.getElementById("sbody").innerHTML = h;
  }
})();

/* ---------- flashcards ---------- */
(function(){
  const v = document.getElementById("v-flash");
  const KEY = "apip-ica26-ready";
  let ready = new Set(JSON.parse(localStorage.getItem(KEY) || "[]"));
  const all = D.sections.flatMap(s => s.questions.map((q,i) => ({...q, sid:s.id, key:s.id+"#"+i, n:i+1})));
  const whos = [...new Set(all.map(q => q.who))];
  v.innerHTML = `<div class="fc"><div class="toolbar" style="justify-content:center">
    <select id="fs"><option value="">All sections</option>${D.sections.map(s => `<option value="${s.id}">${s.id === "FRONT" ? "Front/back matter" : "§"+s.id+" "+esc(s.title)}</option>`).join("")}</select>
    <select id="fw"><option value="">All askers</option>${whos.map(w => `<option>${w}</option>`).join("")}</select>
    <select id="fl"><option value="">Any difficulty</option><option value="3">Tough only</option><option value="r">Raised in review</option><option value="n">New related work</option></select>
    <label class="muted"><input type="checkbox" id="fh" checked> hide ready</label></div>
    <div class="card flash" id="card"></div>
    <div class="btns"><button class="btn" id="bprev">← Back</button><button class="btn primary" id="brev">Show answer (space)</button><button class="btn good" id="bok">Ready ✓</button><button class="btn" id="bnext">Next →</button><button class="btn" id="bshuf">Shuffle</button></div>
    <div class="progress" id="prog"></div>
    <p class="muted" style="text-align:center;font-size:13px">Say your answer out loud before revealing. “Ready” is saved in this browser. <a href="#" id="reset">Reset progress</a></p></div>`;
  let deck = [], idx = 0;
  const $ = id => document.getElementById(id);
  function build(shuffle){
    const s = $("fs").value, w = $("fw").value, l = $("fl").value, hide = $("fh").checked;
    deck = all.filter(q => (!s || q.sid === s) && (!w || q.who === w) && (!l || (l === "r" ? q.review : l === "n" ? q.related : q.level == l)) && (!hide || !ready.has(q.key)));
    if (shuffle) for (let i = deck.length - 1; i > 0; i--){ const j = Math.floor(Math.random()*(i+1)); [deck[i],deck[j]] = [deck[j],deck[i]]; }
    idx = 0; draw();
  }
  function draw(){
    const c = $("card");
    if (!deck.length){ c.style.setProperty("--c","#059669"); c.innerHTML = `<div class="qq" style="text-align:center">Nothing left in this filter. Every question here is marked ready.</div>`; c.classList.remove("rev"); progress(); return; }
    const q = deck[idx], s = D.sections.find(x => x.id === q.sid);
    c.style.setProperty("--c", q.sid === "FRONT" ? color("front") : color(q.sid));
    c.classList.remove("rev");
    c.innerHTML = `<div class="meta">${idx+1} / ${deck.length} · ${q.sid === "FRONT" ? "Front/back matter" : "§"+q.sid+" "+esc(s.title)} · Q${q.n} · ${esc(q.who)} · ${"●".repeat(q.level)}${"○".repeat(3-q.level)}${q.review ? " · 🔁" : ""}${q.related ? " · 🆕" : ""}${ready.has(q.key) ? " · ✓ ready" : ""}</div>
      <div class="qq">${esc(q.q)}</div>
      <div class="aa">${esc(q.answer)}<div class="muted" style="margin-top:8px;font-size:13.5px">Point to: ${q.refs.map(refLink).join(" · ")}</div>${q.note ? `<div class="note" style="margin-left:0">⚠ ${esc(q.note)}</div>` : ""}</div>`;
    progress();
  }
  function progress(){
    $("prog").innerHTML = D.sections.map(s => {
      const qs = all.filter(q => q.sid === s.id), r = qs.filter(q => ready.has(q.key)).length;
      return `<div style="--c:${s.id === "FRONT" ? color("front") : color(s.id)};font-size:12.5px">${s.id === "FRONT" ? "Front/back" : "§"+s.id} · ${r}/${qs.length}<div class="bar"><i style="width:${100*r/qs.length}%"></i></div></div>`;
    }).join("");
  }
  const save = () => localStorage.setItem(KEY, JSON.stringify([...ready]));
  $("brev").onclick = () => $("card").classList.toggle("rev");
  $("bnext").onclick = () => { if (deck.length){ idx = (idx+1) % deck.length; draw(); } };
  $("bprev").onclick = () => { if (deck.length){ idx = (idx-1+deck.length) % deck.length; draw(); } };
  $("bok").onclick = () => { if (!deck.length) return; ready.add(deck[idx].key); save();
    if ($("fh").checked){ deck.splice(idx,1); if (idx >= deck.length) idx = 0; } else idx = (idx+1) % deck.length; draw(); };
  $("bshuf").onclick = () => build(true);
  ["fs","fw","fl","fh"].forEach(id => $(id).onchange = () => build(false));
  $("reset").onclick = e => { e.preventDefault(); ready = new Set(); save(); build(false); };
  document.addEventListener("keydown", e => {
    if (!document.getElementById("v-flash").classList.contains("on") || e.target.tagName === "INPUT" || e.target.tagName === "SELECT") return;
    if (e.key === " "){ e.preventDefault(); $("brev").click(); }
    if (e.key === "ArrowRight") $("bnext").click();
    if (e.key === "ArrowLeft") $("bprev").click();
  });
  build(false);
})();

/* ---------- numbers ---------- */
(function(){
  const v = document.getElementById("v-nums");
  v.innerHTML = `<p class="muted">Every number a questioner might quote back at you. Click a source to jump to its paragraph.</p><div class="numgrid">` +
    D.numbers.map(g => `<div class="card"><h3 style="margin:0 0 10px;font-size:15px">${esc(g.group)}</h3><div class="num">` +
      g.items.map(([n,m,id]) => `<b>${esc(n)}</b><span>${esc(m)}</span><span class="src">${refLink(id)}</span>`).join("") + `</div></div>`).join("") + `</div>`;
})();

const start = location.hash.slice(1);
show(VIEWS.some(([k]) => k === start) ? start : "map");
</script>
</body>
</html>
"""


def main():
    paragraphs = load("paragraphs.json")
    sections = load("sections.json")
    numbers = load("numbers.json")
    P = {p["id"]: p for p in paragraphs}

    # integrity checks: every reference resolves, every paragraph is covered once
    covered = [pid for s in sections for pid in s["paragraphs"]]
    missing = set(P) - set(covered)
    assert not missing, f"paragraphs not assigned to a section: {missing}"
    for s in sections:
        assert 3 <= len(s["brief"]) <= 5 or s["id"] == "FRONT", s["id"]
        assert 5 <= len(s["questions"]) <= 10, s["id"]
        for q in s["questions"]:
            for r in q["refs"]:
                assert r in P, f"{s['id']}: unknown ref {r}"
    for g in numbers:
        for _, _, r in g["items"]:
            assert r in P, f"numbers: unknown ref {r}"

    commit, sha = source_pin()
    (PREP / "01_paragraph_digest.md").write_text(md_digest(sections, P), encoding="utf-8")
    (PREP / "02_section_briefs_and_questions.md").write_text(md_sections(sections, P), encoding="utf-8")
    (PREP / "03_numbers_cheatsheet.md").write_text(md_numbers(numbers, P), encoding="utf-8")
    (PREP / "README.md").write_text(md_readme(sections, P, commit, sha), encoding="utf-8")
    (PREP / "study_guide.html").write_text(build_html(paragraphs, sections, numbers, commit, sha), encoding="utf-8")
    nq = sum(len(s["questions"]) for s in sections)
    print(f"wrote {PREP.relative_to(ROOT)}: {len(P)} paragraph entries, {len(sections)} sections, {nq} questions")


if __name__ == "__main__":
    main()
