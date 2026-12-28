![LingLong WMS · 小小仓库，井井有条。一个 HTML 管库存，一份 Excel 带走整个仓库。](.github/assets/hero-zh.webp)

<p align="center"><img src=".github/assets/features.svg" width="536" alt="单文件不到 1 MB · 最多 6 级库位 · 每份 Excel 最多 50,000 格 · 可离线使用"></p>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<p align="center"><strong><a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest">最新发行版</a></strong> · <a href="https://linglong-workshop.github.io/LingLong-WMS/">在线体验</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-WMS.html">下载单文件</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-WMS.zip">完整下载包</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-Template.xlsx">下载模板</a> · <a href="https://github.com/LingLong-Workshop/LingLong-WMS/releases/latest/download/LingLong-Delta.xlsx">下载增量模板</a></p>

# LingLong WMS · 玲珑仓库

朋友（小新）送了我一个几块钱的零件盒，里面还附了一张空白标签纸。

往格子上贴「100Ω、0603、±1%」有点挤。哪天换个零件，还得重新贴。我想，**能不能只给格子贴个编号，把里面装了什么交给 Excel 记？**

这就是玲珑仓库的起点。

<p align="center">
  <img src=".github/assets/first-parts-box.webp" width="600" alt="朋友（小新）送的蓝色零件盒，上面放着一张空白标签纸"><br>
  <em>为了省下反复写标签的麻烦，我写了一个仓库管理系统。</em>
</p>

## 试着找一颗电阻

用浏览器打开单文件版 HTML。首次启动时选「恢复示例仓库」，进入「库存管理」，搜 `100Ω 0603`。点一下地图上亮起的格子，就能看到库位号和剩余数量。

## 从一个零件盒，到一间仓库

只有一个盒子，按实物填好行数和列数就能开始。后来添了盒子、装了货架，再逐级往上扩展。

| 你的收纳空间 | 可以这样建 |
| --- | --- |
| 一个零件盒 | 行 → 列 |
| 一排收纳盒 | 容器 → 行 → 列 |
| 一间工作室 | 货架 → 容器 → 行 → 列 |
| 分区仓库 | 库区 → 货架 → 容器 → 行 → 列 |
| 多个仓库 | 仓库 → 库区 → 货架 → 容器 → 行 → 列 |

前四级都能改名。比如把「货架 → 容器」改成「房间 → 抽屉」，找东西时就能按家里的习惯来。最后两级固定为行和列，每个容器可以有自己的尺寸。

## 每天用得上的功能

- **看图找料**　按实物布局显示库位。精简地图看全局，完整地图看规格。容器可以单独折叠，也能一键收起。
- **贴标扫码**　选几个格子或整个容器，用标签机或 A4 纸打印 Code 128 条形码、二维码或纯编号。出入库可以手输，也可以连续扫码。
- **缺货补货**　按数量或目标库存比例设置预警，直接导出采购清单。用完的零件可以保留原位，也能筛选后批量释放。
- **查操作流水**　开启记录后，可以追溯出入库、移库、库存调整和批量删除，按需导出或归档。

## 一份 Excel，带走整个仓库

每个分类都有自己的工作表。电阻记阻值、封装和精度，衣服记款号、颜色和尺码。批量改库存时，下载增量模板，填好新增、更新、删除、入库或出库指令，核对预览后再执行。

换电脑时，导出完整 Excel，再用玲珑打开。库位、库存、偏好设置和已记录的流水都在里面。

> 本机草稿不会自动写回 Excel。临时模式下，刷新或关闭前请先导出并确认下载成功。

## 我们希望有一天，你会离开玲珑

也许你和我们一样，从一个零件盒开始。我们希望玲珑能陪你开起第一间工作室，管好第一座仓库。也希望你的生意越做越大，大到有一天，你需要一套更强大的 ERP 系统。

到那时，你手里的那份 Excel 就是新系统的起点。文件没有加密，离开玲珑也能直接查看和编辑。你不用向我们申请取回数据，也不用为此付费。

迁移时，核对好新系统的字段，就可以用现有库存建立期初账。历史流水能否一并导入，取决于新系统。留好原工作簿和已归档的日志，往后每一笔有记录的变动，依然有据可查。

**我们希望你留下来，是因为玲珑好用。也希望你离开时，和第一次打开它一样简单。**

## 让你常用的 AI 帮忙

偏好设置里有三组可复制的提示词。拍下收纳盒，让 AI 帮你规划行列；拍下物料标签，整理成增量表；或者把旧库存表迁移到玲珑模板。你来选择 AI 工具，核对结果后再导入。日常使用无需连接 AI。

## 开发与参与

[构建与贡献](CONTRIBUTING.md) · [更新日志](CHANGELOG.md) · [源代码](src/)

单文件版无需构建，浏览器打开就能用，无需账号或服务器。[网页版](https://linglong-workshop.github.io/LingLong-WMS/) 支持安装到主屏幕。切换使用方式前，先导出 Excel，再到新入口打开。

欢迎在 [Issues](https://github.com/LingLong-Workshop/LingLong-WMS/issues) 里分享你的收纳场景。反馈问题时，请附上浏览器版本、复现步骤和预期结果。截图和表格尽量使用示例数据。

## 许可与致谢

玲珑仓库采用 **[GPL-3.0-only](LICENSE) + [商业授权](COMMERCIAL.md)** 双许可模式。

个人和企业都可以按 GPLv3 使用，包括商业用途。对外分发时，请遵守 GPLv3 的许可、声明和对应源码要求。如需将玲珑集成到闭源产品中对外交付，可另行洽谈商业授权。

感谢那位送我零件盒的朋友（小新）。也谢谢 [pako、sax-js、JsBarcode、Lucide 等开源项目的作者](THIRD-PARTY-NOTICES.md)，让一个小小的 HTML 文件能读写 Excel、打印标签，还能离线工作。

---

<p align="center"><strong>Built with curiosity, powered by AI.</strong><br>
始于一个几块钱的零件盒，献给每一个热爱折腾的人。<br>
Designed by 玲珑工坊 · Made in Shenzhen</p>
