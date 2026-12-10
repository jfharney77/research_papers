# APIP talk prep: IEEE ICA 2026 (paper #238)

Preparation material for presenting *Your Agent is Underperforming: The Case for Agent
Performance Improvement Plans* at ICA 2026, Kumamoto, Dec 14–17.

## Source

Everything here is written from the **camera-ready** version:

- PDF: `papers/apip/submissions/ICA2026_paper_238_camera_ready.pdf`
  (SHA-256 `c16a96e736dfd821…`, identical to `papers/apip/latex/APIP_6page.pdf`)
- Source: `papers/apip/latex/APIP_6page.tex`, last changed in commit `98178c9 2026-11-01`

Not the submitted PDF, and not the untracked `APIP_6page_fixes1.tex` at the repo root.

## What's here

| File | What it gives you | Use it for |
|---|---|---|
| `study_guide.html` | Everything below in one page: a page-by-page paper map, searchable paragraph cards, section briefs, a flashcard drill with progress tracking, and the numbers sheet | Daily practice. Open it in a browser; it works offline |
| `01_paragraph_digest.md` | All 47 paragraphs, tables and the figure, each with ID, page, opening words, and a two-sentence summary | Knowing where every claim lives |
| `02_section_briefs_and_questions.md` | A 3–5 paragraph brief per section and 68 likely questions with suggested answers and paragraph pointers | Rehearsing Q&A |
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

- 68 questions across 8 sections; 30 marked tough (●●●).
- 13 overlap with concerns the ICA reviewers raised (🔁). Expect these from the floor too.
- 9 are 🆕: comparisons to work that appeared after submission (from `related_work/`).
- 22 carry a ⚠ note where the paper does not fully support a confident answer. Settle those
  before the talk.
- Asker types: Skeptic, Statistician, Practitioner, Researcher, Governance.

## Rebuild

```bash
python3 scripts/papers/apip/build_talk_prep.py
```

The 🔁 flags draw on the private reviews in `papers/apip/reviews/` (gitignored). This folder
does not quote them, but think twice before committing it to a shared remote.
