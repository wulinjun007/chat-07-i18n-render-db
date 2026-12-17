# -*- coding: utf-8 -*-
# name, fit40, collab30, run20, maint10, status, 可移植机制, 备注（星标/提交/许可从 samples/raw-info.json 读）
REPOS = [
 ("chenglou/pretext", 36, 26, 16, 9, "实测通过", "prepare() 一次分段测宽，layout() 纯算术出行数：不触发 DOM 回流就能批量判断「放不放得下」", "t1 在箱内 Chromium 里与 DOM 实测逐条对比：4160 条行数 4102 条一致；不一致的 58 条来自长单词拆分策略不同"),
 ("unicode-org/cldr", 34, 24, 14, 9, "实测通过", "复数类别、货币和日期格式的统一数据源", "经 Node 内置 ICU 78.3（CLDR 48.0）实测：阿拉伯语 6 类复数、泰语佛历年份、越南盾后置符号都按 CLDR 输出"),
 ("microsoft/playwright", 26, 26, 18, 10, "实测通过", "用真实浏览器批量跑测量页，并用 CDP 读出实际命中的字体", "本站 t1/t5 的测量和页面检查都靠它（playwright-core 1.66.0）"),
 ("tryggvigy/pseudo-localization", 30, 24, 14, 8, "实测通过", "没有译文时先用加长的伪文本测布局；bidi 策略模拟从右到左", "实测把英文加长 14%–33%，低于真实德语按钮的 32%–69%"),
 ("unicode-org/icu", 30, 22, 14, 9, "源码或文档可见", "Intl API 背后的格式化与断行实现", "浏览器和 Node 都内置，本站通过 Intl 间接使用，没有单独构建"),
 ("formatjs/formatjs", 30, 24, 12, 8, "源码或文档可见", "ICU MessageFormat：把复数、性别、数字格式写进一条消息里，避免字符串拼接", "仓库根目录没找到许可证文件；npm 包 intl-messageformat 声明 BSD-3-Clause（已安装，未单独测）"),
 ("i18next/i18next", 26, 24, 12, 10, "源码或文档可见", "按命名空间加载译文，缺失键回退", "生态最大之一；本站不需要运行时框架"),
 ("lingui/js-lingui", 26, 24, 12, 10, "源码或文档可见", "从源码抽取消息到目录文件，带上下文注释给译者", "对应 Android 文档里「给译者写上下文」的建议"),
 ("WeblateOrg/weblate", 22, 24, 14, 7, "源码或文档可见", "译文的审核状态（待翻译 / 需修改 / 已审核）和检查项（如长度超限）", "GPL-3.0；只借「审核状态分栏」思路"),
 ("projectfluent/fluent.js", 26, 22, 12, 7, "源码或文档可见", "让译者自己处理复数和语法变化，而不是由开发者拼句子", "最近提交 2026-01，更新放缓"),
 ("MohammadYounes/rtlcss", 24, 22, 12, 10, "源码或文档可见", "把左到右的 CSS 自动翻转为右到左", "本站只测文字方向；整套组件镜像可用它做"),
 ("mozilla/pontoon", 22, 24, 12, 8, "源码或文档可见", "译者在上下文里看译文，并有审核者批准流程", "BSD-3-Clause"),
 ("unicode-org/icu4x", 24, 20, 12, 9, "源码或文档可见", "可裁剪数据的轻量国际化库，适合嵌入式/车机", "Unicode-3.0 许可；对车机场景值得关注（推断）"),
 ("harfbuzz/harfbuzz", 22, 18, 14, 9, "源码或文档可见", "字形整形：泰语、阿拉伯语的组合与连写", "浏览器内部已在用；离线测量时才需要单独调"),
 ("adobe/react-spectrum", 20, 20, 12, 10, "源码或文档可见", "React Aria 的国际化组件：日期、数字输入自动适配语言与方向", "Apache-2.0"),
 ("opentypejs/opentype.js", 20, 18, 10, 10, "源码或文档可见", "在 JS 里读字体文件、取字形宽度", "适合没有浏览器的离线估算"),
 ("foliojs/fontkit", 18, 18, 10, 10, "源码或文档可见", "字体解析与排版度量", "同 opentype.js"),
 ("unicode-org/message-format-wg", 20, 18, 10, 7, "源码或文档可见", "MessageFormat 2.0 规范", "规范仓库，许可为 Unicode 自定义条款"),
 ("notofonts/noto-cjk", 18, 16, 8, 5, "待核验", "覆盖中日韩的开源字体", "根目录没找到许可证文件（字体通常为 OFL，未逐一核验）；最近提交 2024-09"),
 ("go-playground/universal-translator", 14, 14, 8, 8, "源码或文档可见", "Go 服务端按 CLDR 规则做复数", "后端生成文案时可参考"),
]
PORT = ("chenglou/pretext", "最值得移植的是 Pretext 的「prepare 一次、layout 纯算术」：把每条字符串的分段宽度缓存下来，之后换任何容器宽度都不用再碰 DOM。用到组件库的 CI 里，可以在没有浏览器截图的情况下先筛出会截断的字符串，再只对可疑条目跑真实浏览器。前提是 CSS 也设 overflow-wrap: break-word，否则会出现本站那 58 条不一致。")
EXCLUDED = []
