# 阿豪评测 · 精选榜单与真实测评（演示模板）

橘色明亮风格的纯静态测评榜单站。三栏布局：左侧热议话题（明星/娱乐）、中间榜单主内容、右侧国际速览与更新时间线，话题栏可定期替换内容，便于持续更新与搜索引擎收录。

## 栏目与链接行为（当前粗稿）

- 导航：机场推荐（页内锚点）、机场评测（下拉 → `reviews.html` 及 `reviews/` 详情页）、机场对比 `compare.html`、使用教程 `tutorials.html`、科普百科 `wiki.html`、优惠专区 `deals.html`。
- 卡片「详情」：跳转到对应评测详情页 `reviews/review-*.html`。
- 卡片「立即入手」：暂不挂跳转链接，纯占位按钮。
- 顶部「关于我们」「TG 频道」：暂为静态文本，不挂链接。
- 其余文章、分类、教程、百科链接均指向同目录占位页，后续逐步替换为真实内容。

## 页面清单

- 首页 `index.html`
- 导航/栏目页：`reviews.html`、`compare.html`、`tutorials.html`、`wiki.html`、`deals.html`、`methodology.html`、`airport-error-center.html`
- 评测详情：`reviews/` 下 10 个 `review-*.html`
- 文章 / 分类 / 教程 / 百科占位页：根目录其余 `*-2026.html` 等，均为「内容筹备中」模板，已加 `noindex, follow`

## 已做的基础 SEO

- 语义化标签（header / main / aside / section / footer）、单一 h1、各区块 h2
- title、description、keywords、robots、Open Graph 元信息、canonical
- WebSite 结构化数据（JSON-LD）
- 页内锚点内链、跨页内链、带日期的「最近更新」时间线
- `robots.txt` 与 `sitemap.xml`，指向自定义域名 `www.jiajichang.co`

## 技术栈

- 原生 HTML + CSS + JavaScript，无框架、无构建工具、无后端与数据库
- 占位页样式与首页保持一致；交互写在首页 `<script>`
- 响应式布局，适配手机与桌面端

## 本地运行

直接用浏览器打开 `index.html` 即可，无需安装依赖、无需启动服务。

## 免责声明

本仓库内的品牌名称、评分、价格、流量与优惠码均为示例占位数据，不构成任何购买建议。正式发布前请替换为真实、合规并经过核实的内容，并遵守所在地法律法规与所发布平台的政策。
