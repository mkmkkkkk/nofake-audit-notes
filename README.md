# Open Source-Data Integrity Notes (2025–2026 Life Sciences)

> **Methodology & Restraint Notice**
> Every entry below documents **reproducible numerical discrepancies** verified directly from publicly deposited Source Data spreadsheets (`.xlsx` via NIH PMC Open Access) and published figure legends.
> All items passed **independent blind dual-verification** by two separate auditing agents (Claude Opus 5.5 + GPT-6.3 Astra) after deterministic screening with [NoFake](https://github.com/LagouSage/NoFake) and a custom short-column/row-tuple sentinel.
> **These notes report verifiable data anomalies only and make no claim regarding author intent or misconduct.** We welcome author clarifications and journal corrections.

---

## 1. *Nature* (2026-10-21) — `10.1038/s41586-026-11188-x` (`PMC13877456`)
**Title**: *WEE1 opposes APC/C^CDH1 activity to promote S phase entry*

1. **Fig. 2f (`MOESM9_ESM.xlsx` / `fig2.f!C2:C1830` vs `D2:D1830`)**: The `DMSO 2h` control column and `Wee1i 2h` treatment column contain **1,829 / 1,829 identical floating-point values** in identical row order (e.g., `1490.50636`, `1707.45`, `1685.93`; both mean = `1358.327`, SD = `576.579`). Visual inspection confirms the published Fig. 2f plot displays the identical distribution for both 2h groups (marked "NS").
2. **Extended Data Fig. 3b (`edfig3.b!H487:H635` vs `H636:H784`)**: Track 5 and Track 6 in the WEE1i group share **149 / 149 identical 8-decimal raw intensity readings**, shifted by exactly 70 minutes on the time axis.
3. **Fig. 4d (`fig4.d!B8:B38` vs `B65:B95`)**: All **31 control values** in biological replicate 3 match a contiguous 31-value segment of biological replicate 1.

---

## 2. *Nature Metabolism* (2026-12-16) — `10.1038/s42255-026-01674-x` (`PMC13885917`)
**Title**: *Dietary polyunsaturated fatty acids programme dendritic cell function through NRF2-dependent regulation*

1. **Fig. 4e,f (`MOESM6_ESM.xlsx` / `Figure 4`, cols T/U & Y/Z)**: Paired mitochondrial `(perimeter, area)` measurements repeat in blocks within the same group — `n-6` has 79 rows but only **63 unique pairs** (rows `35–41` = `42–48` in order; rows `49–57` vs `58–66` are the same 9 pairs in **permuted order**); `n-3` has 69 rows with 64 unique pairs. Direction remains significant after deduplication (`P ~ 10⁻¹⁰`), but sample size is inflated by ~20% in `n-6`.
2. **Fig. 2A & `MOESM4_ESM.xlsx`**: In `MOESM4`, α-linolenic and γ-linolenic acid rows are **11/11 identical** in both bone marrow and spDC sheets. In `Fig. 2A`, the column labeled `Linolenic acid (gamma) SpDC` matches the supplementary **DGLA** row for 9/10 values, while one `0` was omitted and replaced by `0.0006917` — the exact 4-sig-fig **group mean** (`0.00069166`).
3. **Extended Data Fig. 7A (`MOESM7_ESM.xlsx` / `J5:K9` vs `M5:N9`)**: The exact same 10 values are plotted as two different analytes, both displaying `P = 0.0379` in the published figure.

---

## 3. *Nature Cell Biology* (2026-11-26) — `10.1038/s41556-026-02117-1` (`PMC13855380`)
**Title**: *Tissue stiffening induces histone serotonylation and primes migratory cell states in vivo*

1. **Fig. 1c vs Fig. 2c (`MOESM26_ESM.xlsx` `C5:C9` vs `MOESM28_ESM.xlsx` `A13:A17`)**: Five consecutive 6-decimal values from two distinct developmental stages satisfy `B = ROUND(A × 0.898947649, 6)` with max residual `4.45×10⁻⁷` (Pearson `r = 0.99999999999994`).
2. **Fig. 3g vs Fig. 4f (Published PDF legends)**: Two distinct GO enrichment analyses (`n = 378` genes vs `n = 183` subset) report **7/7 identical adjusted P-values** (e.g., Cytoskeleton organization = 7.7% in both, yet identical `P = 5.59×10⁻⁹`).

---

## 4. *Nature Communications* (2026-12-17) — `10.1038/s41467-026-79938-z` (`PMC13881740`)
**Title**: *SorCS2 controls Wnt signaling homeostasis during neurodevelopment by regulating Ror2 activity and trafficking*

- **Fig. 10h vs Fig. 10k (`MOESM13_ESM.xlsx` / `Figure 10`)**: Two distinct proteins (total Ror2 vs active β-catenin) share **12 / 12 identical 9-decimal values** across all 6 WT and 6 KO embryos, appearing identically in the published scatter plots.

---

## 5. *Nature Cell Biology* (2025-11-26) — `10.1038/s41556-025-01811-w` (`PMC12662399`)
**Title**: *Smart spatial omics (S2-omics) optimizes region of interest selection to capture molecular heterogeneity in diverse tissues*

- **Supplementary Fig. S2 (`MOESM5_ESM.xlsx` / `supplementary_figure_s2_source_`)**: Out of 500 random ROI rows, **201 rows (1,206 cells)** are exact duplicates (`B2:G201` = `B203:G402`, plus `B2:G2` = `B202:G202`).

---

## 6. *Nature Cell Biology* (2025-11-28) — `10.1038/s41556-025-01795-7` (`PMC12717007`)
**Title**: *Multi-omics identify hallmark protein and lipid features of small extracellular vesicles circulating in human plasma*

- **Supplementary Table 32 (`MOESM4_ESM.xlsx`)**: **16 pairs** of lipid isomers labeled `[a]` and `[b]` have **72/72 cell-for-cell identical values** across all 72 human plasma samples.

---

## 7. *Nature Metabolism* (2025-12-05) — `10.1038/s42255-025-01410-x` (`PMC12727499`)
**Title**: *Pathway coessentiality mapping reveals complex II is required for de novo purine biosynthesis in acute myeloid leukaemia*

- **Fig. 4 (`MOESM3_ESM.xlsx` / `Fig4_data1`)**: Two distinct aspartate isotopologue peaks share **9 / 9 identical values** across all replicates.
