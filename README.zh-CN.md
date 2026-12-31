<div align="center">

<img src="docs/assets/hero-banner.svg" alt="Dual-Brain Orchestrator" width="100%" />

<p>
  <a href="https://github.com/titicheck/dual-brain-orchestrator/releases/tag/v2.2.1"><img src="https://img.shields.io/badge/release-v2.2.1-2ea44f?style=flat-square&logo=github" alt="Release v2.2.1" /></a>
  <a href="https://github.com/titicheck/dual-brain-orchestrator/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/titicheck/dual-brain-orchestrator/test.yml?branch=main&style=flat-square&logo=githubactions&logoColor=white&label=tests" alt="Tests" /></a>
  <a href="skills/orchestrator/scripts/sync_memory.py"><img src="https://img.shields.io/badge/python-3.10%2B%20stdlib%20(zero%20deps)-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+ Stdlib" /></a>
  <a href="plugin.json"><img src="https://img.shields.io/badge/antigravity-pure--skill-6E56CF?style=flat-square" alt="Antigravity Pure-Skill" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="License MIT" /></a>
</p>

<p>

[English](README.md) | **简体中文**

</p>

<p>
  <a href="#为什么需要-dual-brain">为什么需要 Dual-Brain</a> ·
  <a href="#功能与作用全面对比">全面对比官方</a> ·
  <a href="#什么时候用哪个">选型建议</a> ·
  <a href="#核心能力一览">核心能力</a> ·
  <a href="#基准测试与成本拆解">基准测试</a> ·
  <a href="#进阶省费最佳实践">控水位最佳实践</a> ·
  <a href="#快速开始">快速开始</a>
</p>

</div>

> [!TIP]
> **一句话总结：** 让**任何 Antigravity 单模型会话**都能拥有 Plan-and-Execute 双脑编排能力——通过让前沿模型 `Trunk Session` 常驻 KV-Cache 热缓存进行规划与验收，每次执行拉起全新无状态 `Execution Subagent`，实现 **34%–84% 额度节省**、**~95% 缓存命中**、**约 1% 极低子代理压缩率（613 次派发实测 1.14%）**，且**零第三方运行时依赖**。

---

## 为什么需要 Dual-Brain

![Architecture Comparison](docs/assets/architecture-vs-official.svg)

在同一会话线程内直接热切换模型（`前沿模型 -> 轻量模型 -> 前沿模型`），每次切换都会击穿当前 KV-Cache 前缀（**69.7%–75.1%** 的 token 变成冷计算），导致上下文膨胀至 **264K** 均值，每 **44–58 步**就被迫冻结压缩一次（耗时 **69–89s**）。

**Dual-Brain Orchestrator** 用严格的无状态隔离闭环（`N_max = 1`）从物理上根除缓存震荡：

1. **零写盘、热缓存 `Trunk Session`（左脑）：** 通过 `Read-Discipline` 只读调研（**读取字节直降 53%**），KV-Cache 长期稳定在 **94.7%–96.9%**，全程不直接改写工作区文件。
2. **无损 `Living Memory Window`（`37–436 ms`）：** 纯 Python 标准库脚本（`sync_memory.py`）仅从当前未压缩活动纪元导出 `< 40 KB`（`<= 750` 行）分页快照，绝不向历史页塞入过期 `<plan>` 正文或冗余工具输出。
3. **无状态 `Execution Subagent`（右脑，`orchestrator-model:`）：** 每次派发 `~3.9s` 全新冷启动，可锁定 `invoke_subagent.Model` 实时枚举中的任意非 `Orchestrator` 模型（如 `Gemini Helium (High)` 或 `flash`），不带规划期确认偏误，单阶段执行自包含五段 `<plan>`（基线 **119K–131K** / 长波次 **173K–195K**），并受校准防死锁气囊保护。
4. **Tier-1 足迹核验：** `Trunk Session` 将每份返回的 `<report>` 视为不可信外部输入，仅通过轻量 `git status --short` / `git diff --stat` 核验真实改动后决策推进或收尾。

---

## 功能与作用全面对比

全面、诚实地对比 **Dual-Brain Orchestrator** 与 Antigravity **官方原生 Orchestrator** 的 13 个核心工程维度：

| 对比维度 | Dual-Brain Orchestrator（`v2.2.1`） | 官方原生 Orchestrator |
|---|---|---|
| 🎯 **1. 模型覆盖与产品定位** | 适用于**任意** Antigravity 单模型会话——即使你选用的前沿模型尚未内置官方原生 Orchestrator，也能无缝解锁双脑 Plan-and-Execute。 | 仅限宿主官方预配置开放的特定内置模式（`Orchestrator (Neon)` / 内置规划模式）。 |
| 🧠 **2. 架构与 KV-Cache 物理机制** | 物理拆分左脑 `Trunk Session`（前沿模型，零编辑）与右脑无状态 `Execution Subagent`（`N_max = 1`）。左脑缓存命中率达 **94.7%–96.9%**，跨模型切换缓存失效趋近于 **~0%**。 | 单线程内同框热切换模型，每次切换都会打断 KV-Cache 前缀（每次切换 **69.7%–75.1%** 未命中；整段命中率降至 **89.2%**）。 |
| 💰 **3. 额度与成本效率** | 同任务较纯前沿单模型省 **43%–48%**（`$56.3` vs `$98.1` `1x`；`$88.6` vs `$171.8` `2x` 压测视角）；长会话与实盘核心省 **31%–34%**（`$66.2–$68.1`）；第 2 轮起连续微调省 **45%–84%**。 | `1x` 平价视角仅省 **7%**（`$91.0`）；在 `>200K` `2x` 分层压测视角下仅省 **1%**（`$169.8` vs `$171.8`），切换缓存重算几乎吞噬了 Flash 单价优势。 |
| ⚡ **4. 压缩频率与流式稳定性** | 子代理平均上下文 **119K–131K** 且 **0 次**压缩（`v2.0.1`–`v2.0.2` 基线；累计 **613** 次现网派发仅 **7 次**压缩 = **1.14%**、重型波次 **173K–195K**），每千步冻结 **3.5m** vs **17.9m**，**0 次**流式超时。 | 平均上下文 **264K**（`65% >200K`），每 **44–58 步**压缩冻结一次（每次 **69–89s**），长会话实测出现 **31 次**流式重试/超时。 |
| 🔍 **5. 规划与执行相互校验** | 全新冷启动的子代理没有“自己规划自己批准”的确认偏误，修改前先校验 `<plan>` 假设；`Trunk` 将 `<report>` 视为不可信数据进行足迹复核。 | 同线程执行直接继承规划期先入为主的偏误，缺少独立视角交叉验证。 |
| 🔒 **6. 执行模型治理（`orchestrator-model:`）** | 按目标工作区静态 `orchestrator-model:` 精确锁定 `invoke_subagent.Model` 实时 `enum` 中**任意非 `Orchestrator` 模型**（忽略兄弟工作区与插件 `rules/`；两阶段终值校验；跨目标不同模型默认拆波次，同工作区/耦合冲突 fail-closed 中止；对话口头请求绝不覆盖）。 | 支持 App/CLI 全局选择 Executor（仅限 4 个内置模型白名单），无法按代码仓库静态覆盖。 |
| 🗂️ **7. 记忆继承与回退隔离** | `Living Memory Window`（`pages/page_*.md`）通过 `cmd_reset` `-1` 水位线精准隔离 UI 回退取消，并保持活动纪元干净紧凑。 | 依赖单条线性长对话历史，多轮开发后易受宿主有损压缩截断影响。 |
| 🛡️ **8. 防死锁气囊与故障自愈** | **三层防死锁气囊：** 基于 `1,724` 条实测命令标定的 `NotificationTimeoutSeconds`（`60 / 180–300 / 600–1200s`）、Windows 多进程禁止 `-c`/stdin 管道、`2880s` 外层看门狗，以及配额/API 异常自动 Active-Child Teardown（取消看门狗 + kill + reset）自愈。 | 依赖宿主通用生命周期管理，缺少面向长命令死锁的量化超时档位、Windows 多进程防卡死护栏及异常中止后的自动状态清理。 |
| 📏 **9. 读盘纪律与命令所有权** | 内置 `Read-Discipline`（通过按行切片与只读同步投影使左脑读盘字节直降 **53%**）与严格的会话级 `Command Ownership`（后台任务未终态绝不提前交卷）。 | 单线程内缺乏显式的读盘体积纪律与同步只读提取约束。 |
| 🤝 **10. 全局兼容性与正交隔离** | 对官方原生 `Orchestrator`（暴露 `exit_plan_mode` / `enter_plan_mode`）与 `/swarm` **无条件自动退让**；纯问答零开销；与 `research`、`code-review`、`Isolated Subagent` 严格正交零干扰。 | 作为宿主内置模式，通过会话模型/模式选择器直接切换启用。 |
| 💬 **11. 非阻塞并行讨论与缓存保活** | `bind` 后左脑 `Trunk Session` 立即回到空闲态：右脑异步执行期间可随时纯问答、研讨架构或推演下一波次（零 CLI/写盘开销），顺带自然保活非平稳 KV-Cache TTL（常态 **~50–60 分钟**；曾观测 `Dec 11–15` 临时缩至 `~15m` 并于 `Dec 16–18` 恢复）；写操作仍严格串行（`N_max = 1`）。 | 单线程执行锁死整条对话；任务跑动期间想提问或讨论架构只能等待完成或强行中断。 |
| 🎨 **12. 实时画布体验与首轮微改** | ⚠️ *（诚实短板）* 子代理在独立窗口执行，主聊天画布无法实时内联流式展示 diff；全新空会话第 1 轮极小 `1–2` 行修改有约 `$0.04–$0.07`（`+25–40s`）固定派发成本。 | ✅ **首轮微改与画布交互更优：** 直接在主对话画布流式渲染实时代码 diff，并拥有宿主原生交互式规划卡片（`exit_plan_mode`）。 |
| 📦 **13. 运行时体积与跨端接缝** | 运行态仅 **8 个白名单文件**、全局引导规则 `< 1 KB`、**零第三方依赖**（仅 `Python 3.10+` 标准库），宿主适配层已隔离至 `harnesses.md` 便于未来扩展 Codex / Claude Code。 | 深度耦合于 Antigravity 客户端二进制发布周期，不可跨端复用。 |

---

## 什么时候用哪个

| ✅ 优先使用 **Dual-Brain Orchestrator** | ⚡ 优先使用 **官方原生 Orchestrator** |
|---|---|
| 进行**多波次工程实现、跨文件重构、深度排障或第 2 轮起的连续微调**，希望稳定节省 **34%–84% 额度**。 | 非常看重**在主聊天画布实时查看内联代码 diff**，或需要使用宿主原生的 `exit_plan_mode` 交互规划卡片。 |
| 当前偏好的前沿模型**尚未获得**官方原生 Orchestrator 入口。 | 在**全新空白会话**里只改 **1–2 行**极小代码，不希望承担首次拉起子代理的启动开销。 |
| 需要**按项目仓库锁定静态执行模型**（复杂核心库用 `orchestrator-model: Gemini Helium (XHigh)`，常规项目用 `Gemini Helium (High)` 或 `flash`）并将子代理压缩率保持在极低水平（**~1.1%**）。 | 当前模型本身已运行在官方原生 `Orchestrator` 模式下（Dual-Brain 会自动安静退让，无需任何手动关闭！）。 |

---

## 核心能力一览

- **无状态全新品派发（`N_max = 1`）：** 每次执行波次都启用干净的新 `Execution Subagent`，完整保留 `~8.6–8.8 KB` 的 `<plan>` 精度，从架构上消灭 `10 KB / N` 压缩截断与长线程漂移。
- **三层防死锁气囊：**
  - *内层命令超时气囊：* 基于 `1,724` 条真实执行命令量化标定的 `NotificationTimeoutSeconds`（探测 `60s`、单测 `180–300s`、重型套件 `600–1200s`），触发超时后仅单次检查 `manage_task(Action="status")`，杜绝空转轮询。
  - *Windows 多进程防卡死守卫：* 严禁在 Windows 下通过 `-c` 或 `stdin` 管道运行 `multiprocessing` / `ProcessPoolExecutor`，统一改用带 `if __name__ == "__main__":` 守卫的 `<ArtifactDir>/scratch/` 自清理脚本。
  - *外层看门狗（`2880s` / `48 分钟`）：* 在 `bind` 时同步挂载 `TimerCondition=<conversationId>` 一次性看门狗作为防死锁气囊（在常态 `~50–60 分钟` TTL 下顺带为超长波次保活），对称清理并自动丢弃过期定时器。
- **配额异常自愈与防重入抢救：** 遇到配额或 API 报错时自动取消看门狗、销毁卡在 `"idle"` 的异常子代理并 `reset` 状态，确保下一轮立即可恢复；`§4` 异常恢复先扫描子代理 `transcript.jsonl` 防止重复执行非幂等 `commit` / `push`。
- **左脑 `Read-Discipline`：** 严格在 `sync` **之前**完成只读调研，优先使用按行切片与同步只读数据投影，在零外部依赖的前提下将左脑读盘字节降低 **53%**。
- **纯标准库零依赖：** 仅由 `SKILL.md`、两份协议参考文档和 `sync_memory.py` 组成（`Python 3.10+` 标准库，`37–436 ms` 极速同步，完整兼容 `\n` / `\r\n` / 裸 `\r` JSONL fail-closed 解析）。

---

## 基准测试与成本拆解

![Same-Task 3-Way Cost Breakdown](docs/assets/cost-breakdown-3way.svg)

*以每 1,000 工程步（约 `1.48M` 输出 token）在**自然自动压缩（未使用主动手动 `/compact`）**条件下归一化对比：纯单模型每步都按前沿单价计费；官方原生在传统/压测 `>200K` `2x` 分层计费视角下因切模型冷缓存重算几乎抵消 Flash 优势（`$169.8` vs `$171.8`）；Dual-Brain 将左脑（`Trunk`：`$36.6` 1x / `$65.6` 2x）与右脑（无状态 `Flash`：`$19.7` 1x / `$23.0` 2x）彻底隔离，实测总花费直降 **43%–48%**。（注：现行生产前沿档位采用 `512K` 统一定价，无 `>200K` `2x` 阶梯加价；右图用于直观展示高上下文切换失效的放大效应。）*

![Dual-Brain vs Official Benchmark](docs/assets/benchmark-vs-official.svg)

<details>
<summary>实测样本规模与研究档案链接</summary>

- **实测样本：** `281` 条基线轨迹（`17,414` 步）、`314` 次真实官方原生模型切换、`220+` 次核心无状态派发（`7,150` 核心步）、`19` 场干净 `v2.0.x` 左脑水位标定会话（`7,240` 步、`513` 次派发），以及全仓 `v2.0.0`–`v2.0.8` 审计（`4,894` 条会话、`44,375` 去重人类推理步、累计 `613` 次派发、`262` 次耗时分布、`1,724` 条命令计时与 `Dec 14–19` `1,756` 次 TTL 跳变探针）。
- **现网无状态表现（自然自动压缩基准）：** `v2.0.1`–`v2.0.2` 基线核心缓存命中率 **94.7%–95.5%**（左脑峰值 **96.9%**）、右脑平均上下文 **119K–131K**（`0.0% >300K`）、**0 次**子代理压缩、**0 次**流式超时，每千步核心花费 **`$68.1` vs `$98.1`**（省 **31%**）。在全部 **613 次累计 `v2.0.0`–`v2.0.8` 派发**中，共发生 **7 次子代理压缩（1.14%）**、重型多小时波次均值 **173K–195K**（冻结 `3.5m` vs `17.9m`/千步），且实测 `Dec 11–15` 服务端 TTL 曾临时收缩（`~50m -> ~15m`）并于 `Dec 16–18` 完全恢复至 `~50–60 分钟`。
- **已归档研究档案：**
  - [.scratch/archive/research/03-ab-benchmark-and-kv-cache-telemetry.md](.scratch/archive/research/03-ab-benchmark-and-kv-cache-telemetry.md) — 同任务 A/B 基准与切换缓存失效实测
  - [.scratch/archive/research/05-production-telemetry-ttl-and-lifecycle-audit.md](.scratch/archive/research/05-production-telemetry-ttl-and-lifecycle-audit.md) — 生产环境 TTL 与生命周期审计
  - [.scratch/archive/research/06-v2-stateless-benchmark-and-pareto-evaluation.md](.scratch/archive/research/06-v2-stateless-benchmark-and-pareto-evaluation.md) — `v2.0` 无状态基准与 10 场景帕累托评估
  - [.scratch/archive/research/11-v1-to-v205-archived-telemetry-and-negative-results.md](.scratch/archive/research/11-v1-to-v205-archived-telemetry-and-negative-results.md) — `v1.x -> v2.0.5` 归档遥测与负结果记录
  - [.scratch/archive/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md](.scratch/archive/research/14-v207-ticket27-deadlock-airbags-chamber-audit.md) — `v2.0.8` 防死锁气囊、TTL 曲线与 `1,724` 命令量化审计
  - [.scratch/archive/research/15-trunk-watermark-and-manual-compact-calibration.md](.scratch/archive/research/15-trunk-watermark-and-manual-compact-calibration.md) — `19` 场左脑水位标定、手动 `/compact` 回放（再省 `30%–36.5%`）与分母悖论
  - [.scratch/archive/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md](.scratch/archive/research/16-v205-to-v208-full-telemetry-ttl-recovery-and-helium-model-audit.md) — `613` 次全仓遥测、`Dec 11–18` TTL 波动与恢复、`Gemini Helium` 21 项实测矩阵与 `CogPrism R1` 审计

</details>

---

## 全局启用兼容性与安全边界

全局配置一次即可——仅在安全边界内自动介入，其余场景完全透明、零干扰：

| 会话 / 功能模式 | 全局启用时的行为 | 干扰与额外开销 |
|---|---|---|
| **官方原生 `Orchestrator`**（暴露精确小写 `exit_plan_mode` / `enter_plan_mode` 的 `Orchestrator (Neon)` / 内置规划模式） | 无条件自动退让 | **零干扰**（不调用 `sync_memory.py`，不派生执行子代理） |
| **`/swarm` 多代理协作** | 检测到非单模型工作流（含无头 fork worker）后静默退让 | **零干扰**（与 `/swarm` 和平共存） |
| **纯问答 / 只读代码审查** | 直接在 `Trunk Session` 内直答 | **零开销**（零 CLI 调用、零写盘、零子代理） |
| **其他原生子代理**（`research`、`code-review`、插件 worker、`Isolated Subagent` 及计划内切片） | 严格正交隔离执行 | **零注入** `Living Memory Window`，完全不受 `orchestrator-model:` 影响 |

---

## 快速开始

### 1. 安装（`v2.2.1` 纯 Skill 包）

**方式一：下载 Release 运行时压缩包（推荐）：**
前往 [Releases v2.2.1](https://github.com/titicheck/dual-brain-orchestrator/releases/tag/v2.2.1) 下载 [`orchestrator-v2.2.1.zip`](https://github.com/titicheck/dual-brain-orchestrator/releases/download/v2.2.1/orchestrator-v2.2.1.zip)（精准包含 `8` 个运行态白名单文件），解压至 `~/.gemini/config/plugins/orchestrator`。

**方式二：Git 克隆：**

```bash
git clone https://github.com/titicheck/dual-brain-orchestrator.git ~/.gemini/config/plugins/orchestrator
```

*（也可使用 `agy plugin install <path>`、将 `skills/orchestrator` 复制到 skills 目录，或在任意未配置会话中直接输入 `/orchestrator` 以内置默认 `flash` 档位运行。从本开发仓同步本地插件至 `~/.gemini/config/plugins/orchestrator` 时，仅复制运行态白名单 `plugin.json`、`README.md`、`README.zh-CN.md`、`CHANGELOG.md` 与 `skills/orchestrator/`，即可零警告通过 `agy plugin validate --strict`。）*

### 2. 全局启用（`< 1,000` 字节）

将以下片段写入共享规则文件 `AGENTS.md` 或全局 `~/.gemini/GEMINI.md`（日常项目无需任何单独配置）：

```markdown
## Orchestrator

仅在由人类发起的顶层单模型会话（含上下文压缩后）中，且未暴露精确小写 `exit_plan_mode`/`enter_plan_mode`、非 `/swarm` 流程时，于规划或执行涉及文件/状态修改与外部副作用的任务，或处理已绑定 `Execution Subagent` 回报时加载 `orchestrator`（`SKILL.md`）。绑定执行子代理模型严格锁死为静态 `orchestrator-model:` 规则（口头请求绝不覆盖，解析与 fail-closed 校验规则见 `SKILL.md`）。

orchestrator-model: flash
```

### 3. 目标工作区 / 全局模型覆盖（可选）

优先级（从高到低）：当前目标工作区 `<RULE[...]>`（无目标工作区时跳过；忽略兄弟工作区与插件 `rules/` 块）> 全局 `~/.gemini/GEMINI.md` 直写（位于 `@[...]` 之后）> `@[...]` 导入的共享规则 > 内置默认 `"flash"`（对话口头请求绝不覆盖）。须为代码块外独立成行的 `orchestrator-model: <value>`（空值或格式错误在阶段 2 fail-closed 中止）；两阶段校验仅对最终胜出值比对实时 `invoke_subagent.Model` 枚举（排除 `Orchestrator` 虚拟模式；枚举不可用/空或终值为空/非法/被排除时 fail-closed 中止）。跨目标生效模型不同时默认拆分为串行单目标波次；同工作区多块冲突或强制耦合派发时 fail-closed 中止：

```markdown
orchestrator-model: Gemini Helium (High)
```

---

## 进阶省费最佳实践

![Manual /compact Payback Curve](docs/assets/compact-watermark-payback.svg)

由于 `Trunk Session`（左脑）只沉淀高信噪比的架构决策、五段 `<plan>` 契约与精炼 `<report>` 结论（零工具刷屏与文件全文噪声），手动 `/compact` 的语义保真度远高于官方原生单线程，且压后上下文回涨极慢。

基于 `19` 场干净 `v2.0.x` 左脑会话（`7,240` 步、`513` 次派发；见[完整标定研究文档](.scratch/archive/research/15-trunk-watermark-and-manual-compact-calibration.md)），触发 `/compact` 的水位越高，单次压缩净收益越呈单调递增（`150K` 为 `+$0.046`，越过 `>= 200K` 后从 `+$0.136` 升至 `250K` 的 `+$0.226`、`300K` 的 `+$0.316`、`400K` 的 `+$0.496`，热跑仅需 **`3.3–6.0` 步**即可回本）。因此以下仅给出**开放式最低下限**，既非封闭区间、也绝不设硬性上限：

- **避免在 `<= 100K` 过早压缩：** 每次 `/compact` 需支付固定税（约 `7,946` 高价输出 token + `~30.1K` 压后冷载，合计约 `$0.18–$0.24`），在 `<= 100K` 触发即使紧接一次冷启动依然净亏（`-$0.044` 至 `-$0.080`）。
- **`>= 150K` 盈亏平衡下限（离席前规则）：** 只要上下文达到 `>= 150K`（热跑 `8.1` 步即回本）且准备离席超过 `45 min`，离开前按一次 `/compact`，即可将整场缓存命中率推至 **`95.95%`** 并立省 **`-14.4%`** 左脑花费。
- **`>= 200K` / `>= 250K+`（Antigravity 原生 UI 上下文进度条 `>= 40%–50%`）开放式黄金高收益区间：** 只要水位跨越 **`>= 200K`**（尤其是 **`>= 250K+`** 及更高水位）且正值阶段里程碑收尾，主动 `/compact` 均有高额且单调递增的正回报（**无上限**，`200K -> 400K` 单次冷启动保护净赚 `+$0.136 -> +$0.496`，热跑 `3.3–6.0` 步即回本）；`19` 场全量回放可将左脑花费再砍 **`31.7%–36.5%`**（`$511.33–$475.07` vs `$748.40`）、绝对未命中 token 直降 **`-33.3%`**，彻底避开仅占 `1.7%` 步数却吃掉自然基准 **`43.6%`** 未命中输入的 `>= 200K` 高水位冷启动。

> **缓存命中率分母悖论：** 在水位跨越 `>= 200K` / `>= 250K+` 后将臃肿的 `300K–500K` 缓存读（`2,033.6M` 总提示词）主动压回 `30.1K` 压后底座（总提示词降至 `842.1M–1,012.9M`），虽然因分母腰斩使表面 `Hit%` 略降为 `93.0%–93.8%`（对比自然基准 `95.6%`），但绝对未命中 token 降至 **`59.1M–63.0M`**、真实账单直接再省 **`-31.7%` 至 `-36.5%`**。

---

## 局限性与诚实边界

- **服务端隐式 KV-Cache TTL 物理机制（非平稳）：** 常态下谷歌后端隐式 KV-Cache TTL 约为 **`~50–60 分钟`**（`Dec 16–18` `10–60m` 冷启动率仅 `0%–14%`，`>60m` 升至 `77.8%`），但服务端存在非平稳波动（曾观测到 `Dec 11–15` 临时收缩至 `~15 分钟`）。本插件将外层看门狗保持在 **`2880s`（`48 分钟`）** 作为防死锁气囊（常态下顺带为超长波次自然保活，避免短定时误唤醒）；若准备离开超过 `30 分钟` 或在大阶段切换前，建议主动执行一次 `/compact`（可将冷重载开销直降 `~90%`；本插件刻意拒绝自制心跳保活，实测净负收益）。
- **目前仅支持 Antigravity（Codex / Claude Code 暂未适配）：** 当前版本专门绑定 Antigravity 原生工具链（`invoke_subagent`、`manage_subagents`、`schedule`、`transcript*.jsonl`）。**Codex**（`spawn_agent`）、**Claude Code**（`Agent`）等其他客户端适配器**尚未实现**（客户端隔离边界即为宿主无关的 [execution-protocol.md](skills/orchestrator/references/execution-protocol.md) 与 Antigravity 专属的 [harnesses.md](skills/orchestrator/references/harnesses.md) 的文件切分）。
- **宿主物理交互天花板：** 执行期间主聊天画布无法实时内联展示子代理代码 diff；不支持执行中途不取消/不等待的软性 `[plan review due]` 中断；本地常驻 daemon / dev server 不能跨单次派发存活。
- **全新空白会话首轮 1–2 行微改固定开销：** 在全新空会话中修改极小的 `1–2` 行，会承担一次固定的 `sync` + `SPAWN_NEW` + `[plan review]` 调度成本（约 `$0.04–$0.07`、`+25–40s`）；从第 2 轮起（会话上下文 `>= 2.8 KB`）立即开始净省额度。

---

<details>
<summary>架构细节、自动化测试与实机验证清单（Seam 2B）</summary>

### 包结构

- [skills/orchestrator/SKILL.md](skills/orchestrator/SKILL.md) — `Trunk Session` 控制循环、准入闸门、三路入站路由、`Read-Discipline`、规划与 `[plan review]`。
- [skills/orchestrator/references/execution-protocol.md](skills/orchestrator/references/execution-protocol.md) — 与宿主解耦的单阶段 `Execution Subagent` 执行协议。
- [skills/orchestrator/references/harnesses.md](skills/orchestrator/references/harnesses.md) — `# Antigravity Runtime Bindings`（`invoke_subagent`、`manage_subagents`、`schedule`、`sync_memory.py` CLI），与宿主无关的 `execution-protocol.md` 物理隔离。
- [skills/orchestrator/scripts/sync_memory.py](skills/orchestrator/scripts/sync_memory.py) — 零依赖 Python 3 标准库 CLI（`check-origin`、`sync`、`bind`、`reset`；`37–436 ms`）。

### 自动化测试

```powershell
py -3 -m unittest discover -s tests -v
```

*（POSIX 系统：`python3 -m unittest discover -s tests -v` — 自动化契约与单元测试，覆盖编码规范、防伪造路由、分页性能、防死锁气囊及文档一致性。）*

### `Seam 2B` — Antigravity 实机冒烟验证清单

1. **无条件退让原生 Orchestrator**：在暴露精确小写 `exit_plan_mode` / `enter_plan_mode` 的 `Orchestrator (Neon)` / 内置规划会话中，确认原生同线程热切换完整运行且零 `sync_memory.py` 调用或派生 `Execution Subagent`。
2. **防递归、压缩后纯问答与三路路由**：确认 `check-origin` 将子代理（`"SUBAGENT"` / `"UNKNOWN"`）保持为单阶段、压缩后纯问答零 CLI/写盘、非绑定子代理回复留在 `Trunk Session`。
3. **静态模型锁与连续性**：确认共享规则与 `/orchestrator` 仅作用域目标工作区 `<RULE[...]>` 与 `<RULE[user_global]>`（忽略兄弟工作区与插件 `rules/`），仅对最终胜出 `orchestrator-model:`（如 `Gemini Helium (High)`、`pro` 或默认 `"flash"`）做实时枚举校验，在枚举不可用/空、终值为空/非法/被排除或同工作区/耦合冲突时 fail-closed 中止，跨工作区不同模型自动拆分为串行单目标波次，且 Approve-First / 中途取消 / `[plan review]` 跨压缩连贯。
4. **正交原生子代理**：确认 `Isolated Subagent`（`research`、`code-review`、插件 worker）与计划内子代理零 `Living Memory Window` 注入，且不受 `orchestrator-model:` 影响。

### 文档与开源协议

- [CHANGELOG.md](CHANGELOG.md) | [GLOSSARY.md](GLOSSARY.md) | [docs/adr/](docs/adr/0001-unified-subagent-report-return-into-plan-review.md) | [.scratch/archive/research/](.scratch/archive/research/06-v2-stateless-benchmark-and-pareto-evaluation.md) | [LICENSE](LICENSE)

</details>
