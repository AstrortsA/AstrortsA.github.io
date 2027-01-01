# Chengyi Tang · 汤承毅

[English](https://astrortsa.github.io/) · [中文](https://astrortsa.github.io/zh/) · [发布进度](https://github.com/AstrortsA/AstrortsA.github.io/actions)

本站用 Hugo 将两套 Markdown 内容生成静态页面。默认首页为英文，点右上角的「中文 / EN」可以切换到当前页面的另一语言版本。

## 第一次修改

1. 登录 GitHub，打开 [data/profile.toml](data/profile.toml)，确认当前分支是 `main`，点击右上角的铅笔。
2. 在 `email = ""` 的引号中填入愿意公开的邮箱。保留英文双引号，留空会隐藏邮箱入口。中英文首页和简历会一起更新。
3. 点 **Commit changes**，写一句改动说明，提交到 `main`。在 [Actions](https://github.com/AstrortsA/AstrortsA.github.io/actions) 检查发布进度。等站点部署结束，刷新中英文首页并点一下链接。
4. 如果要同时编辑多个文件，可以在仓库页面按英文句号键 `.` 打开 [github.dev](https://github.dev/AstrortsA/AstrortsA.github.io)，在左侧文件树编辑，最后在「源代码管理」中一次提交并推送。

**公开范围**　仓库文件和提交历史公开可见。只上传可以公开的版本，图片先检查定位和 EXIF，PDF 先检查批注、作者信息和隐私字段。未链接的文件、草稿和后来删除的历史版本也可能被看到。

## 修改位置

| 要改什么 | 文件 |
|---|---|
| 中英文姓名、GitHub、邮箱、头像文件名 | [data/profile.toml](data/profile.toml) |
| 身份、学校、个人介绍、研究兴趣 | [英文首页](content/_index.en.md) · [中文首页](content/_index.zh.md) |
| 科研列表导语 | [英文](content/research/_index.en.md) · [中文](content/research/_index.zh.md) |
| GRAND 项目与首页摘要 | [英文](content/research/grand.en.md) · [中文](content/research/grand.zh.md) |
| 矮星系项目与首页摘要 | [英文](content/research/vida.en.md) · [中文](content/research/vida.zh.md) |
| 网页简历，含教育经历、研究经历和技能 | [英文](content/cv.en.md) · [中文](content/cv.zh.md) |
| 样式、模板、站点配置 | [CSS](assets/css/site.css) · [layouts](layouts) · [hugo.toml](hugo.toml) |

两种语言分别维护，文字不会自动翻译。Markdown 文件开头两行 `---` 之间是页面信息，之后是正文。修改正文时保留这两行。改姓名时也检查页面简介及 `hugo.toml` 中的站点标题。

### 换照片、加简历或报告

- **照片**　进入 [static/images](static/images)，用 Add file → Upload files 上传一张方形照片，例如 `portrait.jpg`。再将 `data/profile.toml` 中的 `portrait` 改为 `"portrait.jpg"`。留空时显示天文台插画。
- **简历**　进入 [static/files](static/files)，上传 `cv-en.pdf` 或 `cv-zh.pdf`。对应语言的首页和简历页自动显示 PDF 入口。导航里的 CV 仍指向网页版，可直接打印或另存为 PDF。更新 PDF 时保持原文件名。
- **报告**　上传可公开的 PDF 到同一目录，在对应项目开头的两行 `---` 之间增加 `report: report-en.pdf`，文件名与上传的保持一致。另一语言可用另一个文件。
- **项目图**　上传到 `static/images/`。设置 `image: figure.png`、`alt: 图中展示的内容` 和 `caption: "图注及来源"`。照片可加 `photo: true` 让版面裁切，带坐标轴的科研图省略此项以完整显示。正文额外插图可写 `![说明](/images/figure.png)`。

### 新增一项研究

在 [content/research](content/research) 下同时新建 `example.en.md` 和 `example.zh.md`，把 `example` 换成同一个简短的英文路径名。两份文件一起提交。将下面的示例翻译或改写到各自的文件中。

```markdown
---
title: "项目名称"
context: "项目类别或合作背景"
description: "用一两句话说明研究问题与结果。"
weight: 30
featured: true
---
## 研究问题

## 方法与分工

## 主要结果与局限

## 下一步

## 参考文献
```

- `featured: true` 会在首页展示，改成 `false` 后仍在科研列表展示。按 `weight` 从小到大排列。摘要、图和标题都从项目文件读取。
- 例如上面的两份文件会生成 `/research/example/` 和 `/zh/research/example/`。简历中的经历需单独更新。
- 行内公式写成 `$E_{\mathrm{em}}$`，独立公式用两行 `$$` 包住。Hugo 在构建时生成 MathML。文献引用可写成 `[Qu et al. (2025)](https://doi.org/10.1093/mnras/staf1586)`，也支持 Markdown 脚注。
- 注明模拟与观测的区别、本人分工、原论文工作及未来计划。加入结果时写清样本、单位和评价条件。

## 本地预览与发布

在本地仓库根目录执行。开始编辑前先同步网页端的更新。

```bash
git switch main
git pull --ff-only
bash scripts/hugo.sh server --bind 127.0.0.1
```

打开 [英文预览](http://127.0.0.1:1313/) 和 [中文预览](http://127.0.0.1:1313/zh/)。保存文件后会自动刷新，按 Ctrl+C 结束预览。脚本在 Linux x86-64 上按需下载并校验 Hugo 0.152.2，工具保存在本地的 `.tools/`。其他系统可安装[同一版本](https://github.com/gohugoio/hugo/releases/tag/v0.152.2)，运行 `hugo server`。

以下以修改两份首页为例。只添加本次要公开的文件。终端推送需要本机已登录 GitHub，有未同步的远程修改时先检查差异，避免强制推送。

```bash
bash scripts/hugo.sh --minify --panicOnWarning --cleanDestinationDir
python3 scripts/check.py
git status --short
git add content/_index.en.md content/_index.zh.md
git diff --cached
git commit -m "Update homepage introduction"
git push origin main
```

[发布流程](.github/workflows/ci.yml) 从 `main` 构建网页，检查双语配对和站内链接，再更新 `gh-pages`。只在 `main` 修改源文件，直接编辑生成的网页会被下次发布覆盖。

### 排查与修正

- 发布失败时点开 Actions 中红色的步骤，检查文件名大小写、缺少的图片或 PDF、未配对的语言版本、开头字段中的英文冒号和引号。修好后再次提交。
- 如果只改错一句话，在 GitHub 打开该文件的 **History**，找到上次正确的内容，复制回当前文件再提交。整次改动需要撤销时，本地先用 `git log --oneline` 核对提交，再用 `git revert 提交号` 生成撤销提交并推送。
- 页面似乎没变时，先确认站点部署完成，再强制刷新浏览器。

## 资源说明

- 首页天文台为 AI 辅助生成的装饰插画。射电足迹是说明原理的示意图，未使用事件数据。
- 玉夫座矮星系照片来自 [ESO](https://www.eso.org/public/images/eso1536a/)，按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 使用，页面按版面裁切。保留图片时请保留署名与来源。
- 英文字体使用 Inter 和 Source Serif 4，许可文件随字体保存在 [static/fonts](static/fonts)。
