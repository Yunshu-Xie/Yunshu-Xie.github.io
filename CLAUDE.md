# 个人网站（GitHub Pages）

Yunshu Xie 的个人主页，计划部署到 `Yunshu-Xie.github.io`。

## 约定
- 技术：纯 HTML + CSS + 原生 JS，无构建步骤（GitHub Pages 直接托管）
- 文件：`index.html`（内容）· `style.css`（样式，所有颜色/字体在 `:root` 变量里）· `script.js`（主题切换、3D 皮肤预览）· `assets/`（图片、`fonts/` 自托管字体、`vendor/` skinview3d）· `tools/pipeline_fig.py`（生成三语流程图，需要旁边克隆 mc-skin-generator）
- 风格「体素」（2026-11-28 起，用户选定，替代早先的极简单栏）：深色为主 + 浅色变体；配色取自首屏皮肤（`--sakura` 樱粉、`--sky` 天蓝）；首屏右侧是 3D 走路小人；分节编号 + 像素阶梯线、像素切角面板、像素时间线、页脚像素地层；背景是淡网格 + 光晕 + 稀疏像素点。用户不喜欢太极简，要有设计感但不要 AI 模板味（改设计前用 frontend-design skill 自查）。不用 emoji；必须同时支持浅色/深色和手机端（≤760px）、减少动态效果
- 语言：中文 `index.html`、日文 `ja/index.html`、英文 `en/index.html` 三个版本共用 style.css / script.js；改内容时三个版本要同步修改
- 本地预览：`python3 -m http.server 8000` → http://localhost:8000
- 改完 UI 后在浏览器里截图自查（桌面 + 手机宽度、浅色 + 深色）
- 身份：Yunshu Xie（谢云舒），东京大学法学部四年级；自我介绍部分只用英文名
- 隐私：不在网站上公开个人邮箱；git 提交用 GitHub noreply 邮箱
- 不要编造经历或成果；不确定的内容先问用户
- 文案：中文是用户亲自定稿的（偏书面、带四字格和典故、**不喜欢短句**，两个句号或分号之间要有一定长度）；改中文先问用户，日文（です/ます）和英文按各自习惯改写而非逐句硬翻
- 进度与下一步：见 `HANDOFF.md`
