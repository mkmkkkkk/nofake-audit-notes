VERDICT: CONFIRMED_ANOMALY
VOICE_SUMMARY: 这篇论文研究神经细胞如何清理内部废物，关系到脑健康。发现两种蛋白被重复计数，去重后一项结果不再显著。

## 核心发现：补表 5 重复计数改变统计显著性

**论文**：Nature Cell Biology，DOI [10.1038/s41556-024-01356-4](https://doi.org/10.1038/s41556-024-01356-4)。

**原文件**：`41556_2024_1356_MOESM7_ESM.xlsx`

### 1. 原始数据定位

工作表 `SuppTable5_singlesKO_allData`，比较 FAM134A 敲除组与正常组。

| 蛋白 | 原始单元格 | log₂FC |
|---|---|---:|
| KTN1 | AK2802 | −0.021833836238887 |
| RRBP1 | AK4862 | −0.0292062269614917 |

在 `SuppTable5_singlesKO_ERonly` 中，对应数据分别位于 `AK149`、`AK253`，均标注为 `ER.high.sheet`。

按蛋白唯一编号去重，并排除被敲除的 FAM134A 自身，应有 **273 个蛋白**。但统计表报告了 275 个。

### 2. 独立复算

工作表 `SuppTables5_ singlesviolinsbonf`，第 45 行。

| 指标 | 论文原表 | 重复加入上述两条 | 去重结果 |
|---|---:|---:|---:|
| 蛋白数 F45 | 275 | 275 | 273 |
| 平均值 D45 | −0.04391999 | −0.04391999 | −0.04405479 |
| P 值 E45 | 0.000580866 | 0.000580866 | 0.000630645 |
| 校正 P 值 G45 | **0.04879276** | **0.04879276** | **0.05297421** |

使用带连续性校正的双侧 Wilcoxon 符号秩检验及 84 倍 Bonferroni 校正，重复加入这两个蛋白即可精确复现原表。

更关键的是，同一重复计数模式还能复现第 **3、17、31、45、59、73 行**全部六组的样本数、均值和 P 值。

**影响**：FAM134A 组去重后跨过 0.05 显著性门槛。其余五组仍显著。该异常影响图 7a 对应的局部统计结论，尚不足以推翻整篇论文。

## 已排除的主要误报

| 类型 | 原表定位 | 排除理由 |
|---|---|---|
| Copy | `Suppl.Table3_accumKO_organelles` K2、CP2 | 倍数变化与线性模型系数，属于派生关系 |
| Near-copy | `Supp. Table 2_Diff_allData` G3607:G3641、AS:AT | 35 行均可验证为两次测量的均值 |
| Scale | `Sup.Table3_accuKO_violins_stats` E2、G2 | Bonferroni 校正，恰好乘 60 |
| Affine | `SuppTable 4_d0d12WTATG12PKO_all` T5347、U5347 | 原始 P 值与校正 q 值 |
| Shift | `Suppl. Table 1 ER_designation` G74、G80 | 跨膜结构整数计数 |
| Block | 补表 3 总表第 4340–4343 行与 ER 子表第 184–187 行 | 同一批蛋白的分类子集 |
| Paired | `Supp. Table 2_Diff_allData` 第 137、138 行 | 同一 ADAM10 蛋白分别归入 Cytosol 和 ER |
| RNG | `rng_hits.jsonl` | 0 个候选、0 个随机公式，仍有 14 项覆盖缺口 |

另对补齐后的全部 10 个 Excel 文件进行至少四位有效数字查重。图 2 与图 6 的共用数据、图 6c 与扩展图 4 的共用工作表，均可由实验设计和图注解释。

## 最终判断

**确认存在统计重复计数异常。** 目前证据支持分类汇总过程中发生重复加权，尚不能判断其具体形成原因或个人意图。没有确认独立实验数据造假或随机数生成。

[独立复算脚本](./workspace/results_old_top_2020_2024_batch15/B_PMC10940164/recheck.py) · [六组复算结果](./workspace/results_old_top_2020_2024_batch15/B_PMC10940164/verified.txt) · [原件哈希](./workspace/results_old_top_2020_2024_batch15/B_PMC10940164/hashes.txt)