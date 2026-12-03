<div align="center">

# ⚡ Nowcoder 2026 Local OJ

**面向 2026 牛客暑期多校训练营（第 1～10 场，128 题）的零依赖本地判题机与全流程刷题工作台**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![C++](https://img.shields.io/badge/C%2B%2B-17%20%2F%2020-00599C?style=flat-square&logo=cplusplus&logoColor=white)](https://isocpp.org/)
[![Problems](https://img.shields.io/badge/Problems-128%20(10%20Rounds)-22c55e?style=flat-square)](#题库覆盖总览)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-38bdf8?style=flat-square)](#快速开始)
[![License](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](./LICENSE)

*离线刷多校 · 单题 PDF 阅读 · 128 题专属标程对拍 · 一键推送 CP Editor / CPH · 自动同步 Obsidian*

</div>

---

## ✨ 为什么做这个项目？

刷牛客暑期多校补题时，经常遇到以下痛点：
- 无法在线提交或网络受限，想在本地直接编译、测样例、跑对拍；
- 整场 PDF 动辄二三十页，在题面、题解、标程、编辑器之间来回切换极其打断思路；
- 写完代码想对拍，但每道题都要临时手写合法的随机数据生成器（树、图、凸包、强制在线……）非常耗时；
- 刷完题后，补题进度和错因总结散落各处，难以沉淀到个人知识库。

**Nowcoder 2026 Local OJ** 用 **纯 Python 标准库 + 原生 HTML/CSS/JS（零第三方依赖）**，将 **题面阅读、样例评测、官方标程随机对拍、榜单过题数、IDE 联动、Obsidian 补题记录** 整合进一个开箱即用的本地 IDE 工作台。

---

## 🚀 核心特性

| 模块 | 能力亮点 |
| --- | --- |
| **⚖️ 本地判题引擎** | 支持 **C++20 / C++17 (`g++ -O2`)** 与 **Python 3**，精准返回 `AC / WA / TLE / RE / CE`、毫秒级耗时与 Unified Diff。 |
| **⚔️ 128 题专属标程对拍** | 内置全部 10 场 **128 份官方标程** 与 **128 份专属 Python 随机数据生成器**（严格覆盖树、DAG、连通图、凸包、强制在线等约束），遇到反例立即停止并展示 Diff。 |
| **📄 单题题面 & 官方题解** | 左右可拖拽分栏（Split Pane），支持单题切分 PDF 阅读，一键切换 **中文题面 / 官方题解 / 标程源码**。 |
| **📊 榜单与过题数** | 顶部题号栏实时展示每题官方 **AC 人数**，一眼区分签到题、铜/银牌题与防 AK 题。 |
| **🚀 一键推送到 IDE** | 内置 **Competitive Companion** 协议，一键将当前题目与全部样例推送到 **CP Editor / VS Code (CPH) / CLion**。 |
| **💾 补题记录 & Obsidian 同步** | 记录每题状态（`已补题` / `待复盘`）、AC 代码与思路笔记，切题自动恢复，并实时同步生成 Obsidian Markdown 补题进度表。 |

---

## 🧭 推荐刷题工作流

```text
  ┌─────────────────────────────────────────────────────────────────────┐
  │                     Local OJ (http://127.0.0.1:8765)                │
  │  1. 看过题数选题  ──▶  2. 左栏读单题中文题面  ──▶  3. 一键推送到 IDE   │
  └──────────────────────────────────┬──────────────────────────────────┘
                                     │ Competitive Companion 协议
                                     ▼
                       ┌───────────────────────────┐
                       │   CP Editor / VS Code     │
                       │  4. 写代码 & 本地过样例     │
                       └─────────────┬─────────────┘
                                     │ 粘贴代码 / ⌘+Enter
                                     ▼
  ┌─────────────────────────────────────────────────────────────────────┐
  │  5. ⚔️ 标程对拍（官方标程 + 本题专属随机生成器跑 20~200 组）            │
  │  6. 💾 一键保存补题记录  ──▶  自动同步到 Obsidian 知识库               │
  └─────────────────────────────────────────────────────────────────────┘
```

---

## ⚡ 快速开始

### 环境要求
- **Python 3.10+**（仅使用标准库，无需 `pip install`）
- **g++**（支持 C++17 / C++20，macOS 推荐 `brew install gcc`）
- *可选*：`poppler`（`pdftotext` / `pdfseparate` / `pdfunite`，仅在需要本地切分单题 PDF 时使用）

### 1. 克隆仓库并启动
```bash
git clone https://github.com/liangqianxing/nowcoder-2026-local-oj.git
cd nowcoder-2026-local-oj
python3 server.py
```

启动后在浏览器打开：**http://127.0.0.1:8765**

如需指定端口：
```bash
LOCAL_OJ_PORT=9000 python3 server.py
```

### 2. （可选）生成单题切分 PDF
为保持仓库轻量，单题 PDF 文件默认位于 `.gitignore` 中。将 10 场官方中文题面与题解 PDF 放入上级目录 `2026牛客暑期多校训练营/` 后，执行：
```bash
python3 build_problems.py
```
脚本会自动按题号切分出全部单题题面与单题题解 PDF。

---

## 📚 题库覆盖总览

全部 10 场共 **128 题**，官方标程、专属对拍生成器与榜单数据 **100% 覆盖**：

| 场次 | 题号范围 | 题数 | 官方标程 | 专属对拍生成器 | 官方样例 | 过题最多 Top 3 |
| :---: | :---: | :---: | :---: | :---: | :---: | --- |
| 第 01 场 | `A` – `L` | 12 | ✅ 12/12 | ✅ 12/12 | ✅ 12/12 | A (1582), E (1578), F (1135) |
| 第 02 场 | `A` – `N` | 14 | ✅ 14/14 | ✅ 14/14 | ✅ 14/14 | M (1607), N (1449), B (1023) |
| 第 03 场 | `A` – `M` | 13 | ✅ 13/13 | ✅ 13/13 | ✅ 13/13 | K (1563), L (1414), A (1033) |
| 第 04 场 | `A` – `L` | 12 | ✅ 12/12 | ✅ 12/12 | ✅ 12/12 | I (1298), B (933), D (561) |
| 第 05 场 | `A` – `N` | 14 | ✅ 14/14 | ✅ 14/14 | ✅ 14/14 | N (1530), K (1390), L (892) |
| 第 06 场 | `A` – `L` | 12 | ✅ 12/12 | ✅ 12/12 | ✅ 12/12 | H (1489), D (1108), G (986) |
| 第 07 场 | `A` – `M` | 13 | ✅ 13/13 | ✅ 13/13 | ✅ 13/13 | K (1386), L (1357), G (1096) |
| 第 08 场 | `A` – `M` | 13 | ✅ 13/13 | ✅ 13/13 | ✅ 13/13 | I (1388), G (1282), B (1063) |
| 第 09 场 | `A` – `L` | 12 | ✅ 12/12 | ✅ 12/12 | ✅ 12/12 | B (1437), H (1348), I (1133) |
| 第 10 场 | `A` – `M` | 13 | ✅ 13/13 | ✅ 13/13 | 手动 / 对拍 | A (1130), L (1060), K (778) |
| **合计** | — | **128** | **128/128** | **128/128** | **115/128** | — |

---

## ⌨️ 快捷键与交互提示

- `⌘ + Enter` / `Ctrl + Enter`：在代码编辑器中直接运行当前模式评测（样例评测或标程对拍）
- `Tab`：代码编辑器内插入 4 空格缩进
- **拖动中间分隔条**：自由调整左侧 PDF 题面与右侧代码区的宽度比例

---

## 🗂️ 项目结构

```text
.
├── server.py             # 本地 HTTP 服务、路由分发、IDE 推送与 Obsidian 同步
├── judge.py              # 编译、限时运行、输出比对、Unified Diff 与标程对拍引擎
├── index.html            # 深色 IDE 风格单页工作台（可拖拽分栏 / 快捷键 / Toast）
├── build_problems.py     # 单题 PDF 切分与官方样例提取工具
├── stds/                 # 第 01～10 场全部 128 份官方标程
└── data/
    ├── scoreboard.json   # 10 场 128 题题目名称与通过人数统计
    ├── records.json      # 本地补题记录（运行后自动生成）
    └── round01~round10/
        ├── gens/         # 128 份专属 Python 3 随机数据生成器
        ├── samples/      # 提取的官方样例 JSON
        ├── statements/   # 切分后的单题中文题面 PDF（.gitignore）
        └── editorials/   # 切分后的单题官方题解 PDF（.gitignore）
```

---

## 🔌 HTTP API 一览

| 方法 | 路径 | 说明 |
| :---: | --- | --- |
| `GET` | `/api/contests` | 获取全部 10 场题库元数据（题号、题名、过题数、标程路径、PDF 路由） |
| `GET` | `/api/samples?round=01&pid=A` | 获取指定题目的官方样例列表 |
| `GET` | `/api/gen?round=01&pid=A` | 获取指定题目的专属 Python 随机数据生成器 |
| `GET` | `/api/std_code?rel=...` | 查看官方标程源码 |
| `GET` / `POST` | `/api/records` | 读取 / 保存补题记录，并同步到 Obsidian |
| `POST` | `/api/judge/cases` | 运行多组自定义/官方样例评测 |
| `POST` | `/api/judge/std` | 编译官方标程并运行手动输入 + 随机生成器对拍 |
| `POST` | `/api/push_cph` | 通过 Competitive Companion 协议推送题目与样例到本地 IDE |

---

## 📄 License

本项目基于 [MIT License](./LICENSE) 开源。题面、题解与官方标程版权归原出题方及牛客网所有，仅限个人学习与训练使用。
