VERDICT: CONFIRMED_ANOMALY
VOICE_SUMMARY: 这篇论文研究细胞如何给储存的糖打标签，关系到空腹时身体如何供能。两种细胞实验的36个数据完全重复，其中一张图与原表对不上。

## 独立复核结果

**确认一项实质性异常：扩展图 6c 和 6h 的源数据整块重复。**

文件 `41586_2026_10548_MOESM5_ESM.xlsx`

两个工作表 `ED Fig 6c` 和 `ED Fig 6h` 的 **A2:D10，全部36格、原始精度、排列顺序完全一致**。直接读取 Excel 底层 XML 再次确认，无公式。

| 列 | 6c 处理组 | 6h 处理组 | 两表第2行相同数值 |
|---|---|---|---:|
| A | Ctr | Ctr | 4.79632427 |
| B | Baf | Tak | 12.4310011 |
| C | Rapa | Mandi | 23.8824962 |
| D | BafandRapa | TakandMandi | 51.7478275 |

### 为什么无法用共享对照解释

论文 PDF 第26–27页图注明确说明：

- **6c** 使用 HeLa 细胞，药物处理24小时。
- **6h** 使用 SKOV3 细胞，TAK243预处理30分钟后加入另一种药物4小时。
- 两者均声明3次独立重复，每次3次技术重复。

即便排除对照组，剩余 **27/27个处理组读数仍然完全相同**。

### 对论文结论的影响

刊出的两张图明显不同。源表数值与6c吻合，但6h联合处理组在图中接近零，源表中位数却为25.926161，高于单药组的17.9683773，变化方向相反。

**现有源数据无法复核6h的抑制效果及其 P = 0.0001。**

可能是整理附件时误贴了另一张表。目前证据足以确认数据披露错误，尚不足以认定故意造假。

### 其他筛查结果

已直接检查两份Excel、77张工作表、235万余个符合有效数字条件的数值格，以及 `hits.jsonl`。

- copy、block、record 主要涉及共用质谱标准和时间轴。
- near_copy、scale、affine、shift 的主要候选属于仪器坐标或质谱特征。
- 15项成对重复集中在质谱特征统计表，未发现增加独立样本量的证据。
- 未发现均值冒充样本点。RNG无命中，但原筛查存在覆盖上限。

**最终保留1项确认异常。**

[完整独立报告](/Users/michaelmacmini/NoFake/workspace/results_if1_nature_2025_2026_batch5/B_PMC13345935/report.md) · [36格逐项证据](/Users/michaelmacmini/NoFake/workspace/results_if1_nature_2025_2026_batch5/B_PMC13345935/36cells.csv) · [论文原图](/Users/michaelmacmini/NoFake/workspace/results_if1_nature_2025_2026_batch5/B_PMC13345935/fig.png)

