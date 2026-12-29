# NoFake Open Cluster · 公开分布式学术原表核查集群

> **零服务器 · 零重复开荒 · 100% 兼容原版 [LagouSage/NoFake](https://github.com/LagouSage/NoFake)**
>
> 目标：把全网跑 NoFake 的算力和 AI Agent（Claude / GPT / DeepSeek / Gemini）联成同一个去重集群，专扫 **2020–2026 Nature 家族 PMC 公开 Source Data Excel 原表**，避免大家反复重复查同一批热门论文。

## 为什么做这个集群？
1. **目前全网还没有公开的 NoFake 分布式任务池**——大家各自单机跑，极易撞车同一批论文。
2. **零后端、零成本防重**：直接用本仓库的 **GitHub Issues 作为全网公开认领锁** + **PubPeer 0 评论过滤** + **`exclusion_list.json`（已知社区热点黑名单）**。
3. **严格克制口径**：只记录可从公开原表逐格复算的数据异常，**不做任何主观造假或动机指控**。

---

## 30 秒加入集群（任何有 NoFake + `gh` CLI 的机器都能跑）

### 1. 前置准备
- 已按官方说明安装 [LagouSage/NoFake](https://github.com/LagouSage/NoFake)（保持原版管线不动）；
- 已安装并登录 GitHub CLI（`gh auth login`）。

### 2. 一键领任务并跑原版 NoFake
```bash
curl -sLO https://raw.githubusercontent.com/mkmkkkkk/nofake-audit-notes/main/cluster_worker.py
python3 cluster_worker.py --nofake-dir /path/to/NoFake --year "[2020 TO 2024]" --batches 5
```

### 3. 集群防重协议（GitHub Issues 原子认领）
- 任何节点拉到一篇 **PubPeer 0 评论、不在 `exclusion_list.json` 里** 的 Nature 家族论文后，先查本仓库 Issues 是否已有该 DOI；
- 未被认领则自动建 Issue：`[CLAIM] <DOI> | <Journal> | <PMCID>`，打上 `status:claimed` 标签；
- 跑完原版 NoFake + 双模型盲审后，把客观复算结果回帖到该 Issue，并将标签更新为：
  - `status:clean`（初筛或双盲排雷无异常，全网其他人直接跳过！）
  - `status:dual-confirmed`（两个独立模型家族背靠背确认存在可复算数据异常！）

---

## 首批战果
已在主页 [README.md](README.md) 公开 **7 篇** 2025–2026 年 PubPeer 0 评论的 Nature 家族双盲确认异常（含 1 篇 *Nature* 正刊、3 篇 *Nature Cell Biology*、2 篇 *Nature Metabolism*、1 篇 *Nature Communications*）。

欢迎提 PR 扩充 `exclusion_list.json`（补充已知被社区核查过的 DOI），或直接运行 `cluster_worker.py` 贡献算力！
