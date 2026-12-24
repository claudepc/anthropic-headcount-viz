# Methodology & Data Audit

This document records the exact data sources, inclusion/exclusion rules, metric definitions, and arithmetic behind the **Anthropic Headcount & Revenue Scaling Efficiency** visualization.

---

## 1. Research Objective

Measure two related trajectories for Anthropic, PBC from its founding in January 2021 through December 2026:

1. **Absolute workforce scale:** Full-time global employees over time.
2. **Marginal hiring leverage:** Incremental headcount added per incremental **$1 billion** of annualized revenue added:

$$\text{Incremental HC per +\$1B Revenue} = \frac{\Delta \text{Headcount}}{\Delta \text{Revenue (USD Billions)}}$$

Lower values indicate stronger hiring leverage (equivalently, higher incremental revenue added per net new employee: $\text{Rev per New Hire (\$M)} = \frac{1000}{\text{HC per +\$1B}}$).

---

## 2. Headcount Data Rules & Provenance

### Inclusion criteria
Only **company-level disclosures** are included:
- **Tier 1 — SEC filings (filled markers in Chart 1):** Anthropic, PBC Form S-1 (filed Oct 26, 2026), S-1/A amendments (Nov 2 & Nov 10, 2026), and Form 424B4 final IPO prospectus (Nov 19, 2026), CIK `0002130357`.
- **Tier 2 — Direct executive statements & major press reporting (hollow markers in Chart 1):** Named executive interviews (Dario Amodei, Daniela Amodei), official company spokesperson confirmations (*San Francisco Chronicle* / *SFGATE*), and primary reporting from *TIME*, *New York Times*, *Wired*, and *Fortune*.

### Explicit exclusion of LinkedIn / workforce scrapers
Third-party scraped headcount trackers (e.g., Dealroom, Revelio Labs, GetLatka, SEO.AI) were **excluded** from the plotted series because they diverged substantially from Anthropic's audited SEC S-1 count of **940 employees as of December 31, 2024** (for example, Revelio Labs estimated 1,527 in Q4 2024 and Dealroom estimated 1,113 by June 2024 — likely conflating contractors, research affiliates, or unverified profiles).

### Derivation of the September 30, 2025 SEC-implied anchor
Anthropic's Form S-1 does not print an explicit headcount number for September 30, 2025, but explicitly discloses that global full-time headcount increased by **approximately 170%** from September 30, 2025 to September 30, 2026 (~5,300 employees). Solving directly:

$$\text{Headcount}_{\text{Sep 30, 2025}} = \frac{5,300}{1 + 1.70} = 1,962.96 \approx 1,963$$

This point is explicitly tagged `SEC S-1 implied` in both the chart tooltip and the accompanying data table.

### Complete Headcount Series (`data/headcount.json`)

| Date | Label | Employees | Change vs Prior | Provenance | Primary Source |
|---|---|---:|---:|---|---|
| 2021-01-15 | Jan 2021 | 7 | — | Press / exec | *TIME* (May 2024): 7 co-founders leaving OpenAI |
| 2022-07-15 | Summer 2022 | ~50 | +43 (+614%) | Press / exec | *TIME* (May 2024): roughly 50 employees |
| 2023-07-15 | Jul 2023 | ~160 | +110 (+220%) | Press / exec | *New York Times* (Jul 2023) |
| 2024-05-30 | May 2024 | ~500 | +340 (+213%) | Press / exec | *TIME* (May 30, 2024): more than 500 employees |
| 2024-12-31 | Dec 31, 2024 | **940** | +440 (+88%) | **SEC S-1** | SEC Form S-1 (Oct 26, 2026, p. 56 & p. 182) |
| 2025-05-15 | May 2025 | ~1,300 | +360 (+38%) | Press / exec | *Wired* (May 2025) |
| 2025-09-30 | Sep 30, 2025 | **~1,963** | +663 (+51%) | **SEC S-1 implied** | SEC Form S-1: +170% YoY to 5,300 on Sep 30, 2026 |
| 2025-12-04 | Dec 2025 | ~2,300 | +337 (+17%) | Press / exec | *Fortune* (Dec 4, 2025) |
| 2026-01-30 | Jan 30, 2026 | ~2,500 | +200 (+9%) | Press / exec | *SF Chronicle* / *SFGATE* (Jan 30, 2026, confirmed by Anthropic spokesperson) |
| 2026-09-30 | Sep 30, 2026 | **5,300** | +2,800 (+112%) | **SEC S-1 / 424B4** | SEC Form S-1 / 424B4 (Oct–Nov 2026) |
| 2026-12-03 | Dec 2026 | ~6,000 | +700 (+13%) | Press / exec | Daniela Amodei (*The Atlantic*, Dec 2026: "almost 6,000 employees"); Dario Amodei (*TIME*, Nov 30, 2026: "5,000–6,000") |

---

## 3. Revenue Basis & Incremental Efficiency Calculation

Because headcount is a **point-in-time stock** while recognized revenue is a **flow**, matching headcount to revenue requires an annualized flow at the same point in time. Rather than picking a single convention, the dashboard provides **both** bases interactively and confirms they produce nearly identical conclusions.

### Basis A (Default): Run-Rate Revenue (ARR-equivalent)
Per Anthropic's Form S-1 / 424B4, **Run-Rate Revenue** is defined as:
> *(i) trailing 28-day consumption-based fees × 13, plus (ii) aggregate monthly subscription fees at the measurement date × 12.*

Only intervals whose start and end dates have **both** an independent headcount disclosure and an independent run-rate revenue disclosure are computed — **no synthetic interpolation is used**.

Note on the September 30, 2026 run-rate anchor (~$71B): Anthropic's S-1/A No. 2 (Nov 10, 2026) and Form 424B4 (Nov 19, 2026) state that Run-Rate Revenue reached **approximately $81 billion as of October 31, 2026, up $10 billion from September 30, 2026**, implying **~$71 billion** as of September 30, 2026 — the exact measurement date of the 5,300 headcount disclosure.

| Interval | HC Start → End | Δ HC | Run-Rate Start → End | Δ Rev ($B) | **HC / +$1B Rev** | Rev / New Hire |
|---|---:|---:|---:|---:|---:|---:|
| Founding → Dec ’24 | 0 → 940 | +940 | $0 → $1.0B | +$1.0B | **940.0** | $1.06M |
| Dec ’24 → May ’25 | 940 → 1,300 | +360 | $1.0B → $3.0B | +$2.0B | **180.0** | $5.56M |
| May ’25 → Dec ’25 | 1,300 → 2,300 | +1,000 | $3.0B → $9.0B | +$6.0B | **166.7** | $6.00M |
| Dec ’25 → Feb ’26 | 2,300 → 2,500 | +200 | $9.0B → $14.0B | +$5.0B | **40.0** | $25.00M |
| Feb ’26 → Sep ’26 | 2,500 → 5,300 | +2,800 | $14.0B → $71.0B | +$57.0B | **49.1** | $20.36M |
| **SEC S-1 span (Dec ’24 → Sep ’26)** | **940 → 5,300** | **+4,360** | **$1.0B → $71.0B** | **+$70.0B** | **62.3** | **$16.06M** |

### Basis B (Toggleable): GAAP Annualized Quarterly Revenue (`Q × 4`)
Using audited/reviewed quarterly GAAP revenue from Form S-1 / 424B4 (`Q4 2024: $197M`, `Q3 2025: $1,382M`, `Q4 2025: $2,040M`, `Q3 2026: $16,956M`), multiplied by 4 to annualize:

| Interval | HC Start → End | Δ HC | GAAP Ann. Start → End | Δ Rev ($B) | **HC / +$1B Rev** | Rev / New Hire |
|---|---:|---:|---:|---:|---:|---:|
| Founding → Q4 ’24 | 0 → 940 | +940 | $0 → $0.788B | +$0.788B | **1,192.9** | $0.84M |
| Q4 ’24 → Q3 ’25 | 940 → ~1,963 | +1,023 | $0.788B → $5.528B | +$4.740B | **215.8** | $4.63M |
| Q3 ’25 → Q4 ’25 | ~1,963 → ~2,300 | +337 | $5.528B → $8.160B | +$2.632B | **128.0** | $7.81M |
| Q4 ’25 → Q3 ’26 | ~2,300 → 5,300 | +3,000 | $8.160B → $67.824B | +$59.664B | **50.3** | $19.89M |
| **SEC S-1 span (Q4 ’24 → Q3 ’26)** | **940 → 5,300** | **+4,360** | **$0.788B → $67.824B** | **+$67.036B** | **65.0** | **$15.38M** |
| **Pure S-1 YoY (Q3 ’25 → Q3 ’26)** | **~1,963 → 5,300** | **+3,337** | **$5.528B → $67.824B** | **+$62.296B** | **53.6** | **$18.67M** |

---

## 4. Sensitivity & Caveats

1. **Short-window alignment noise (`Dec '25 → Feb '26`):** The *Fortune* figure (~2,300, Dec 4, 2025) and *SF Chronicle* figure (over 2,500, Jan 30, 2026) are ~8 weeks apart and both rounded/lower-bounded ("about 2,300", "over 2,500"), whereas the $14B run-rate announcement was dated Feb 12, 2026. If actual Feb 12 headcount were ~2,650 instead of 2,500, the `Dec '25 → Feb '26` bar would rise from 40 to 70 and the `Feb '26 → Sep '26` bar would fall slightly from 49 to 46.5 — leaving the overall ~95% compression unchanged.
2. **Contractors excluded:** SEC S-1 headcount figures represent full-time employees worldwide and exclude contractors, data labelers, and cloud infrastructure vendor staff.
3. **Non-GAAP Run-Rate metric:** As Anthropic's S-1 notes, Run-Rate Revenue is a point-in-time operating metric sensitive to short-term usage spikes and is not a substitute for GAAP revenue. Comparing Basis A (62.3 HC/+$1B over Dec ’24–Sep ’26) against Basis B (65.0 HC/+$1B over Q4 ’24–Q3 ’26) shows the two definitions agree within 4%.

---

## 5. Visualization & Accessibility Standards

- **No dual-axis charts:** Headcount and marginal hiring efficiency are plotted as two independent single-axis figures.
- **Validated colorblind-safe palette:** Light (`#257de0`, `#f47230` on `#ffffff`) and dark (`#338ced`, `#e76624` on `#191919`) tokens were validated using OKLab ΔE under Machado-Oliveira-Fernandes 2009 CVD simulation (`ΔE = 26.6` light / `27.5` dark, well above the `ΔE ≥ 8` target). Because light-mode orange `#f47230` has `2.88:1` surface contrast, visible direct cap labels and a complete table-view twin provide WCAG relief.
- **Opt-in accessibility patterns:** 45° / 135° tone-on-tone diagonal hatch patterns are available via the top control bar and enabled automatically for print and `forced-colors`.
- **Reproducibility:** Run `python3 scripts/verify_metrics.py` to reproduce every figure in the dashboard.

---

## 6. Primary Sources

1. [SEC Form S-1 (Oct 26, 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/anthropicpbc-sx1.htm)
2. [SEC Form S-1/A Amendment No. 1 (Nov 2, 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm)
3. [SEC Form 424B4 Final Prospectus (Nov 19, 2026)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm)
4. [FutureSearch — Anthropic Fact Sheet](https://futuresearch.ai/fact-sheets/anthropic/)
5. [After the Release — Anthropic S-1 Financials](https://aftertherelease.com/anthropic-ipo/financials)
6. [The Superintelligence Index — Anthropic Revenue](https://thesuperintelligenceindex.com/anthropic-revenue/)
7. [StockAnalysis — Anthropic (ANT) Employees](https://stockanalysis.com/stocks/ant/employees/)
8. [Reuters — Anthropic hits $3B annualized revenue (May 30, 2025)](https://www.reuters.com/business/anthropic-hits-3-billion-annualized-revenue-business-demand-ai-2025-05-30/)
9. [Fortune — How Anthropic grew (Dec 4, 2025)](https://fortune.com/2025/12/04/how-anthropic-grew-what-the-183-billion-giant-faces-next/)
10. [SFGATE / Yahoo Finance — Anthropic downtown SF lease & 2,500+ employees (Jan 30, 2026)](https://finance.yahoo.com/news/anthropic-grabs-111m-office-downtown-005756524.html)
11. [Business Insider — Anthropic S-1 workplace takeaways (Oct 26, 2026)](https://www.businessinsider.com/anthropic-workplace-takeaways-claude-ai-employees-2026-10)
12. [Bloomberg — Anthropic revenue run-rate surpasses $65B (Aug 17, 2026)](https://www.bloomberg.com/news/articles/2026-08-17/anthropic-revenue-run-rate-surpasses-65-billion-ahead-of-ipo)
