VERDICT: CONFIRMED_ANOMALY
VOICE_SUMMARY: 这篇论文用迷你胰腺分辨慢性胰腺炎和胰腺癌，关系到癌症早发现。源数据显示生长实验把重复孔当独立样本，还有三孔读数完全相同。

# PMC13661236 核查报告（调查员 A / Claude，盲核）

- 论文：Multi-stromal organoid co-culture modelling reveals epithelial-fibroblast heterogeneity in pancreatic cancer and pancreatitis，*Nat Cell Biol* 2026，DOI 10.1038/s41556-026-02057-w
- **结论**：NoFake 列出的命中（copy / scale / affine / block 等）均属良性。真正的问题在 NoFake 没读到的源数据文件 MOESM19 中，集中于 Extended Data Fig. 5C。
- **严重程度**：中等偏低。主要是统计独立性和数据处理披露问题，不动摇全文主线，也不能据此推断造假或个人意图。

## 0. 材料缺口

本地 inbox 中 MOESM5/10/12/14/17/19 下载被截断，MOESM3/6/18 为 0 字节，所以初筛没有覆盖源数据。我从出版社补下了这 9 个完整文件，未改动 inbox，副本和脚本在 `workspace/results_batch8/evidence_claude_PMC13661236/`。

MOESM19（Source Data）SHA-256：`30f9b059bf96af3916e68dfdfda757ee114135c36df633ca92deadbabd697148`

## 1. 主要异常：ED Fig. 5C 把技术重复孔当作独立样本（已确认）

**位置**：`41556_2026_2057_MOESM19_ESM.xlsx`，工作表 `ED Figure 5`，A18:BB60；统计见 `Exact P or q values` 的 `ED5C_Pval_Prism_CPrevision` 段。

| 组 | 图和图注写的 n | 源表列 | 检验实际用的 n |
|---|---|---|---|
| N（正常） | 4 | B:Q，16 列 | **16** |
| P（胰腺炎） | 5 | S:AK，19 列 | **19** |
| PDAC（癌） | 5 | AM:BB，16 列 | **16** |

- ED Fig. 5B 图注写明每个实验重复含 "four technical replicates"，方法也写 "four measurements of the organoid area per condition"。16/19/16 正是孔数。
- 用 120 h（第 60 行）的全部孔复算 Dunn 检验，Z = 2.496 / −3.413 / −6.052，与作者的精确 P 表一致。图上的 0.0132、0.001、<0.0001 因此确实来自孔级 n。
- PDAC 图注写 n=5，但源表 16 列按每组 4 孔只够 4 组，缺 1 组数据或 n 写错。

**影响**：按列序每 4 孔取均值，P 组缺的 1 孔在 5 种位置都试过：

| 比较 | 作者的未校正 P（孔级） | 组级 Dunn 未校正 P |
|---|---|---|
| N vs P | 0.0126 | **0.17–0.23** |
| N vs PDAC | 0.00064 | **0.085–0.10** |
| P vs PDAC | 1.4×10⁻⁹ | 0.0019–0.0025（仍显著） |

- 正文 "P organoids grew more slowly" 相对正常类器官的部分失去显著性支持（Mann–Whitney 为 0.063–0.11）；相对癌类器官的部分仍成立。
- 误差棒也被压窄：PDAC 在 120 h 的 SEM，孔级约 1.60，组级约 3.41。
- 限制：源表没有标孔属于哪一株，"连续 4 列为一组"是依列序和数值聚类的推断。但 n=16/19/16 与图注不符是直接事实，不依赖该推断。

## 2. 同一图中，不同孔的读数逐位相同（已确认，原因未说明）

`ED Figure 5` 工作表，PDAC 组：

| 时间 | 单元格 | 数值 |
|---|---|---|
| 96 h | AQ52 = AR52 = AS52 | **15.2615939** |
| 99 h | AQ53 = AR53 = AS53 | **15.860372** |
| 87、90、93 h | AT49 = AT50 = AT51 | **11.5895796** |
| 108、111 h | AT56 = AT57 | **13.2577338** |

- 三孔前一时点（93 h）为 15.376 / 15.590 / 12.334，后一时点（102 h）为 16.262 / 17.764 / 18.099，彼此不同，只在中间两点完全重合。
- 归一化面积在三个孔中连续两次 7 位以上小数全同，不像独立测量，更像补值或沿用旧值。全文未见插补说明。
- 影响：只涉及曲线中段。检验用的是 120 h，P 值不受影响。

## 3. 次要疑点（需作者说明，单独不足以定性）

1. **Fig. 5c，PSC 数量倍数**：`Figure 5` 工作表 B4 = B6 = B7 = **2.793**，10 个 "biological replicates" 中有 3 个相同。去掉重复值后 P vs Mono 为 0.00016、P vs PDAC 为 0.010，结论不变。
2. **ED Fig. 7G，Csf3**：`ED Figure 7` 工作表 S80 = T80 = **449.407**（PDAC-CM + IgG 组，n=4）。同两列的 Il6（69.815/76.12）、Cxcl1（50.281/43.81）、Il1a、Lif 都不同，可能是单格误贴。
3. **ED Fig. 7H，Lif**：第 64 行两次技术重复几乎相同，如 H/K = 5.52/5.519、I/L = 8.8/8.792、P/S = 14.32/14.32。成对差异中位数为 0.85%，而 Csf3、Il6、Cxcl1、Il1a 为 29%–87%。图注已披露 "n=3 … in two technical replicates"，但检验仍按 n=6 计算。
4. **对照复用未注明**：ED Fig. 10E 的 PSC 对照（`ED Figure 10` B4:D11）与 ED Fig. 7K（`ED Figure 7` D48:E55 等）的 8 个基因数值相同。ED Fig. 10C 的 PDAC Epcam（1/2.632/2.074）和 ED Fig. 10D 的肝组织值也见于 ED Fig. 7L–M。样本名相同，属合理共用，但图注没写。
5. **MOESM6 登记**：GBKC16.3b 出现两次，胶原值为 17.5149 和 16.138，两值都计入 ED Fig. 2F 中分化组（`ED Figure 2` B105、B95）。GBKC8.2c 高分化值在 MOESM6 为 52.0215，在源表 C95 为 53.8129。

## 4. 已排除的命中

| 命中 | 判定 |
|---|---|
| scale：各 GSEA 表 `p.adjust` 与 `qvalue` 成固定比例 | 校正算法的派生列 |
| copy/block：MOESM13 两张 DEG 表 21128 行相同 | 只有基因注释和 DESeq2 共用的 `baseMean` 全同；log2FC、lfcSE 相同数为 0 |
| affine：log2FC 与 lfcSE 近似线性 | 低表达基因收缩估计的产物 |
| DEG 第 20963 与 20996 行相同 | 两个 5S rRNA 拷贝（n-R5s114 / n-R5s101），计数相同 |
| copy：MOESM11 top20 与 top50 | 同一排名的子集 |
| MOESM15 `REACTOME_PSC_PDACvsP` 第 4、5 行 | 两条通路命中的基因集合相同 |
| paired_row（20 项） | 富集表和标志基因表中的 P 值并列或归零 |
| mean_as_point（1 项） | 落在 DEG 的 `padj` 列（第 13458 行），偶然接近 |
| MOESM12 两张热图表 | 同一矩阵的完整版和精简版 |
| `Figure 8` 18–22 行与 `ED Figure 10` 25–29 行相同 | Fig. 8 没有 qPCR 图，是源表残留 |
| Fig. 2B 与 ED Fig. 2F 胶原值相同 | MOESM6 注明 "Main and ED"，同一批肿瘤 |
| RNG 0/0/3 | 0 个随机数候选，3 项为覆盖缺口 |

## 5. 覆盖范围

- 已查：MOESM19 各图工作表中有效数字不少于 4 位的 4498 个数值，做了跨图精确重复检查；补下的 MOESM3/5/6/10/12/14/17/18 做了表内列间重复检查，未见新的可疑重复。MOESM12、MOESM10 的大表仅查精确重复。
- 未查：显微图像、免疫印迹的图像复用，以及 GEO 原始测序数据。

## 6. 建议向作者提出的问题

1. ED Fig. 5C 为何图注写 n=4/5/5，检验却用 16/19/16？请提供孔与类器官株的对应表，并按株重新检验。
2. PDAC 第 5 个重复的数据在哪里？
3. 96 h、99 h 三孔同值是否为插补？方法是什么？
4. Fig. 5c 的三个 2.793 和 ED Fig. 7G 的两个 449.407 是否为录入错误？
