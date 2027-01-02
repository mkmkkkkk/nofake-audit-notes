VERDICT: CONFIRMED_ANOMALY
VOICE_SUMMARY: 这篇研究寻找治疗眼部黑色素瘤的新办法，却发现对照组14只小鼠相隔三天的肿瘤大小逐只完全相同。

## 核心发现：图 6e 动物实验数据跨日重复

本地附件 7 原为空文件。从 [PMC 官方存档](https://pmc-oa-opendata.s3.amazonaws.com/PMC12283370.1/41588_2025_2222_MOESM7_ESM.xlsx) 补取后，发现两处明确异常。

**文件** `41588_2025_2222_MOESM7_ESM.xlsx`  
**工作表** `Source_Data_6e`

| 普通饮食对照组 | 原始单元格 | 完全相同 | 同期治疗组 |
|---|---|---:|---:|
| 第30天与第33天 | Q7:AD7 ↔ Q8:AD8 | **14/14** | 0/14 |
| 第41天与第43天 | Q10:AD10 ↔ Q11:AD11 | **11/12** | 2/14 |

第一处重复的全部14个原始值为：

```text
0.4752  0.385   0.33    0.5418  0.546   0.3672  0.3536
0.36    0.434   0.5632  0.4526  0.5325  0.712   0.5504
```

第二处仅 AC 列从 0.83 变为 0.776，其余有效读数全部相同。两列空值已经排除。

通过 Excel 读取和底层 XML 独立复核，确认这些都是直接存储的数值。

## 对论文的影响

论文方法声明分组后每周多次测量肿瘤，未见披露沿用前次读数。[图6e](%2FUsers%2Fmichaelmacmini%2FNoFake%2Fworkspace%2Fresults_if1_natmed_biotech_genet_batch12%2FB_PMC12283370%2Ffig6.png) 的对照组曲线也呈现对应平台。

重复可能影响肿瘤生长曲线及混合效应模型的显著性检验。需要核对原始测量记录和缺测处理，尚不能据此认定人为造假或推翻治疗效果。

## 已排除的误报

- **复制与重复块**：补表5存在共享对照，同一序列对应相同计数。
- **缩放**：补表6 N4/O4/P4 为 93/3/31，符合实验次数与重复数关系。
- **平移**：补表13 L4/M4 为 58351562/58351584，属于基因组坐标。
- **仿射与近似复制**：补表14主要涉及排名、校正概率和共用倍数变化。
- **均值与随机数**：13个均值提示未确认异常，RNG 无命中，检索预算有限。

**最终确认一项可报告异常，包含两组跨日重复证据。**

[完整独立复核报告]( /Users/michaelmacmini/NoFake/workspace/results_if1_natmed_biotech_genet_batch12/verify_codex_PMC12283370_Nat_Genet.md ) · [补取原表](/Users/michaelmacmini/NoFake/workspace/results_if1_natmed_biotech_genet_batch12/B_PMC12283370/41588_2025_2222_MOESM7_ESM.xlsx) · [逐格复核记录](/Users/michaelmacmini/NoFake/workspace/results_if1_natmed_biotech_genet_batch12/B_PMC12283370/verify.log)