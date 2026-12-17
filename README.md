# 🎬 Short Video Viral Template | 高留存爆款短视频长期模板库

> 一套**长期更新、基于学术实证与开源工程化方法**的高留存短视频创作系统。
> 融合 **arXiv / JAMS / Springer / MDPI / Frontiers / AAAI 观众行为论文**、**五大平台算法红线（抖音 / 小红书 / TikTok / YouTube Shorts / Instagram Reels）**、**4 模式万能 AI 提示词**与**本地零依赖 Python 脚本防滑走质检工具**。

---

## 📂 仓库结构

```text
short-video-viral-template/
├── README.md                     # 总览与快速开始
├── CHANGELOG.md                  # 长期版本演进记录
├── prompts/
│   └── master-prompt.md          # ⭐ 4 模式万能 AI 创作提示词（直接复制套用）
├── templates/
│   ├── niche-templates.md        # 5 大高频赛道结构模板 + 30–35s 黄金分镜表
│   └── hook-library.md           # 14 种高转化开头钩子公式库 + 烂开头黑名单
├── docs/
│   ├── research-synthesis.md     # 学术论文实证综述 + GitHub 开源工具栈地图
│   └── platform-playbooks.md     # 五大平台算法红线 + 1080×1920 安全区 + 视听规范
├── tools/
│   └── script_linter.py          # 🛠️ 零依赖 Python 脚本防滑走质检工具
├── examples/
│   └── sample-script.txt         # 示例高留存脚本（可直接用于测试 linter）
└── logs/
    └── experiment-log.md         # 发布后留存曲线诊断与长期复盘日志表
```

---

## 🚀 3 分钟快速上手

### 1. 用 AI 写一条高留存短视频脚本
打开 [`prompts/master-prompt.md`](prompts/master-prompt.md)，整段复制给任意 AI（ChatGPT / Claude / Gemini 等），填好最底部的【输入区】即可输出：
1. **5 个备选开头钩子 + 百分制打分**
2. **完整口播终稿**（带 `[Hook]` / `[Stakes]` / `[Rehook]` / `[Payoff]` / `[Loop]` 标记）
3. **逐镜分镜与 AI 视频生成 Prompt 表**
4. **平台发布包**（SEO 标题 + 前 125 字折叠线钩子简介 + 3–5 精准标签）
5. **防滑走自检报告**

支持 4 种切换模式：**从零创作 / 严厉诊断改稿 / 同体多钩 A/B 测试 / 纯 AI 视频分镜 Prompt**。

### 2. 用本地脚本质检工具检查你的文案（防滑走 Linter）
无需安装任何第三方依赖，Python 3.9+ 直接运行：

```bash
python3 tools/script_linter.py examples/sample-script.txt --target 33
```

它会基于论文与开源实证规则自动检测：
- ❌ **烂开头黑名单**（寒暄、预告废话、乞讨注意力）
- 🎯 **前 3 秒具体性（Specificity）**（是否包含数字、金额、时间、第二人称“你”）
- ⏱️ **语速与时长估算**（自动适配中英文：中文 4.5 字/秒，英文 165 WPM）
- 🎞️ **4 秒静止镜头预警**（单个节拍超过 4 秒无切镜即报警）
- 🪝 **5–8 秒 Rehook 节奏密度**（检测中段转折与悬念推进）
- 🔁 **结尾退出词预警与 Loop 循环检测**（严禁“总结一下/谢谢观看/点赞关注”）

---

## 🧠 核心底层心法（一图记住）

```mermaid
flowchart LR
    A["0:00-0:03<br/>三层强钩子<br/>首帧+口播+大字"] --> B["0:03-0:08<br/>建立赌注/背景<br/>具体数字+痛点"]
    B --> C["0:08-0:15<br/>推进 1 + Rehook 1<br/>每 2-4s 硬切"]
    C --> D["0:15-0:23<br/>升级 2 + Rehook 2<br/>0.66s 切镜峰值"]
    D --> E["0:23-0:30<br/>核心兑现 Payoff<br/>可截图干货总结"]
    E --> F["0:30-0:34<br/>无缝循环 Loop<br/>零片尾留白"]
    F -.->|"复播 >100% 完播"| A
```

---

## 🔄 如何长期迭代本仓库

1. 每发布一条视频后，在 [`logs/experiment-log.md`](logs/experiment-log.md) 记录留存曲线形态、3 秒留存 / VVSA、完播率与转发/收藏率。
2. 将实测有效的新钩子追加到 [`templates/hook-library.md`](templates/hook-library.md)。
3. 将平台最新算法变化更新到 [`docs/platform-playbooks.md`](docs/platform-playbooks.md)，并在 [`CHANGELOG.md`](CHANGELOG.md) 记录版本号。

---

## 📄 License

MIT License. 详见 [`LICENSE`](LICENSE)。
