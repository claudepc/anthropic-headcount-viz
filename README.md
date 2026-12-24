# Anthropic Headcount & Revenue Scaling Efficiency (2021–2026)

**Live dashboard (Vercel via Stripe Projects):** https://anthropic-headcount-viz.vercel.app

Interactive static dashboard tracking:

1. **Anthropic global headcount over time** (Jan 2021 – Dec 2026), distinguishing SEC Form S-1 / 424B4 anchors from executive and press disclosures.
2. **Incremental headcount added per incremental +$1B of revenue added** ($\Delta\text{HC} / \Delta\text{Revenue}_{\$B}$), toggleable between **Run-Rate Revenue (ARR)** and **GAAP Annualized Quarterly Revenue (Q × 4)**.

## Key Findings

- **Headcount:** Grew from **7** co-founders (Jan 2021) to **940** (Dec 31, 2024, SEC S-1), **5,300** (Sep 30, 2026, SEC S-1 / 424B4 — `+464%` over 21 months), and **~6,000** by early Dec 2026 (executive disclosure).
- **Marginal hiring efficiency (Run-Rate basis):** Dropped **95%** from **940 employees / +$1B** for the first $1B (`Founding → Dec 2024`) to **49 employees / +$1B** during the `$14B → $71B` expansion (`Feb → Sep 2026`, or **$20.4M** of incremental run-rate revenue per net new hire). The 21-month SEC S-1 blended average (`Dec 2024 → Sep 2026`) is **62 employees / +$1B**.
- **Marginal hiring efficiency (GAAP Annualized Q×4 basis):** Dropped **96%** from **1,193 employees / +$1B** (`Founding → Q4 2024`) to **50 employees / +$1B** (`Q4 2025 → Q3 2026`), with a 21-month SEC S-1 blended average of **65 employees / +$1B**.

## Repository Structure

```text
.
├── index.html               # Self-contained interactive SVG dashboard (light/dark, table twins, a11y patterns)
├── METHODOLOGY.md           # Full data provenance, exclusion criteria, formulas, sensitivity checks, and citations
├── data/
│   ├── headcount.json       # Structured headcount milestones (2021–2026)
│   └── efficiency.json      # Matched Run-Rate & GAAP Annualized efficiency intervals
└── scripts/
    └── verify_metrics.py    # Reproducible verification script for every number in the dashboard
```

## Verify Calculations Locally

```bash
python3 scripts/verify_metrics.py
```

## Run Locally

```bash
python3 -m http.server 8000
```

Then open `http://127.0.0.1:8000/`. See [`METHODOLOGY.md`](./METHODOLOGY.md) for full sources and audit notes.
