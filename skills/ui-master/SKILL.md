---
name: ui-master
description: 设计、制作或改进网页和应用界面。能把粗糙的页面打磨得精美，调整布局、字体、留白、配色和交互，做出可操作的版本并验证电脑和手机上的效果。只问设计词汇时不改页面。
---

# 把界面做得好看、好用

从现有 ui-master 选取网页设计、交互和实测部分。附 [Impeccable 设计参考](THIRD_PARTY_NOTICES.md) 和本地检查工具。

1. 先确定使用者打开页面要完成的那件事。看现有页面、截图和真实文字。遇到模糊要求，先找出能观察的问题。只给截图时可以提修改方案，说明哪些还要看代码。
2. 先看 [基本要求](references/impeccable/craft-floor.md)。工具页看 [操作界面](references/impeccable/operate.md)，文章看 [阅读界面](references/impeccable/mode-read.md)，手机适配看 [尺寸变化](references/impeccable/adapt.md)。这些文档提供设计方法，其中原项目的命令、机器路径和工具不必照搬。
3. 按需求决定改动幅度。局部微调保留现有风格。用户要重新设计时，从页面用途和受众出发确定视觉方向，保留原有内容和功能。处理粗糙的页面时，用同一份真实内容比较改前和改后。
   - 先看第一眼应该看到什么。参考 [布局](references/impeccable/layout.md) 和 [排版](references/impeccable/typeset.md)，重新安排主次、对齐、字重、行距和留白。
   - 参考 [配色](references/impeccable/colorize.md) 和 [精修](references/impeccable/polish.md)，统一颜色、图标、边框与按钮细节。让主要操作容易找到，文字清楚。用改前、改后的同一画面说明取舍。
   - 按钮写明动作。完成、空白、出错时说明发生了什么和接下来能做什么。支持触摸、键盘、清晰焦点和足够大的点击区域。
4. 用户要方案就给方案，要作品就做出能操作的版本。初学者的小例子可新建独立 HTML，避免覆盖原件。修改前后用同一个任务比较，让用户能亲手试。
5. 能打开浏览器时，在电脑和手机宽度下走一遍主流程，检查长文字、误点、缩放、键盘操作和错误恢复。可用 Python 3 执行本技能目录内的 scripts/check_ui_craft.py 检查文件。有 Playwright 和浏览器时，可用 scripts/verify_ui_render.py 检查布局并看截图。没有工具就说明未测部分，不自动安装依赖。交代改了什么、怎么验证、什么仍需用户判断。
