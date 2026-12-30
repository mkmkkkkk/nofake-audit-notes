# Top 5 Ironclad PubPeer Comment Drafts (Strictly Factual, Neutral, Reproducible)

> Every comment below is limited strictly to verifiable discrepancies in publicly deposited Source Data and published figures, with zero speculation regarding intent.

---

## 1. *Nature Medicine* (2025) — DOI `10.1038/s41591-025-03889-z` (`PMC12532612`)
**Title**: *Characterizing the physiology of circulatory arrest in humans*
**PubPeer URL**: `https://pubpeer.com/search?q=10.1038/s41591-025-03889-z`

> In the deposited source data file `41591_2025_3889_MOESM6_ESM.csv`, multiple contiguous blocks of physiological measurements appear to be identical across different patients:
>
> 1. **Blood pressure (columns I & J)**: All 526 systolic/diastolic pairs for patient `HIBI 2` (`I77:J572` = 494 pairs; `I573:J605` = 32 pairs) appear identically in patient `HIBI 3` (`I606:J1100` and `I1149:J1181`), e.g., `107.9/64.99`, `107.3/64.42`, `107.3/64.31`, whereas their corresponding arterial pressure values in column E differ (`E77 = 80.1` vs `E606 = 91.49`). Similarly, all 57 pairs for `HIBI 5` (`I1472:J1528`) match `HIBI 4` (`I1214:J1271`).
> 2. **Cerebral oxygenation (column L)**: 202 consecutive left-brain oxygenation values for `ICH 17` (`L14452:L14654`) match `Sepsis 19` (`L15785:L15988`).
>
> Could the authors please check whether a data-export or patient-ID alignment error occurred when compiling `MOESM6_ESM.csv`, and confirm whether the published analyses used the uncorrupted individual patient recordings?

---

## 2. *Nature* (2026) — DOI `10.1038/s41586-026-11188-x` (`PMC13877456`)
**Title**: *WEE1 opposes APC/C^CDH1 activity to promote S phase entry*
**PubPeer URL**: `https://pubpeer.com/search?q=10.1038/s41586-026-11188-x`

> In the deposited source data file `41586_2026_11188_MOESM9_ESM.xlsx`, three numerical duplications were noted:
>
> 1. **Fig. 2f (`fig2.f!C2:C1830` vs `D2:D1830`)**: The `DMSO 2h` and `Wee1i 2h` columns contain 1,829 / 1,829 identical floating-point values in identical row order (e.g., `1490.50636`, `1707.45`, `1685.93`; both mean = `1358.327`, SD = `576.579`). Visual inspection of published Fig. 2f indicates that both 2h distributions (marked "NS") were plotted from this identical column.
> 2. **Extended Data Fig. 3b (`edfig3.b!H487:H635` vs `H636:H784`)**: Track 5 and Track 6 in the WEE1i group share 149 / 149 identical 8-decimal raw CDK2 activity values, shifted by exactly 70 min on the time axis.
> 3. **Fig. 4d (`fig4.d!B8:B38` vs `B65:B95`)**: All 31 control readings in biological replicate 3 match a contiguous 31-value segment in biological replicate 1.
>
> Could the authors please verify the original single-cell export files for Fig. 2f (2h), ED Fig. 3b, and Fig. 4d, and provide corrected source data and ANOVA statistics for Fig. 2f if needed?

---

## 3. *Nature* (2024) — DOI `10.1038/s41586-024-07316-0` (`PMC11096124`)
**Title**: *Refining the impact of genetic evidence on clinical success*
**PubPeer URL**: `https://pubpeer.com/search?q=10.1038/s41586-024-07316-0`

> In `41586_2024_7316_MOESM8_ESM.xlsx` (sheet `s12`, corresponding to Extended Data Fig. 2b), the `non-orphan` rows appear to duplicate the `all indications` totals rather than the `9,873` non-orphan pairs implied by the figure legend (`13,022 total - 3,149 orphan`):
>
> - `OMIM non-orphan` (`s12!B3:K3`): `79/192` approved/supported out of `13,022` (RS = `3.665979`), identical to `OMIM all` (`s12!B6:K6` and `MOESM5/s05!B3:K3`).
> - `OTG non-orphan` (`s12!B5:K5`): `127/484` out of `13,022` (RS = `2.363455`), identical to `MOESM5/s05!B5:K5`.
>
> These duplicated denominators and counts also appear in published Extended Data Fig. 2b. Could the authors please clarify and share the corrected non-orphan subgroup numbers and relative success estimates?

---

## 4. *Nature* (2023) — DOI `10.1038/s41586-023-06459-w` (`PMC10499606`)
**Title**: *An orexigenic subnetwork within the human hippocampus*
**PubPeer URL**: `https://pubpeer.com/search?q=10.1038/s41586-023-06459-w`

> In `41586_2023_6459_MOESM5_ESM.xlsx` (sheet `Fig1DBottom`), the neutral-taste matrix (`A2:MHE21`) and sweet-fat matrix (`A24:MHE43`) contain 20 × 9,001 = 180,020 / 180,020 identical values (maximum absolute difference = 0; e.g., `A2 = A24 = -0.255197808508642`). However, published Fig. 1d (bottom) displays two distinct traces, and the corresponding sheet `EDFig2Right` in `MOESM8_ESM.xlsx` shows distinct values for the two conditions.
>
> Could the authors please deposit the corrected `Fig1DBottom` source data sheet?

---

## 5. *Nature* (2024) — DOI `10.1038/s41586-024-07791-5` (`PMC11374719`)
**Title**: *Human organoids with an autologous tissue-resident immune compartment*
**PubPeer URL**: `https://pubpeer.com/search?q=10.1038/s41586-024-07791-5`

> In `41586_2024_7791_MOESM18_ESM.xlsx`, sheet `Ext 7e!B3:E6` (labeled as percentage of GzmB+ among CD3+ cells) is 16/16 identical to sheet `Ext 7d!B3:E6` (absolute cell counts, including values up to `1864` and `1961`, where 12 of 16 entries exceed 100%). In published Extended Data Fig. 7e, the y-axis spans 0–80% with plotted values around 14%–62%.
>
> Could the authors please upload the correct source data for Extended Data Fig. 7e?
