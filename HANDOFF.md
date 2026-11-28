# 交接文档：个人网站 & 虚拟形象计划

> 更新于 2026-11-28（晚）。给接手这个项目的 Claude 会话看的进度汇总。
> 本仓库是公开的：这里只记录可以公开的信息。

## 1. 现状

- 线上地址：https://yunshu-xie.github.io（中文）· `/ja/`（日文）· `/en/`（英文）
- 仓库：`Yunshu-Xie/Yunshu-Xie.github.io`，推送到 `main` 后 GitHub Pages 自动部署（1～2 分钟）
- 技术：纯 HTML + CSS + 原生 JS，无构建步骤；三语页面共用 `style.css` / `script.js`
- 设计与内容约定见 [`CLAUDE.md`](CLAUDE.md)，**动手前先读**

### 已确定的设计决定
- 风格：**「体素」**（2026-11-28 由用户从三个方向中选定，取代早先的极简单栏），细节见 CLAUDE.md
- 自我介绍只用英文名 **Yunshu Xie**；身份写"东京大学法学部 四年级"
- 文案：中文由用户亲自改定（目标句已改为"不止是聊天框里的工具，而能真正长进日常的工作与生活里"）；日 / 英据此改写
- 标签：Python / 计算机视觉 / LLM 应用 / 中文・日本語・English
- 联系方式只放 GitHub，**不公开任何个人邮箱**
- 三个语言版本必须同步修改；日文用です/ます体

## 2. 待办（按建议顺序）

### A. mc-skin-generator 仓库（`Yunshu-Xie/mc-skin-generator`）
1. **测试跑不起来**：`.env.example` 含 `OPENROUTER_API_KEY`，但 `app/config.py` 的 `Settings`
   不允许多余字段 → 按 README `cp .env.example .env` 后 `pytest` 有 3 个文件收集报错
   （实测 96 项 + 3 errors，README 写 140 项）。修复：`model_config` 加 `"extra": "ignore"`
   或给 Settings 补字段；修完核对 README 里的测试数量
2. README 尚未提到 `tools/xmodel/originals.py`（原创角色立绘生成）和 `prompts/v1/xmodel_demo.json`
4. slim 已支持（PR #6），但 README 第 40 行、CLAUDE.md 第 77 行仍写着"还没有 slim"，要改
5. 该仓库最近几次提交的作者邮箱是个人邮箱，以后本地设 `user.email` 为 noreply
3. 提交邮箱：以后的提交一律用 GitHub noreply 邮箱（见第 4 节）

### B. 个人网站：更新皮肤生成器的介绍 —— 已完成（2026-11-28）
- 介绍改为 3D 回投路线，注明借鉴 BLOCK 论文（arXiv:2603.03964）
- 配图：`tools/pipeline_fig.py` 由 mc-skin-generator 的 `pipeline.png` + `demo.png` 左侧参考插画合成三语版
  （`assets/skin-pipeline-{zh,ja,en}.png`，蛇形排列，标注逐字保留原文）
- 首屏 3D 小人：用户生成的加藤惠 **slim** 皮肤（`assets/megumi-skin.png`，外层与 slim 空列已设透明），skinview3d 3.4.2
- **版权角色的边界**：项目演示可以用加藤惠（参考插画 + 皮肤，均附版权说明），这是用户的决定；
  **虚拟形象（C）仍然只用原创角色**

### C. 虚拟形象（下一阶段的主线）
- **形象**：用 mc-skin-generator 生成一个**原创角色**的皮肤（可用 `tools/xmodel/originals.py`），
  不能用任何版权角色；网站上用 [skinview3d](https://github.com/bs-community/skinview3d) 展示 3D 小人
- **问答**：DeepSeek API，模型选 `deepseek-flash`（不用 Pro）
- **后端**：GitHub Pages 是纯静态，API key 绝不能进前端 → 用 **Cloudflare Worker** 做代理：
  - key 用 `wrangler secret` 存，不进代码；`.env` 进 `.gitignore`
  - KV 限流：每 IP 每天 20～30 轮；单条回复 ≤ 400 tokens；全站每日花费封顶约 3 元
- **预算**：每年 ≤ 1000 元。按 2026-10 官方价，Flash 每轮约 0.007 元 → 约 15～20 万轮/年，
  非常宽裕；限流主要是防刷。**动手前重新查 DeepSeek 官方定价页**
- **RAG 个性化**：
  - 知识库只收 `kb/public/` 白名单目录：网站文案、各项目 README、人设问答（Q&A 形式）
  - 文档向量离线用 `bge` 系列模型预先算好；查询向量用 Cloudflare Workers AI 的免费 embedding
  - 人设资料建议用"采访"方式整理：Claude 提问 → 用户口述 → 整理成 Q&A
  - 回答语言跟随页面语言（中 / 日 / 英）
- 建议顺序：① 原创角色皮肤 + skinview3d 上网站 → ② Worker 代理与限流 → ③ 接 RAG

## 3. 隐私与安全规则（必须遵守）

- **凡进知识库或人设 prompt 的内容，一律视为公开**（提示注入可以套出）；不要依赖"请不要透露"
- 不放：邮箱、电话、住址、学籍号、生日、实时行踪、他人（家人/同学）信息、面试与保密协议内容、任何 key
- 只写概括：实习/打工经历、未来去向、家乡
- 入库前脚本扫描邮箱/电话/key 格式；Worker 返回前再用正则过滤一次
- 人设 prompt：只聊本人与项目；资料里没有就说"不知道"，不编造；页面注明"AI 扮演，回答可能有误"
- 若记录访客提问：只记问题、不记 IP，定期删除，并在页面说明

## 4. Git 约定

- 提交作者邮箱用 `214964488+Yunshu-Xie@users.noreply.github.com`
- 推送会公开发布，推送前向用户确认
