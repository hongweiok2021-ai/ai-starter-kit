## [/reframe](../../skills/reframe/SKILL.md) · 用行家的话说准你的要求

<p align="center"><img src="../skills-illustrations/10-reframe.png" alt="按钮被突然载入的图片挤走。小黑给出专业说法「布局偏移」，把要求改成「先给图片留位置」。" width="520"></p>

你看得出哪里别扭，却不知道叫什么。AI 会对照你的作品，教你辨别相近的专业词，借别的行业的做法，帮你重写要求。

```text
/reframe 封面图一出来，
「开始」就往下跑，
我差点点错。
```

**先分清问题**　图片来得慢，按钮没动，先查加载速度。图片一出来，按钮就被挤走，这叫**布局偏移**。

**借杂志排版的办法**　照片没送来，编辑先给它留个框，旁边的字就不用搬家。网页也能先给封面留位置。

**改写后的要求**

> 请修复封面加载时的布局偏移。按封面的宽高比预留位置。用慢网试一次，即使图片没加载成功，「开始」也要留在原地。

<details>
<summary>展开第 1 个例子的 8 个专业词、2 个跨行业做法和出处</summary>

**[杂志排版 · 占位框](https://helpx.adobe.com/ca/indesign/desktop/create-lines-and-shapes/draw-lines-and-shapes/draw-placeholder-shapes.html)**　先画图框，等照片送来再放进去，正文就不用挪。手机屏幕宽窄不同，框高要跟着宽度算。

**[视频剪辑 · 代理素材](https://helpx.adobe.com/premiere/desktop/organize-media/ingest-proxy-workflow/create-proxies.html)**　剪辑时可先用低清副本。网页也可以先显示小图，但换成高清图时要保持同样的占位，单靠小图解决不了跳动。

- [布局偏移 · Layout Shift](https://web.dev/articles/cls)　内容挤动了原有元素。先确认封面出现时按钮的位置是否变了。
- [宽高比 · Aspect Ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/aspect-ratio)　知道图片宽和高的比例，网页就能先算出要留多高。请保留原图比例。
- [图片尺寸属性 · width / height](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img)　把封面的实际宽高告诉浏览器，让它能在图片到达前就排好位置。
- [占位元素 · Placeholder](https://web.dev/articles/optimize-cls)　图片没到时，先留出同样大的位置。加载失败也别让按钮忽然上移。
- [网络限速 · Network Throttling](https://developer.chrome.com/docs/devtools/network/reference)　模拟网慢的环境，重现图片迟到的那一刻。
- [布局偏移轨道 · Layout Shifts Track](https://developer.chrome.com/docs/devtools/performance/reference)　在浏览器的性能记录里找发生跳动的时刻，检查究竟是哪块内容挤了按钮。
- [图片适配 · object-fit](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)　图片和框比例不同时，决定留白还是裁切。先留好框，再选显示方式。
- [累积布局偏移 · Cumulative Layout Shift](https://web.dev/articles/cls)　衡量一段时间内意外跳动的程度。可以对比改前和改后，还要单独看按钮是否移位。

</details>

<details>
<summary>再看一个例子 · 同学找了半天才看见「开始练习」</summary>

**你发**　`/reframe` 同学先看到头像和打卡天数，找了半天才看到「开始练习」，一找到就点了。

**先分清问题**　他一找到就能点，先查**视觉层级**，也就是哪个东西最先被看见。如果他早就看见了，却不知道能点，再查**意符**，也就是哪些线索告诉人能点。

**借车站的做法**　在乘客要选方向的位置放路标。换到词卡页，就把能直接开始练习的按钮放在视线落点。

**现在可以这样提要求**

> 请调整首页的视觉层级。「开始练习」做成唯一的主按钮，头像和打卡天数放在一起，缩小但保持清晰。请没用过这页的同学试一次，看他能不能直接开始练习。

**[版面设计 · 字号](https://www.nngroup.com/articles/principles-visual-design/)**　头条先抓住视线。借它的大小对比，但网页还要让人看得出哪里能点。

**[车站导向 · 路标](https://content.tfl.gov.uk/tfl-interchange-signs-standard.pdf#page=4)**　在乘客要选方向时给出清楚的指引。把入口放在做决定的地方，网页能直接操作，不必再画一支指路箭头。

- [视觉层级 · Visual Hierarchy](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/)　先看到谁。让「开始练习」比打卡天数更醒目。
- [意符 · Signifier](https://jnd.org/signifiers-not-affordances/)　什么线索让人知道能点。给入口清楚的按钮外形。
- [主操作 · Main Call to Action](https://design-system.service.gov.uk/components/button/)　这一屏最想让人做什么。只把「开始练习」做成主按钮。
- [相对大小 · Scale](https://www.nngroup.com/articles/principles-visual-design/)　大小暗示主次。缩小头像，给按钮多留空间。
- [接近原则 · Proximity](https://www.nngroup.com/articles/gestalt-proximity/)　靠近的内容容易被看成一组。把头像和打卡放一起，与练习区隔开。
- [标签 · Label](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html)　从文字能猜到点了会发生什么。用「开始练习」，比「进入」清楚。
- [颜色的使用 · Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)　别只靠颜色传递信息。换成灰度看，按钮外形也要认得出。
- [对比度 · Contrast Ratio](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)　文字和底色要容易分辨。弱化打卡数字时，也要能看清。

</details>

需手动输入

[技能全文](../../skills/reframe/SKILL.md) · [文件夹](../../skills/reframe/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/reframe/SKILL.md) · [回目录](../../README.md#skills)
