<a name="skills"></a>

[← 技能列表](../README.md#skills) · [安装](#install) · [学习提示词](#learn) · [GitHub 收藏](#favorites) · [协作规则](#rules)

<a name="start"></a>

<a name="install"></a>

## 安装技能

复制这段话，发给能联网和读写文件的 AI 助手。

```text
从 GitHub 下载整个项目
作者 hongweiok2021-ai
仓库 ai-starter-kit
保留原文件，装好全部技能。
```

[安装步骤（给 AI）](#agent-install)

**验证安装**　换个文件夹开新对话，发这句。

```text
/eli5 像素是什么？
```

看看「下载」里有没有一张能打开的[图解网页](examples/eli5.md)。如果只收到文字，接着问「请检查你有没有装好并启用 eli5，生成的网页在哪儿？」

<details>
<summary>每次都得打斜杠吗？</summary>

不一定。知道技能名时，可以自己发 `/bro`。支持自动选技能的助手也能根据你的话来选。比如你发一段语音转写，说「帮我理顺这段话」，它就可能用上 [`/clean-intent`](examples/clean-intent.md)。

</details>

<details>
<summary>已经装过？点这里更新或检查安装</summary>

```text
请更新这个 GitHub 项目
作者 hongweiok2021-ai
仓库 ai-starter-kit
按 README 更新全部技能。
保留我改过的内容，告诉我
哪些更新了，哪些保留了。
```

安装时会一起装好 [`/teach` 的配套技能](examples/teach.md) `how`、`why` 和 `unslop`。安装工具会备份要更新的旧版。自己改过的技能和原来就有的同名技能都会保留。

`/your-call` 已改名为 [`/you-decide`](examples/you-decide.md)。更新成功后，安装工具会把旧版移到备份里。没有安装记录或自己改过的旧版会留在原处。

- 已经下载了整个文件夹？用 AI 打开它，发「帮我安装这套技能」。
- 在 Droid 命令行输入 `/skills`，在 User 找个人技能，在 Effective 看它是否已启用。[查看官方说明](https://docs.factory.com/harness/skills)
- 离线阅读时保留整个文件夹，用支持 Markdown 预览的编辑器打开 `README.md`。

</details>

<a name="agent-install"></a>

<details>
<summary>给 AI 助手看的安装说明</summary>

只有用户要求安装或更新时才操作。浏览手册或试用技能时，不改个人目录。只为当前助手安装，先确认它的个人技能目录。无法确认时先问用户。

1. 下载或更新完整仓库到长期保留的本地目录，包括根目录的两份豆包官方文档、`scripts/`、`assets/` 和 `skills/`。先核对来源和现有工作副本。只做快进更新。遇到本地修改或来源不符时保留原件，另取干净副本。
2. 先读最新版说明和安装脚本。下载完成后离线安装。只安装清单里的技能。技能正文可能提到包外工具，按实际可用情况说明，不从收藏链接另行下载。不运行技能示例，不安装额外依赖，不改模型、密钥、设置或个人规则。
3. 初次安装用第 1 条命令。用户要求更新时用第 2 条。只更新本工具有安装记录且本地未改动的技能。

在本地仓库目录执行 [skills/install.py](../skills/install.py)。Factory Droid 默认安装到 `~/.factory/skills`。Windows 可把 `python3` 换成 `py -3`。

```sh
python3 skills/install.py
python3 skills/install.py --update
```

其他兼容助手需在命令后追加 `--skills-dir` 和已核实的个人技能目录。安装记录和备份在该目录同级的 `.ai-starter-kit`。更新时只在新版 `you-decide` 和 `max` 都就绪后，将有安装记录且未改动的 `your-call` 移到备份。退出码 2 表示有保留项，1 表示出错。

没有 Python 3 时，读 `skills/install.py` 里的 `NAMES` 和 `REQUIRED`。先核对 `skills/` 内各目录的 `SKILL.md` 和必需配套文件。缺件时停止并报告路径。只复制缺少的完整技能目录，跳过链接、同名项和异常项。逐项回读核对。更新时也只新增缺少的技能。

核对清单里的每个技能，报告安装结果、保留项及备份位置。提供本机仓库路径和两份豆包文档的路径，提醒用户可以让 `/seed-audio-1-5-pe` 写声音脚本。安装阶段不读取密钥、不执行配音脚本、不调用音频服务。提醒用户换个文件夹开新会话，检查技能是否启用。查线上资料需要联网，制作立体图需要 Node.js 20.10 或以上版本。小黑出图需要生图工具。

</details>

<a name="favorites"></a>

## GitHub 收藏

这里的项目可以单独试，不会随技能包安装。

[采访写作](#oil-write) · [桌面小猫](#pawcursor) · [单词卡片](#word-card)

<a name="oil-write"></a>

### [oil-write](https://github.com/oil-oil/oil-write) · 让 AI 采访你

<p align="center"><img src="preview/oil-write.png" alt="小黑把话筒递给读者，追问哪件事让他失望。" width="435"></p>

先聊经历。AI 会沿着你的回答追问细节，记下原话，再跟你确认重点和提纲。

> **你**　我想写一篇明史读后感。有个人我起初很佩服，后来却很失望。
>
> **AI**　你读到哪件事，开始对他失望了？
>
> **你**　他没替朋友说话。
>
> **AI**　书里哪件事让你觉得他会替朋友说话？

<details>
<summary>再看一个例子 · 写实训复盘</summary>

**你**　想写一段实训复盘。我做的网页自己用着挺顺，同学一上手就卡住了。

**AI**　你同学第一次停下来时，屏幕上有什么？

**你**　他把标题当按钮点了。

**AI**　那个标题长什么样，让他以为能点？

</details>

[读作者的技能原文](https://github.com/oil-oil/oil-write/blob/main/skills/oil-write/SKILL.md) · [回到收藏](#favorites)

---

<a name="pawcursor"></a>

### [PawCursor](https://github.com/miniongk/PawCursor) · 追着鼠标跑的桌面小猫

<p align="center"><img src="preview/pawcursor.gif" alt="作者的动作演示。小猫追着指针跑，抬爪拍它，还会蹭手。" width="620"></p>

**Windows 10 / 11（64 位）**　把鼠标移远，小猫会追过去。指针在它头顶轻轻来回移动，它会眯起眼睛蹭你。

**观察一下**　你突然把鼠标移到另一边，小猫是整个身子一起转，还是先转头？上面是作者的动作演示，镜头跟着小猫走。实际使用时桌面不动。

[看作者的玩法说明](https://github.com/miniongk/PawCursor#readme) · [回到收藏](#favorites)

---

<a name="word-card"></a>

### [单词卡片](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E5%8D%95%E8%AF%8D%E5%8D%A1%E7%89%87.org) · 李继刚的英文记忆卡

<p align="center"><img src="preview/word-card.png" alt="示例词卡。小黑把太阳装进花心。sun 加 flower 组成 sunflower，向日葵。" width="480"></p>

**提示词**　输入一个英文单词，让 AI 拆开讲意思，再把联想故事、图和例句放到一张卡上。上图是手册自制的示例。

**试试看**　打开[李继刚的原文](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E5%8D%95%E8%AF%8D%E5%8D%A1%E7%89%87.org)，把代码框里的提示词复制给 AI。等它问你想记哪个词，发 `sunflower`。

> `sun` 是太阳，`flower` 是花。想象小黑把太阳装进花心，一朵向日葵就开了。
>
> I planted a sunflower. 我种了一棵向日葵。

[回到收藏](#favorites)

---

<a name="rules"></a>

## 协作规则

[AGENTS.md](../AGENTS.md) 记录你希望 AI 平时怎么配合。比如你说「我没头绪」，它会给你几个方向，每个方向都说清第一步怎么试。

安装技能和使用规则是分开的。想在另一个项目用这套规则，把下面这句话发给支持 `AGENTS.md` 的助手。

```text
请打开这个 GitHub 项目
作者 hongweiok2021-ai
仓库 ai-starter-kit
读根目录里的 AGENTS.md，
把里面的规则用到当前项目。
已有规则先给我看合并建议，
别覆盖原件。
```

<a name="learn"></a>

## 学习提示词

**挑一句最像你现在的想法，复制框里的话发给 AI。** 前六种问法都不用装技能。换个主题也能用。

#### 我连该问什么都不知道 · 反向提问

让 AI 先举例，再问你。你只要说哪个有意思。

```text
我想学 Blender，
连该问什么都不知道。
举三个新手能做的作品，
其中一个要出乎我的意料。
你来问我，一次问一件事。
选好后，提醒我一个
新手容易忽略的问题。
带我动手试第一步。
```

**AI 可能会问**　你更想从零做出一副耳机，还是让现成的耳机模型像广告里那样转起来？

<details>
<summary><strong>我想先看懂全貌</strong> · 知识地图</summary>

把陌生词放进同一个例子，看看它们怎么连起来。

```text
用做一条耳机广告的过程，
帮我画一张 Blender 入门地图。
把建模、材质、灯光、动画和渲染
用箭头连起来，告诉我它们怎么配合。
每个词只讲一句大白话。
```

**比如**　建模决定耳机的形状。材质和灯光一起决定它看起来像金属还是塑料。

</details>

<details>
<summary><strong>东西太多，先学哪几招？</strong> · 二八法则</summary>

挑最常用的几招先练，不用把所有菜单学一遍。

```text
我是 Blender 新手，
想做一个马克杯。
请用二八法则挑出最值得先学的操作。
每一招能解决什么问题？
哪些可以先跳过？
带我先做出杯身，一次教一步。
等我发截图，你再帮我看下一步。
```

**还可以追问**　如果我把杯子换成花盆，刚学的哪几招还能用？

</details>

<details>
<summary><strong>跟着会做，自己就卡住</strong> · 实例学习</summary>

看一次示范，试一次，最后自己来。

```text
我刚开始学日语，想在便利店买东西。
先演示怎么买一瓶水，汉字标上假名。
再当店员，让我试着买两瓶茶。
等我开口，卡住了只给一点提示。
最后换件商品，让我独立说一遍。
```

**试着接话**　你想买的饭团只剩一个了，该怎么问店员还有没有？

</details>

<details>
<summary><strong>我的判断站得住吗？</strong> · 苏格拉底式提问</summary>

让 AI 追问你的理由，帮你发现没考虑到的可能。

```text
我读明史时觉得，魏忠贤能掌权，
全靠皇帝信任他。
先问我有什么证据，再追问别的可能。
一次只问一个，等我答完再继续。
如果引用史料，给我能核对的出处。
最后让我自己重新说一遍结论。
```

**AI 可能会问**　你读到的哪件事，能支持「全靠」这两个字？

</details>

<details>
<summary><strong>我能讲给别人听吗？</strong> · 费曼学习法</summary>

你当老师，AI 当新手。讲不清的地方，补完再讲一遍。

```text
你扮演没用过 Blender 的同学。
我要用大白话给你讲什么是关键帧。
先等我讲完，
挑一个没讲清的地方问我。
我答不上来时，用小例子帮我补上。
然后换个例子，让我从头再讲一遍。
```

**AI 可能会问**　我想让耳机转得慢一点，该改它转了多少度，还是改两个关键帧之间隔了多久？

</details>

#### 还有一种情况 · 我到底想学会什么？

装过 [`/real-need`](examples/real-need.md) 的话，可以先拿它想清楚目标，再决定学什么。

```text
/real-need
周五要交一条耳机广告，
只有 5 秒。
已经有耳机的 3D 模型了。
我打算从头学建模，来得及吗？
```

**关键在作业要求。** 如果允许用现成模型，可以先练旋转和打光。如果考的是独立建模，就从自己做一个简化的耳机外壳开始。

<details>
<summary>想了解这些方法的来历？</summary>

这些问法是手册为学习场景写的例子。可以参考[范德堡大学的反向提问](https://www.vanderbilt.edu/generative-ai/prompt-patterns/)、[康奈尔大学的概念图](https://lsc.cornell.edu/how-to-study/concept-maps/)、[美国教育科学研究院的例题练习指南](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)、[康涅狄格大学的苏格拉底式提问](https://cetl.uconn.edu/resources/teaching-your-course/leading-effective-discussions/socratic-questions/)和[约克大学的费曼学习法](https://subjectguides.york.ac.uk/study-revision/feynman-technique)。

</details>

[回到学习提示词](#learn) · [看技能目录](../README.md#skills)

---

<a name="credits"></a>

<details>
<summary>来源与许可</summary>

1. [pstack](https://github.com/backnotprop/pstack) 提供了 sharpen、reframe、bro、teach 和配套的 how、why、unslop。[in-your-own-words](https://github.com/backnotprop/pstack/blob/main/skills/in-your-own-words/SKILL.md) 保留原文，补充中文触发说明。[ketchup](https://github.com/backnotprop/pstack/blob/main/skills/ketchup/SKILL.md) 用 ascii-board 的码图展示变化和待选方案。下方保留 MIT 许可。
2. grill-me 改编自 [Matt Pocock 的 skills](https://github.com/mattpocock/skills)，增加了中文引导和分轮提问。下方保留 MIT 许可。
3. [Anatomy](https://github.com/wheresryan22/anatomy) 的[许可](../skills/anatomy/LICENSE)随技能保留。开关演示取自 [push-button](../skills/anatomy/examples/push-button/build.mjs)，调整了配色、中文提示和自动播放。
4. deep-research 来自 [Gemini DemoLab](https://github.com/google-gemini/demolab/tree/main/skills/deep-research)，保留英文原文。见 [Apache 2.0 许可](../skills/deep-research/LICENSE)。
5. ui-master 收录 [Impeccable](https://github.com/pbakaus/impeccable)、[Emil Kowalski](https://github.com/emilkowalski/skills) 等设计资料。个人称呼和专用项目路径已换成通用说法。见[来源、版本及许可](../skills/ui-master/THIRD_PARTY_NOTICES.md)。
6. mentor 取自个人技能库，保留原文。eli5 参考社区通俗讲解方法，增加离线 HTML 图解。clean-intent 和 readme-master 来自个人技能库。stop-slop 的写作方法来源见[技能原文](../skills/stop-slop/SKILL.md)。
7. [Ian Xiaohei Illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations/tree/0741fd1a914883e2e3b39233d046310b8ac11193/ian-xiaohei-illustrations) 由 Ian 创作。随包保留[原版技能](../skills/ian-xiaohei-illustrations/)、[MIT 许可](../skills/ian-xiaohei-illustrations/LICENSE)和[作者说明](../skills/ian-xiaohei-illustrations/NOTICE.md)。[技能演示](examples/ian-xiaohei-illustrations.md)中的《信任桥》和《想法压机》为 Ian 原画，其他示例为手册按这套方法生成的插图。
8. real-need、you-decide、max 和 ascii-board 来自个人技能库。you-decide 去掉了对私人规则文档的引用，ascii-board 的模板隐去了项目和人员信息。
9. [PawCursor 动作演示](https://github.com/miniongk/PawCursor/blob/main/docs/actions.gif) 来自 miniongk 的 [PawCursor](https://github.com/miniongk/PawCursor)，保留原图和下方 MIT 许可。
10. [花叔设计 4.1.0](https://github.com/alchaincyf/huashu-design/tree/a2a4e94041c445cf87ff3d1d316c40c10178c305) 随包保留[原版技能](../skills/huashu-design/)和 [MIT 许可](../skills/huashu-design/LICENSE)。示例贴纸另按 [PolyForm Shield 1.0.0](../skills/huashu-design/assets/style-specimens/xhs/_kit/stickers/LICENSE.md) 授权。手册用 Stage 制作了[小球下落](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/free-fall.html)，动图录自该网页。离线时双击 `assets/free-fall.html` 即可操作，文件内保留了花叔设计、React 和 React DOM 的许可。
11. [NOCT 50](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/noct.html) 是手册自制的代码动画。使用 [Three.js](https://github.com/mrdoob/three.js/tree/r180)、花叔设计 Stage 和 React，许可随网页保留。
12. [SeedAudio 提示词优化技能](../skills/seed-audio-1-5-pe/)取自火山方舟官方发布源，随包版本 0.0.2。两份文档是火山引擎提供的 Markdown 原件，于 2026-12-27 核对。[语音合成 3.0 官网](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-http-streaming?lang=zh)于 12 月 21 日更新，[音频生成 1.5 官网](https://docs.volcengine.com/docs/ark/generate-audio-api?lang=zh)于 12 月 24 日更新。门外小猫的故事是手册示例。

**pstack**

MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

**Matt Pocock / skills**

MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

**PawCursor**

MIT License

Copyright (c) 2026 miniongk

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

</details>

[技能文件夹](../skills/) · [插图](skills-illustrations/)
