# 个人网站（GitHub Pages）

Yunshu Xie 的个人主页，计划部署到 `Yunshu-Xie.github.io`。

## 约定
- 技术：纯 HTML + CSS + 原生 JS，无构建步骤（GitHub Pages 直接托管）
- 文件：`index.html`（内容）· `style.css`（样式，所有颜色/字体在 `:root` 变量里）· `script.js`（主题切换、入场动画）· `assets/`（图片）
- 风格：排版驱动的极简单栏（参考 Brittany Chiang / Paco Coursey 一类开发者主页），不用卡片、阴影、胶囊按钮、emoji；主色 `--accent` 只用于少量强调；必须同时支持浅色/深色主题和手机端（≤600px）
- 语言：中文 `index.html`、日文 `ja/index.html`、英文 `en/index.html` 三个版本共用 style.css / script.js；改内容时三个版本要同步修改
- 本地预览：`python3 -m http.server 8000` → http://localhost:8000
- 改完 UI 后在浏览器里截图自查（桌面 + 手机宽度、浅色 + 深色）
- 身份：Yunshu Xie（谢云舒），东京大学法学部四年级；自我介绍部分只用英文名
- 隐私：不在网站上公开个人邮箱；git 提交用 GitHub noreply 邮箱
- 不要编造经历或成果；不确定的内容先问用户
- 进度与下一步：见 `HANDOFF.md`
