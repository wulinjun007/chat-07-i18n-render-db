# chat-07-i18n-render-db

多语言组件验收数据库

10 种语言 × 10 类界面文本，在真实浏览器里量宽度、数行数、查溢出，并把「谁翻的、谁审过、实际怎么渲染」分成三栏记录

- 在线：https://wulinjun007.github.io/chat-07-i18n-render-db/
- 报告：report.md
- 箱内测量：`cd trials && npm i && (node serve.mjs .. 47107 &) && node t1_measure.mjs`

生成站点：`python3 _gen_site.py`

页面为 Apple keynote 风格的单页：实测宽度舞台、关键发现 bento、10×10 热力图、实时验收台（浏览器内测量 + CSV / JSON 导出）、仓库评分与验证记录；无外部请求、无外部字体。

Pages 只从 gh-pages 分支根目录发布。代码与原创文本 MIT；vendor/pretext 为 MIT（chenglou/pretext）。译文未经母语审核。
