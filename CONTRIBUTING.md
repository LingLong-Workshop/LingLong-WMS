# 参与开发 · Contributing

应用逻辑和样式在 `src/index.html`，离线安装资源在 `src/pwa/`。请勿提交个人库存、浏览器草稿或构建产物。提交 PR 时请附复现步骤和测试结果。

Edit the standalone source in `src/index.html` and PWA resources in `src/pwa/`. Keep private data and build outputs out of Git. Include reproduction steps and test results in your PR.

## 本地构建与测试 · Build and test

Python 3.12

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python scripts/build.py
```

构建用临时浏览器生成两份 Excel 并验证模板和搜索。通过后在 `dist/` 生成四个附件。完整包中包含网页、许可和可选启动器。

The build uses an isolated browser to generate and check the spreadsheets and test search. The four release assets are written to `dist/` after tests pass.

## 正式发布 · Release

1. 更新根目录 VERSION（纯数字与点，无 v 前缀）和 CHANGELOG.md，合并到 main。Update VERSION and the changelog on main.
2. 在 Actions → LingLong Release and Pages → Run workflow 选择 main 和 publish。已存在的标签不会覆盖。Run publish on main for a new version.
3. check 只构建测试。redeploy 只重新部署最新正式版。Use check to build without publishing and redeploy to refresh Pages from Latest.
