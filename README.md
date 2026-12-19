# shawfee.github.io

张肖飞（Xiaofei Zhang）个人学术主页源码，由 GitHub Pages 发布：<https://shawfee.github.io/>。

- 中文版：`index.html`（<https://shawfee.github.io/>）
- English version：`en/index.html`（<https://shawfee.github.io/en/>）

## 结构

```
index.html              中文首页（由脚本生成）
en/index.html           英文首页（由脚本生成）
assets/css/style.css    样式表（白底 + 深蓝强调色，现代学术简约）
assets/favicon.svg      站点图标（ZX 字母标）
scripts/build_site.py   内容数据与生成脚本（改内容只改这里）
.nojekyll               跳过 Jekyll 处理，纯静态直接发布
```

## 修改内容

全部文字、论文、著作、项目、课程清单都集中在 `scripts/build_site.py` 的数据表中，中英各一份，改一处两页同步生成：

```bash
python scripts/build_site.py   # 重新生成 index.html 与 en/index.html
git add -A && git commit -m "..." && git push
```

## 发布

仓库名 `shawfee.github.io` 是 GitHub 用户站点仓库：推送到默认分支 `main` 后，Pages 自动启用并从根目录发布。无需构建步骤，无需 Actions。

## 说明

- 邮箱：zhangxf568@foxmail.com（2026-12 确认；旧的 126 邮箱已停用，不在页面显示）。
- 英文页的中文论文题名、刊名为参考译文，页内已加注说明。
