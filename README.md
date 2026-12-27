![AI 入门手册 · 我能用 AI 做什么？小黑把书里的草图翻成了网页。](assets/preview/cover.png)

<a name="start"></a>

**第一次来？先玩一局，不用安装。** 点灰框右上角复制，把这段话发给你平时用的 AI。

```text
跟我玩明朝人物猜谜。
你选一个人，先保密。
一次给一条线索，等我猜。
猜错再给，最多三条。
最后公布答案，
说说每条线索的来历。
```

比如 AI 说「我小时候给人放过牛」。你可以直接猜，也可以回「再给一条」。把「明朝人物」换成「动漫角色」也能玩。

**接下来想做什么？**

- [我想学点新东西](#learn)　比如学做 3D 模型。
- [我想做点东西](#skills)　看图选技能。
- [我想用这些技能](#install)　让 AI 帮我装。

[豆包配音](#seed-audio-1-5-pe) · [GitHub 收藏](#favorites) · [协作规则](#rules)

<a name="install"></a>

## 1. 让 AI 帮你装技能

**技能（Skill）能把你常对 AI 说的一长串要求，缩成一个词。** 比如 AI 说得太绕，你只要回 `/bro`，它就会把上一段换成几句大白话。

你现在看的这页就是 README，也就是使用说明。上面的文件交给 AI 下载就好。

把下面这段发给电脑上的 AI 助手，比如 Factory Droid。它需要能联网、读写文件并支持技能。

```text
从 GitHub 下载整个项目
作者 hongweiok2021-ai
仓库 ai-starter-kit
按 README 的安装说明，
为当前助手装好全部技能。
告诉我安装结果，
保留项目和两份豆包文档，
告诉我它们在哪儿。
```

**怎么知道装好了？** 换个文件夹，新开一次对话，发这句。

```text
/eli5 像素是什么？
```

看看「下载」里有没有一张能打开的[图解网页](#eli5)。如果只收到文字，接着问「请检查你有没有装好并启用 eli5，生成的网页在哪儿？」

<details>
<summary>每次都得打斜杠吗？</summary>

不一定。知道技能名时，可以自己发 `/bro`。支持自动选技能的助手也能根据你的话来选。比如你发一段语音转写，说「帮我理顺这段话」，它就可能用上 [`/clean-intent`](#clean-intent)。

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

安装时会一起装好 [`/teach` 的配套技能](#teach) `how`、`why` 和 `unslop`。安装工具会备份要更新的旧版。自己改过的技能和原来就有的同名技能都会保留。

`/your-call` 已改名为 [`/you-decide`](#you-decide)。更新成功后，安装工具会把旧版移到备份里。没有安装记录或自己改过的旧版会留在原处。

- 已经下载了整个文件夹？用 AI 打开它，发「帮我安装这套技能」。
- 在 Droid 命令行输入 `/skills`，在 User 找个人技能，在 Effective 看它是否已启用。[查看官方说明](https://docs.factory.com/harness/skills)
- 离线阅读时保留整个文件夹，用支持 Markdown 预览的编辑器打开 `README.md`。

</details>

<a name="skills"></a>

## 2. 你现在想做什么？

点想做的事，看图和例子。装好技能后，把例子里的话发给 AI。[这些学习问法不用安装](#learn)。

| 学点新东西 | 技能名 |
| --- | --- |
| [让行家带我入门](#mentor) | [`/mentor`](#mentor) |
| [把上一段换成大白话](#bro) | [`/bro`](#bro) |
| [在聊天里看图解](#ascii-board) | [`/ascii-board`](#ascii-board) |
| [把难题做成图解网页](#eli5) | [`/eli5`](#eli5) |
| [看懂代码的用意](#teach) | [`/teach`](#teach) |
| [查证一条消息](#deep-research) | [`/deep-research`](#deep-research) |
| [做能转的立体模型](#anatomy) | [`/anatomy`](#anatomy) |

| 把想法说清楚 | 技能名 |
| --- | --- |
| [让 AI 一轮轮追问](#grill-me) | [`/grill-me`](#grill-me) |
| [理顺口述，保留原意](#clean-intent) | [`/clean-intent`](#clean-intent) |
| [把模糊的问题问具体](#sharpen) | [`/sharpen`](#sharpen) |
| [学会用专业词表达](#reframe) | [`/reframe`](#reframe) |
| [弄清到底想解决什么](#real-need) | [`/real-need`](#real-need) |
| [听听 AI 有没有理解对](#in-your-own-words) | [`/in-your-own-words`](#in-your-own-words) |

| 做点东西 | 技能名 |
| --- | --- |
| [让网页更漂亮](#ui-master) | [`/ui-master`](#ui-master) |
| [做一支网页动画短片](#huashu-design) | [`/huashu-design`](#huashu-design) |
| [给故事写声音脚本](#seed-audio-1-5-pe) | [`/seed-audio-1-5-pe`](#seed-audio-1-5-pe) |
| [给文章配小黑插图](#ian-xiaohei-illustrations) | [`/ian-xiaohei-illustrations`](#ian-xiaohei-illustrations) |
| [去掉文章里的 AI 腔](#stop-slop) | [`/stop-slop`](#stop-slop) |

| 把项目做下去 | 技能名 |
| --- | --- |
| [存档，下次接着做](#readme-master) | [`/readme-master`](#readme-master) |
| [让 AI 选办法做完](#you-decide) | [`/you-decide`](#you-decide) |
| [回来先看进展](#ketchup) | [`/ketchup`](#ketchup) |
| [找出瓶颈，大幅提速](#max) | [`/max`](#max) |

## 3. 看技能怎么用

复制灰框里的话，发到 AI 聊天框。只写了技能名的例子，要接着前面的对话用。点标题里的英文名能读到技能原文。

这里用中文演示。`/teach` 和 `/deep-research` 的原文要求用英语回答。

<a name="eli5"></a>

### [/eli5](skills/eli5/SKILL.md) · 把难题画成图解网页

<p align="center"><img src="assets/skills-illustrations/02-eli5.png" alt="问「像素是什么」，小黑在图解网页里从爱心上取下一格，指出这一格就是一个像素。" width="520"></p>

想看懂一个概念？AI 会用大图和短句做一页图解。默认把网页放进「下载」文件夹，用 Chrome 打开。

```text
/eli5 像素是什么？
```

> 看这颗蓝心。把它放大，能看到一格格的小方块。每一格就是这张图里的一个像素。

**试试看**　画同样大的圆，用 8 × 8 个格子和 32 × 32 个格子，哪边的台阶更小？

<p align="center"><img src="assets/preview/pixels.gif" alt="同样大的圆用 8 × 8 和 32 × 32 个格子来画。格子越小，圆边的台阶越小。" width="390"></p>

<details>
<summary>再看一个例子 · 渲染和交互有什么区别？</summary>

**你发**　`/eli5` 渲染和交互有什么区别？

<p align="center"><img src="assets/preview/eli5.gif" alt="蓝圆画出来后，点击让直径从 40 像素变成 80 像素，再点恢复。" width="620"></p>

> 网页把蓝圆画出来，叫**渲染**。你点一下，它就变大，叫**交互**。

</details>

也可说「能把像素是什么画成一个我能打开的网页吗？」

[技能全文](skills/eli5/SKILL.md) · [文件夹](skills/eli5/) · [回目录](#skills)

---

<a name="bro"></a>

### [/bro](skills/bro/SKILL.md) · 让 AI 用大白话重讲一遍

<p align="center"><img src="assets/skills-illustrations/03-bro.png" alt="小黑踩下 /bro 键，把保存超时的提示换成「没收到回信，不知道存上没」。" width="520"></p>

AI 上一句说得太绕？发 `/bro`，它就把刚才那条回答换成简短的大白话。

AI 刚说「保存请求超时，写入状态未知」。你回一句。

```text
/bro
```

> 没收到回信，不知道存上没。

这里的「不知道」很重要。超时后，东西可能已经存好了。

<details>
<summary>再看一个例子 · 另一台设备怎么看不到？</summary>

AI 刚说「本地修改尚未同步至云端，其他设备暂时无法获取最新版本」。你回 `/bro`。

> 你刚改的内容还只在这台设备上。换台设备，暂时看不到新版。

</details>

需手动输入

[技能全文](skills/bro/SKILL.md) · [文件夹](skills/bro/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/bro/SKILL.md) · [回目录](#skills)

---

<a name="grill-me"></a>

### [/grill-me](skills/grill-me/SKILL.md) · 让 AI 把你的想法问透

<p align="center"><img src="assets/skills-illustrations/04-grill-me.png" alt="小黑手举两张词卡，问你想先练认词还是先练拼写。" width="435"></p>

你有个想法，却不知道还漏了什么。AI 每轮把现在能问的事一起问，每题给个建议。你答完，它再顺着答案往下问，最后等你确认。

```text
/grill-me
我想做个日语背词网页。
```

| 轮 | AI 问，也给建议 | 你答 |
| --- | --- | --- |
| 1 | 先练认词还是拼写？先用哪些词？建议认词，从今天学的 10 个开始。 | 行。 |
| 2 | 看到「ねこ」，先想再翻面，还是从选项里挑？建议先想，免得猜对。 | 先想再翻面。 |
| 3 | 没想起来的词什么时候再练？建议这轮结束再试一次。 | 好。 |

> **等你确认**　先做 10 张认词卡。翻面才显示中文，没想起来的词放到队尾。先不做拼写。这样定吗？

<details>
<summary>如果第 1 轮选了拼写呢？还有一个测 AI 的例子</summary>

下一轮就会改问「看到『猫』却拼错了，给首字提示还是直接显示答案？建议只提示『ね』，留一次自己改对的机会。」

**换个问题**

**你发**　`/grill-me` 我想测测视频里那个「一句话做网页」的 AI 到底好不好用。

> **第 1 轮**　看功能还是看第一印象？允许追加提示吗？建议先测功能，只发 1 次，跟视频的条件一样。

你选「功能，只发 1 次」。

> **第 2 轮**　能翻面就算通过吗？建议练完一轮，检查选了「再练一次」的词会不会回来。

如果改选「第一印象」，它会建议找没看过视频的同学，记录他第一下点哪里。轮数随回答变化。

</details>

也可说「做之前，先分几轮追问我，把这个方案里没想清楚的地方找出来」

[技能全文](skills/grill-me/SKILL.md) · [文件夹](skills/grill-me/) · [改编自 Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) · [回目录](#skills)

---

<a name="mentor"></a>

### [/mentor](skills/mentor/SKILL.md) · 让行家带你入门，告诉你先学什么

<p align="center"><img src="assets/skills-illustrations/20-mentor.png" alt="小黑把纸篓往远处挪了一点。学生投纸团差点就中了，喊着要再来。原来调游戏难度可以这么试。" width="580"></p>

刚接触一个领域，连该问什么都不知道？行家会帮你挑出最值得先试的一件事，带你亲手试一回。

```text
/mentor 我想做游戏，
连代码都不会。从哪儿开始？
```

> **行家**　先琢磨怎么让人想玩第二次。人物长什么样，可以晚点再想。试玩法，一张废纸就够了。想先试怎么调难度，还是怎么计分？

**你**　调难度。

> **行家**　把纸揉成团，贴着纸篓往里放，再退两步投。哪种你还想玩一次？

**你**　退两步！刚才差一点就进了。

> **行家**　就是这个「差一点」。太容易，你放一次就腻了。差一点，你觉得下次能中。刚才你挪了两步，就已经在调游戏难度了。

<details>
<summary>同桌连投十次都没中，怎么办？</summary>

> **行家**　你会把纸篓挪近一点，还是再挪远一点？

**你**　近一点。老是投不进，他就不玩了。

> **行家**　试试看。先别问他「好玩吗」，看他投完会不会自己捡起纸团再来一次。以后想出新玩法，先拿身边的东西试一轮，再决定值不值得写代码。

</details>

[技能全文](skills/mentor/SKILL.md) · [文件夹](skills/mentor/) · [回目录](#skills)

---

<a name="clean-intent"></a>

### [/clean-intent](skills/clean-intent/SKILL.md) · 用更少的话，说清你真正的意思

<p align="center"><img src="assets/skills-illustrations/05-clean-intent.png" alt="小黑剪掉「嗯」「就是」，保留「可能会晚到」里的「可能」。" width="435"></p>

说了一大段，怕别人听岔了？它会结合上下文找准你想说的事，换成对方听得懂的说法。能省掉的是废话，「可能」「只有……才……」这些影响判断的词得留下。

```text
/clean-intent 明天我去啊，
就是我可能晚到 10 分钟，
嗯，你们先别等我。
我肯定去。
```

> 我明天肯定去，可能会晚到 10 分钟，你们先别等我。

<details>
<summary>再看一个例子 · 说给做网页的同学听</summary>

**你发**　`/clean-intent` 那个搜索啊，每打一个字它都查一遍。能不能等我停一下，差不多半秒吧，再查？点搜索按钮还是得马上查。

> 搜索框能加个**防抖**吗？停下输入约半秒再查。点「搜索」仍然立即查。

</details>

也可说「我这段语音说得有点乱，帮我整理成能发给同学的消息」

[技能全文](skills/clean-intent/SKILL.md) · [文件夹](skills/clean-intent/) · [回目录](#skills)

---

<a name="sharpen"></a>

### [/sharpen](skills/sharpen/SKILL.md) · 帮你像行家一样提问

<p align="center"><img src="assets/skills-illustrations/06-sharpen.png" alt="小黑用放大镜看「好卡啊」，把问题改成「画面卡还是网慢？」" width="435"></p>

想让 AI 查得更深，却不知道怎么问？它会找出行家会看什么、怎么试、凭什么判断，再把你的问题改写成能直接用的提问。

```text
/sharpen
玩游戏很卡，怎么办？
```

**行家会先分清**　是画面跟不上，还是按了键要等半天才有反应？对照同一局里流畅和卡顿两段的画面、帧率和网络延迟，比只听一句「好卡」更容易判断。

**改写后的问题**

> 我会录下同一局里流畅和卡顿的片段，画面里有帧率和网络延迟。先对比两段读数，再设计一个只改一个条件的小实验。根据实测结果建议我先改哪项设置，画质降到哪档由我选。

<details>
<summary>再看一个例子 · 怎样知道按钮改对了？</summary>

**你发**　`/sharpen` 我的网页有点乱，大家总找不到「开始练习」。怎么改？

> 行家会让新同学试用原网页和改版，比较用时和误点次数。截图看不出实际操作有多快。
>
> 改成这样问
> 「先看我的网页，做一个只改按钮位置的版本。我找两组新同学各试一版，记录找到按钮花的时间和点错的次数。等我把记录给你，再建议用哪版，配色留给我选。」

</details>

需手动输入

[技能全文](skills/sharpen/SKILL.md) · [文件夹](skills/sharpen/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/sharpen/SKILL.md) · [回目录](#skills)

---

<a name="deep-research"></a>

### [/deep-research](skills/deep-research/SKILL.md) · 分头查资料，核对证据和出处

<p align="center"><img src="assets/skills-illustrations/07-deep-research.png" alt="运动会哪天开？小黑对照原海报和延期通知，查到日期已从周五改到周一。" width="520"></p>

图里的海报写着周五，为什么小黑说周一开？它还查到了学校后来发的延期通知。

大问题可以拆开查。能同时派出几个助手时，它们分头找原始资料。只有一个助手时，它就自己分别查。最后把结论和出处放在一起，标出还没查清的地方。

```text
/deep-research
杨涟弹劾魏忠贤时，
天启皇帝听全了
那二十四条罪吗？
```

> **当时没听全。** [《明史》卷 244](https://zh.wikisource.org/zh-hans/明史/卷244) 记载，杨涟本想当面奏报，碰上免朝，改为递交奏疏。
>
> [卷 305](https://zh.wikisource.org/zh-hans/明史/卷305) 还记了一件事。皇帝让王体乾念奏疏，他却跳过了关键的话。搜「切要语不读」能找到这一段。
>
> 两段都出自《明史》。皇帝后来有没有读过全文，单凭这两段还不能确定。

<details>
<summary>再看一个例子 · 怎样背单词记得更久？</summary>

**你发**　`/deep-research` 背日语单词，多看几遍和遮住答案回想，哪种记得更久？

> 可以先遮住答案，自己想一次，再翻面核对。
>
> [2008 年的外语词汇实验](https://pubmed.ncbi.nlm.nih.gov/18276894/)发现，答对后继续练习回忆，过一段时间再测，记得更牢。
>
> [2006 年的短文实验](https://pubmed.ncbi.nlm.nih.gov/16507066/)里，5 分钟后测，重读更有利。隔 2 天或 1 周再测，练过回忆的人表现更好。

这两个实验用的材料不同。你可以选两组难度接近的词，每组 10 个，用不同方法练，过几天再比。

</details>

也可说「帮我查几份资料，对比不同说法，给我原文链接」

[技能全文](skills/deep-research/SKILL.md) · [文件夹](skills/deep-research/) · [来源 · Gemini DemoLab](https://github.com/google-gemini/demolab/tree/main/skills/deep-research) · [回目录](#skills)

---

<a name="teach"></a>

### [/teach](skills/teach/SKILL.md) · 看懂代码怎么运行，为什么这样写

<p align="center"><img src="assets/skills-illustrations/08-teach.png" alt="小黑掀开答题网页，露出 score++。正是这行代码让分数从 6 变成 7。" width="520"></p>

打开项目，指给 AI 看哪里没懂。它会顺着代码讲清一次操作怎么完成，再查当初为什么这样设计。查不到的原因会说明。你追问，它再往下讲。

```text
/teach 答对时，哪行代码
让分数从 6 变成了 7？
```

> 看答对时执行的 `score++`。`score` 存着分数，`++` 让它加 1。试试再答对下一题，分数会变成 8。展开下面的例子就能看到这行代码。

<p align="center"><img src="assets/preview/teach.gif" alt="在第 3 张「鸟」点下一张，回到第 1 张「猫」，再翻到狗和鸟。" width="620"></p>

**你发**　`/teach` 只有 3 张词卡，为什么翻不完？

> 看「下一张」按钮的代码。如果你已经在最后一张，再点一次，它就把位置调回开头。所以你看到的是**猫 → 狗 → 鸟 → 猫**。试试在「鸟」那张再点一下。

<details>
<summary>再看一个例子 · 连点正确答案，为什么只加 1 分？</summary>

**你发**　`/teach` 为什么我连点两次「猫」，只加了 1 分？

> 每道题都有个叫 `credited` 的记号，意思是「加过分了」。第一次答对，网页加 1 分，顺手做个记号。再点时，`if (credited) return` 让它看到记号就停下。换一道题，记号才会清掉。

<p align="center"><img src="assets/preview/score.gif" alt="连点两次猫，只加 1 分。到下一题点狗，得分变成 2。" width="390"></p>

**手边没有项目？** 把下面这段演示代码贴给 AI，再问它为什么不会重复加分。

```js
let score = 0;
let credited = false;

function onCorrectAnswer() {
  if (credited) return;
  credited = true;
  score++;
}

function nextQuestion() {
  credited = false;
}
```

</details>

需手动输入。下面的配套技能随 `/teach` 一起安装，不用挨个发。

- [`/how`](skills/how/SKILL.md) 追踪代码怎么运行。[文件夹](skills/how/)
- [`/why`](skills/why/SKILL.md) 查改动记录，找出当时的理由。[文件夹](skills/why/)
- [`/unslop`](skills/unslop/SKILL.md) 删掉解释里的套话。[文件夹](skills/unslop/)

[技能全文](skills/teach/SKILL.md) · [文件夹](skills/teach/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/teach/SKILL.md) · [回目录](#skills)

---

<a name="anatomy"></a>

### [/anatomy](skills/anatomy/SKILL.md) · 做能操作的立体模型

<p align="center"><img src="assets/preview/anatomy.gif" alt="按下开关，铜片接通电路，灯泡亮起。松开后弹簧复位，灯灭。" width="520"></p>

想知道按下开关时，里面的零件怎么动？AI 会用代码做一个立体网页模型。你可以一边操作，一边观察里面发生了什么。

```text
/anatomy 按下开关，
灯泡为什么会亮？
```

> 按住，铜片搭上两根接线柱，灯亮。松手，弹簧把铜片顶回去，灯灭。

想自己按一下？下载后打开 `assets/push-button.html`，用鼠标按住开关，或选中模型后按住空格键。

<details>
<summary>再看一个例子 · 大齿轮转 1 圈，小齿轮转几圈？</summary>

**你发**　`/anatomy` 24 齿和 12 齿的齿轮咬在一起，大轮转 1 圈，小轮怎么转？

<p align="center"><img src="assets/skills-illustrations/09-anatomy.png" alt="小黑转动摇柄，大轮转 1 圈，小轮就转 2 圈。" width="380"></p>

> 两个外齿轮咬在一起，转向相反。大轮顺时针转半圈，走过 12 个齿，小轮就逆时针转了 1 圈。大轮转满 1 圈，小轮就转了 **2 圈**。

看现成的模型只要浏览器。按这套技能制作新模型，需要 Node.js 20.10 或更高版本，用 Chrome 或 Chromium 检查效果。

</details>

也可说「把机械键盘的按键做成可以按下、松开的立体讲解网页」

[技能全文](skills/anatomy/SKILL.md) · [文件夹](skills/anatomy/) · [来源 · Ryan](https://github.com/wheresryan22/anatomy) · [回目录](#skills)

---

<a name="github-huashu-design"></a>
<a name="huashu-design"></a>

### [/huashu-design](skills/huashu-design/SKILL.md) · 用代码做一支能在网页里播放的产品短片

<p align="center"><a href="https://hongweiok2021-ai.github.io/ai-starter-kit/assets/noct.html"><img src="assets/preview/noct.webp" alt="镜头特写里，光圈慢慢收紧。镜筒和镜片沿光轴拆开，蓝光穿过镜组，零件重新合拢。点图播放。" width="760"></a></p>

**[播放 12 秒短片](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/noct.html)**　拖到第 5 秒，看光线穿过分开的镜片。再拖到第 9 秒，看它们合成一支镜头。

```text
/huashu-design
给相机镜头做支网页宣传片。
想看到镜片在空中散开，
再一片片装回去。
```

AI 先做出三种拍法的关键画面。你选定一版，它再安排镜头怎么移动、零件何时分开、光从哪儿扫过。

**这支片子怎么做的？**　NOCT 50 是虚构的镜头。Three.js 搭出三维模型，花叔设计的 Stage 控制播放时间。上面的动图录自网页，光路和结构用于视觉演示。

<details>
<summary>想把它改成自己喜欢的样子？</summary>

打开这个项目，接着发「把铜色装饰环换成银色。镜片完全展开时多停两秒，让我看清楚。」

下载后双击 `assets/noct.html`，用支持 WebGL 2 的浏览器打开。点击画面或按空格暂停，左右方向键可以慢慢看。

</details>

[技能全文](skills/huashu-design/SKILL.md) · [文件夹](skills/huashu-design/) · [来源 · 花叔设计](https://github.com/alchaincyf/huashu-design) · [回目录](#skills)

---

<a name="seed-audio-1-5-pe"></a>

### [/seed-audio-1-5-pe](skills/seed-audio-1-5-pe/SKILL.md) · 把一句剧情写成有台词和音效的声音脚本

<p align="center"><img src="assets/skills-illustrations/21-seed-audio.png" alt="门外传来沙沙声。第 3 秒小黑轻声问「谁呀？」第 6 秒，一只猫探头叫了一声。" width="600"></p>

**这一步拿到的是文字。** 你说想讲什么故事，AI 帮你安排声音。想听成品，再选下面的配音工具。

```text
/seed-audio-1-5-pe
写个声音小剧场。
深夜，有东西抓门。
我问「谁呀？」
原来是只猫。不要音乐。
帮我安排 8 秒的时间轴。
```

**AI 写出的声音脚本示例**

> **0～3 秒**　夜里，屋里很静。门外响起两下轻轻的抓挠声，沙沙。
>
> **3～6 秒**　屋里的男生有点紧张，压低声音问「谁呀？」停一会儿，门外也安静了。
>
> **6～8 秒**　门外传来一声清脆的猫叫。全程没有音乐。

#### 想听一听？

实际生成会消耗对应服务的额度，需要先开通。选一种，在刚才的对话里接着发。

**只要人声，选豆包语音合成 3.0。**

```text
用豆包语音合成 3.0 读「谁呀？」
男声，有点紧张，压低声音。
保存成 MP3。
```

**想听完整小剧场，选豆包音频生成 1.5。**

```text
用豆包音频生成 1.5 把上面的脚本
做成 8 秒的 WAV，保存字幕。
```

闭上眼听一遍。你能听清「谁呀」，又能等到猫叫才猜出门外是谁吗？

<details>
<summary>第一次用？怎么让 AI 找到工具、先试跑再出声</summary>

在下载好的仓库里打开 AI 助手。请它使用本仓库的 Python 3 脚本。只需配置选中那一项的环境变量，**不要把密钥贴进聊天、代码或仓库**。

| 你想做的事 | 运行脚本 | 在本机配置 |
| --- | --- | --- |
| 朗读台词 | [生成配音_v3.py](scripts/生成配音_v3.py) | `VOLC_AUDIO_API_KEY` |
| 按声音脚本生成 | [生成音频_seed1.5.py](scripts/生成音频_seed1.5.py) | `ARK_API_KEY` |

```text
先用 --dry-run 试跑，检查配置。
不要显示密钥。
给我看要发的台词或声音脚本。
等我同意后再生成一次，
告诉我文件存在哪儿。
```

这两条命令只在本机预览，不发请求。Windows 可把 `python3` 换成 `py -3`。确认后去掉 `--dry-run` 才会实际生成。已有同名文件时换个名字。

```sh
python3 scripts/生成配音_v3.py --voice multi_male_ruyayichen_v3_uranus_bigtts --lang auto --text "谁呀？" --instructions "有点紧张，压低声音" --subtitle --out output/voice.mp3 --dry-run
```

```sh
python3 scripts/生成音频_seed1.5.py --prompt "全片8秒，不加音乐。0至3秒，深夜，门外传来两声抓挠声。3至6秒，屋里的男生有点紧张，压低声音问「谁呀？」停顿。6至8秒，门外传来一声清脆的猫叫。" --subtitle --out output/scene.wav --dry-run
```

长文稿用 `--text-file 文稿.txt` 替换 `--text` 和台词，长声音脚本用 `--prompt-file 声音脚本.txt` 替换 `--prompt` 和提示词。两者都用 UTF-8。3.0 可保存字词时间信息 `.json`，1.5 可下载服务返回的 `.srt` 和 `.jsonl` 字幕。

原版技能在每次新对话首次使用时会尝试通过 `npx` 联网更新。若更新失败，按原版说明可继续使用本地文件。安装这套技能包时无需另装一次。

</details>

**仓库根目录的官方文档**　[豆包语音合成 3.0](豆包语音合成3.0.md) · [豆包音频生成 1.5](豆包音频生成1.5.md)

[技能全文](skills/seed-audio-1-5-pe/SKILL.md) · [文件夹](skills/seed-audio-1-5-pe/) · [来源 · 火山方舟](https://docs.volcengine.com/docs/ark/seed-audio-1-5?lang=zh) · [回目录](#skills)

---

<a name="reframe"></a>

### [/reframe](skills/reframe/SKILL.md) · 用行家的话说准你的要求

<p align="center"><img src="assets/skills-illustrations/10-reframe.png" alt="按钮被突然载入的图片挤走。小黑给出专业说法「布局偏移」，把要求改成「先给图片留位置」。" width="520"></p>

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

[技能全文](skills/reframe/SKILL.md) · [文件夹](skills/reframe/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/reframe/SKILL.md) · [回目录](#skills)

---

<a name="ui-master"></a>

### [/ui-master](skills/ui-master/SKILL.md) · 把粗糙的网页和 App 改得好看又好用

<p align="center"><img src="assets/preview/wordcard.gif" alt="同一张日语词卡，左边是原稿，右边是精修版。两边同时翻面、选择再练一次。" width="620"></p>

打开网页或 App 项目，AI 会调整文字、颜色、留白和按钮，做出能操作的版本。有浏览器时，它还会在电脑和手机宽度下检查两边留白、按钮是否贴边、同一排卡片的底部有没有错位。只有截图，也可以先问怎么改。

日语词卡网页已经能用了。在这个项目里发一句。

```text
/ui-master
```

**看上图的同一个词**　左边每行差不多大。右边把「ねこ」放大居中，进度收到角落，蓝色告诉你下一步点哪里。两版都能翻面和重新练习。

**试着改一次**　「把『再练一次』放到答案下方，和『记住了』排在一起。」做完把窗口缩窄，看两个按钮能不能同时看清、点到。

<details>
<summary>再看一个例子 · 搜不到笔记，页面一片空白</summary>

**你发**　`/ui-master` 笔记没搜到就白屏，看着像全丢了。

> 把搜索框、结果数量和笔记标题排成一列。没搜到时保留搜索词，告诉你笔记还在，给你一个「显示全部」按钮。

<p align="center"><img src="assets/preview/notes.gif" alt="搜索火星时告诉你原来的笔记都在，点显示全部，再搜魏忠贤。" width="490"></p>

[看小黑插图](assets/skills-illustrations/11-ui-master.png)

</details>

也可说「我的词卡网页能用，但看着像个草稿。帮我重新设计一下」

[技能全文](skills/ui-master/SKILL.md) · [文件夹](skills/ui-master/) · [设计资料与许可](skills/ui-master/THIRD_PARTY_NOTICES.md) · [回目录](#skills)

---

<a name="stop-slop"></a>

### [/stop-slop](skills/stop-slop/SKILL.md) · 去掉文章里的 AI 腔

<p align="center"><img src="assets/skills-illustrations/12-stop-slop.png" alt="小黑骑着车说「我终于会骑车了！」，把「掌握了自行车骑行技能」换成了平时说的话。" width="520"></p>

把写好的段落交给它。AI 会删掉套话，把绕口的句子写直，保留你看到的事、自己的判断和还没想明白的地方。

```text
/stop-slop
我终于掌握了自行车骑行技能。
```

> 我终于会骑车了！

**为什么留着「终于」？** 「终于」里有总算学会的那股高兴劲儿。删了就听不出来了。

<details>
<summary>再看一个例子 · 明史读后感里的疑问</summary>

**你发**　`/stop-slop` 读到杨涟列举魏忠贤二十四条罪状时，我心想，这回总成了吧？然而，事情的发展却出乎我的意料。看到魏忠贤依然没有倒台，我又翻回上一页看了一遍，怀疑自己可能遗漏了什么。历史的复杂性值得我们深思。

> 读到杨涟列了魏忠贤二十四条罪，我心想，这回总成了吧？
>
> 翻过一页，魏忠贤还没倒。我又翻回去看了一遍。是不是漏看了什么？

前一句是你读到这里时的期待，后一句是你翻回去的原因。换成「历史值得深思」，就听不出你当时在想什么了。

</details>

也可说「帮我把这段文章的 AI 味去掉，保留我的语气和观点」

[技能全文](skills/stop-slop/SKILL.md) · [文件夹](skills/stop-slop/) · [回目录](#skills)

---

<a name="github-ian-xiaohei-illustrations"></a>
<a name="ian-xiaohei-illustrations"></a>

### [/ian-xiaohei-illustrations](skills/ian-xiaohei-illustrations/SKILL.md) · 给文章配小黑插图

<p align="center"><img src="assets/skills-illustrations/01-skills.png" alt="小黑把一长串要求折起来，塞进一个写着 /eli5 的按键。" width="465"></p>

给它一段文章，它会挑出最值得画的地方，想一个小黑能做的动作。问「怎么配图」会得到方案，想拿到插图就说「画一张」，需要助手能生图。

```text
/ian-xiaohei-illustrations
一个技能能把一长串要求
缩成一个词。这句怎么配图？
```

> 把要求写在一条长纸上。小黑踩着纸，把它折进一个 /eli5 键里。

<details>
<summary>再看一个例子 · 哪些词能剪，哪些词得留？</summary>

**你发**　`/ian-xiaohei-illustrations` 「嗯」「就是」能删，「可能会晚到」里的「可能」得留着。画一张。

<p align="center"><img src="assets/skills-illustrations/05-clean-intent.png" alt="小黑剪掉「嗯」「就是」，留下蓝色的「可能」。" width="500"></p>

小黑剪掉「嗯」「就是」，剪到「可能」时停了手。再剪一刀，「可能会晚到」就成了「一定会晚到」。

</details>

<details>
<summary>看 Ian 的两张原画 · 信任桥和想法压机</summary>

**信任桥**　怎样让一个陌生人慢慢相信你？小黑把证据一块块铺在脚下，每多一份，桥就往前长一截。

<p align="center"><img src="skills/ian-xiaohei-illustrations/assets/examples/14-trust-bridge.png" alt="小黑在两座山崖间铺桥，每一块桥板都是一份证据。" width="595"></p>

**想法压机**　小黑把一团想法压成一把叫「小测试」的钥匙。比如想做背词软件，先做 3 张词卡，看看同桌愿不愿意接着翻。

<p align="center"><img src="skills/ian-xiaohei-illustrations/assets/examples/11-idea-press.png" alt="小黑转动压机，把一团想法压成一把标着「小测试」的钥匙。" width="595"></p>

[看 Ian 写的技能原文](https://github.com/helloianneo/ian-xiaohei-illustrations/blob/main/ian-xiaohei-illustrations/SKILL.md)

</details>

也可说「给这段话配一张小黑插图」

[技能全文](skills/ian-xiaohei-illustrations/SKILL.md) · [文件夹](skills/ian-xiaohei-illustrations/) · [来源 · Ian](https://github.com/helloianneo/ian-xiaohei-illustrations) · [回目录](#skills)

---

<a name="readme-master"></a>

### [/readme-master](skills/readme-master/SKILL.md) · 给项目存档，换个 AI 也能接着做

<p align="center"><img src="assets/skills-illustrations/13-readme-master.png" alt="小黑插入写着「README 项目存档 100%」的存档卡，屏幕亮起「继续项目」。" width="435"></p>

AI 会核对项目文件，把目标、定好的事、不能改的地方、进度和下一步写进 README。这是项目的外置记忆。旧聊天清空了，新 AI 也能顺着它找到文件，接着做。

日语词卡今天先做到这儿。趁项目还开着，发这句。

```text
/readme-master
```

**示例存档节选**

| 要记住什么 | 日语词卡项目 |
| --- | --- |
| 目标 | 坐地铁没网时也能背单词。 |
| 已定 | 免登录，词库留在本机。 |
| 文件 | `index.html` 打开练习页，`cards.js` 管出词顺序。 |
| 已测 | 能翻卡。选了「再练一次」的词却没回来。 |
| 下一步 | 查 `cards.js`，让这个词回到队尾。 |

**换个 AI，告诉它「先读 README，再接着做」。**

> 我先看 `cards.js`。用猫、狗、鸟试一下，把猫放回队尾，接下来应该看到狗、鸟、猫。我会断网再试，保留免登录的做法。

<details>
<summary>再看一个例子 · 第 2 天怎么更新存档？</summary>

AI 修好了「再练一次」。你自己做了断网测试，只需补上它看不到的结果。

**你发**　`/readme-master` 断网试过了，「再练一次」能把猫排到狗和鸟后面。关掉再开还没试。

> 已定　离线使用，免登录。
> 已通过　按你的实测，给猫选「再练一次」，断网也能依次看到狗、鸟、猫。
> 待验证　关掉再打开，还能接着练吗？
> 下一步　重新打开网页，检查练习顺序。

**新 AI 读档后**

> 排到队尾已经测过了。我先给猫选「再练一次」，看到狗时关闭网页，再打开看显示哪张卡。

存档里要记全接手需要的信息。源代码和素材仍保存在项目里，接手的 AI 也要能读到。

</details>

也可说「更新项目的 README」

[技能全文](skills/readme-master/SKILL.md) · [文件夹](skills/readme-master/) · [回目录](#skills)

---

<a name="real-need"></a>

### [/real-need](skills/real-need/SKILL.md) · 弄清用户到底需要什么

<p align="center"><img src="assets/skills-illustrations/19-real-need.png" alt="坐轮椅的孩子问怎么过门槛。小黑问他想做什么，听到「我想出去玩」，就帮他打开旁边没有门槛的门。朋友正在外面等他。" width="520"></p>

**门槛还在，孩子已经出去玩了。**

`/real-need` 帮你问清楚，谁想办成什么事，卡在哪儿，还有没有更合适的办法。

```text
/real-need
有个坐轮椅的孩子，
被门槛挡住了。
怎么帮他过去？
```

> **AI**　先问问他想做什么。一定得从这扇门走吗？

**你说**　他想去院子里找朋友玩。旁边还有一扇门，也通院子，地面是平的。

> **AI**　那就问他「我帮你打开旁边那扇门，好吗？」这样他自己就能过去。

要是孩子说「我正在**练习过门槛**」，换扇门就帮不上忙了。

<details>
<summary>再看一个例子 · 火箭要省哪笔钱？</summary>

**你发**　`/real-need` 怎么让火箭造得便宜点？

> **AI**　你想少花钱造一枚火箭，还是少花钱把卫星送上天？

**你说**　把卫星送上天。以后还要发很多次。

> **AI**　那就算算每次发射花多少钱。火箭最贵的部分能不能收回来，下次接着用？把回收和检修的钱也算进去，再和每次都造新的比。

[猎鹰 9 号](https://www.spacex.com/vehicles/falcon-9/)就会回收并重复使用第一级。这段示例对话改编自[马斯克在 2017 年讲的飞机和火箭](https://elonsfaq.org/i/etYdq5mufLo?t=1573)。

</details>

想听 AI 复述你的意思，用 [`/in-your-own-words`](#in-your-own-words)。想让它帮你判断办法合不合适，用 `/real-need`。默认先给建议，等你选好再动手。

[技能全文](skills/real-need/SKILL.md) · [文件夹](skills/real-need/) · [回目录](#skills)

---

<a name="in-your-own-words"></a>

### [/in-your-own-words](skills/in-your-own-words/SKILL.md) · 让 AI 复述你的目标，听听它懂没懂

<p align="center"><img src="assets/skills-illustrations/14-in-your-own-words.png" alt="学生说教室没网又要演示网页，小黑复述目标「你想让网页离线也能用，对吗？」" width="520"></p>

担心 AI 会错意？让它用自己的话说出**你遇到了什么问题、想要什么结果**。动手前，先听听它理解得对不对。

你刚说「明天要给同学演示网页，可教室里没网。」

```text
/in-your-own-words
```

> 你担心演示时网页打不开。你想让它断网也能用，对吗？

如果你想的是录段视频到教室里放，这时就能告诉它。要是它理解对了，接着看 [`/you-decide`](#you-decide)。

<details>
<summary>再看一个例子 · 和整理口述有什么区别？</summary>

你刚说「明天我去啊，就是可能晚到，你们该练就练，别都在门口等我。」

- `/in-your-own-words` 说出它的理解。「你想让大家放心开练，也让他们知道你肯定会去。」
- [`/clean-intent`](#clean-intent) 整理出能发给同学的消息。「我明天肯定去，可能会晚到。你们先练，别在门口等我。」

</details>

也可说「你先说说，你觉得我想解决什么？」

[技能全文](skills/in-your-own-words/SKILL.md) · [文件夹](skills/in-your-own-words/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/in-your-own-words/SKILL.md) · [回目录](#skills)

---

<a name="your-call"></a>
<a name="you-decide"></a>

### [/you-decide](skills/you-decide/SKILL.md) · 让 AI 拿主意并做完

<p align="center"><img src="assets/skills-illustrations/15-you-decide.png" alt="你说「办法你定」，小黑把图片存到本机，断网后亲自验证网页能用。" width="520"></p>

你定好目标后，能撤回、有把握的事交给 AI 选办法、做完、自测。遇到删原件这样的风险，或两种做法各有代价、只有你能选时，它会停下来问你。

接着[上一段对话](#in-your-own-words)，你已经确定要让网页在没网的教室里也能用。

```text
/you-decide
```

> 我发现图片原来要从网上加载，就把它们存到项目里，改成从本机读取。断网后重新打开网页，图片都能看到。

**你定的是「断网能用」，怎么改、怎么试交给 AI。**

<details>
<summary>再看一个例子 · 哪些事还得问你？</summary>

你说「词库里有好多重复的，帮我整理一下」，接着发 `/you-decide`。

> 我把重复项列出来了。有两张卡都写着「はし」，一张是桥，一张是筷子。按读音去重会丢掉一个意思。我建议两张都留。要删掉其他完全相同的卡吗？

删除原始记录前要先问。能先做的比对已经做完。

</details>

也可以直接说「你决定」或「you decide」。

[技能全文](skills/you-decide/SKILL.md) · [文件夹](skills/you-decide/) · [回目录](#skills)

---

<a name="max"></a>

### [/max](skills/max/SKILL.md) · 让 AI 挑战极限，提速 100 倍或把步骤减半

<p align="center"><img src="assets/skills-illustrations/16-max.png" alt="同样的起点和终点，小黑尝试穿山直达。挑战快 100 倍，示例中实测更新卡片的速度约为原来的 9 倍。" width="520"></p>

终点没变，小黑把翻山路改成了直路。用 `/max` 时，AI 也会重新想办法，看看哪一步能整个省掉。成本不能加，功能不能少。**100 倍是挑战目标，图里的 9 倍来自下面这次词卡实验。**

```text
/max 词库一大，
翻到下一张就卡。
```

**AI 换了个问法**　屏幕上只看得见一张卡，为什么每翻一次，都要重做 1,000 张？试试留下屏幕上这张卡，只换文字。

| 连翻 10 次 | 新建卡片 | 更新用时 |
| --- | ---: | ---: |
| 整叠重做 | 10,000 张 | 24.2 毫秒 |
| 只换文字 | 0 张 | 2.65 毫秒 |

**更新卡片这一步，速度约为原来的 9 倍。** 两版翻出来的词和顺序一样，只有 1 个词或 3 个词时，翻到末尾也能回到开头。

这次用 1,000 个模拟单词，在同一台电脑的 Chrome 里各测 20 轮，取中间值。表里只算更新卡片的时间，整页的速度还得另测。

<details>
<summary>再看一个例子 · 为了提速，能把功能砍掉吗？</summary>

你已经说过词卡要能离线用。**你发**　`/max` 词卡第一次打开太慢。

> 我会先查打开第一张卡时，网页都读了什么。如果它把整本词库的录音全读了一遍，就试试先读第一张的录音。用同一台设备、同一份词库比打开时间，再断网试试每张卡还能不能发音。

改进要用现有资源，保留功能、正确性和稳定性，代码也要容易维护。要换掉整套做法或核心工具，AI 会先说明证据、收益和验证办法，等你同意。

</details>

手动调用。要把改进做出来时，它会配合 [`/you-decide`](#you-decide) 自己试办法、测结果。

[技能全文](skills/max/SKILL.md) · [文件夹](skills/max/) · [回目录](#skills)

---

<a name="ketchup"></a>

### [/ketchup](skills/ketchup/SKILL.md) · 看进展，找出要我定的事

<p align="center"><img src="assets/skills-illustrations/17-ketchup.png" alt="学生回来问进展。小黑指着简报，计分正常、断网能用，错词隔几张再练还等他决定。" width="520"></p>

聊天已经刷了好几屏？AI 会从你上次发言往后查，把变化画成码图。所有还等你决定的事，连同建议和理由，也会一起列出来。

你离开前让 AI 检查词卡，回来后在原对话里发这句。

```text
/ketchup
```

它默认用 [`/ascii-board`](#ascii-board) 的画法，只汇报，不改文件。

> 有 1 件事等你定。答错的词，隔几张再练？

```text
刚才的检查
──────────────────────
重复加分 │ 🟢 连点只算 1 分
离线翻卡 │ 🟢 断网也能翻
```

```text
答错了「猫」
──────────────────────
马上再练 │ 猫 → 猫 → 狗 → 鸟 → 鱼
隔开再练 │ 猫 → 狗 → 鸟 → 鱼 → 猫
```

> 现在马上再练，能立刻纠错，也容易靠刚看过的答案过关。建议隔 3 张，虽然多等一会儿，更能看出你还记不记得。这样改吗？

<details>
<summary>如果没有事情等你决定呢？</summary>

你让 AI 检查读后感里的引文，回来发 `/ketchup`。

> 现在不用你做决定。2 处引文和原文一致，剩下 1 处我还在查。

想让新对话接手整个项目，用 [`/readme-master`](#readme-master) 留下项目存档。

</details>

[技能全文](skills/ketchup/SKILL.md) · [文件夹](skills/ketchup/) · [改编自 pstack](https://github.com/backnotprop/pstack/blob/main/skills/ketchup/SKILL.md) · [回目录](#skills)

---

<a name="ascii-board"></a>

### [/ascii-board](skills/ascii-board/SKILL.md) · 把答案画给你看

<p align="center"><img src="assets/skills-illustrations/18-ascii-board.png" alt="小黑把长回答理成树状码图。想听白话选 /bro，想看图解选 /eli5。" width="520"></p>

不管问什么，都可以在问题前加 `/ascii-board`。AI 会直接在聊天里用文字和符号画出重点，这就叫**码图**。像上图，一大段解释变成两条路，想听白话用 [`/bro`](#bro)，想看图解用 [`/eli5`](#eli5)。

已经有一大段回答？在同一个聊天里回这句。

```text
/ascii-board
```

**常用搭配**　[`/ketchup`](#ketchup) 找出你错过的进展和要做的选择，`/ascii-board` 把它们画出来。只发 `/ketchup` 就够了。

**单独用也行**　`/ascii-board` 10 秒动画，每秒 30 帧。电脑一张接一张地画，每张要 2 秒，得等多久？

```text
10 秒动画要画多久？
──────────────────────
每秒 30 张 × 10 秒
     ↓
总共 300 张 × 每张 2 秒
     ↓
需要 600 秒 = 10 分钟
```

> 电脑画完一张要 2 秒，播放时一秒却要放 30 张。

<details>
<summary>怎么选？用一张图看清 2 种练法的区别</summary>

**你发**　`/ascii-board` 明天看日语选中文，今晚怎么练词卡？

```text
先看词卡的哪面？
──────────────────────
先看日语 │ ねこ → 猫　 练认词
先看中文 │ 猫 → ねこ　 练回想
```

> 明天考的是认词，今晚先看日语，遮住中文自己想。

**想看哪组还得练？** 告诉 AI「每组 10 个词。动物记住了 10 个，食物 6 个，天气还没练」，再发 `/ascii-board`。

```text
每格代表 2 个词
──────────────────────
动物 │ 🟢 [#####] 10/10
食物 │ 🟡 [###--]  6/10
天气 │ ⚪ [-----]  0/10
```

</details>

也可以直接说「把刚才那段画成码图」。

[技能全文](skills/ascii-board/SKILL.md) · [文件夹](skills/ascii-board/) · [回目录](#skills)

---

<a name="favorites"></a>

## 4. GitHub 收藏

这里的项目可以单独试，不会随技能包安装。

[采访写作](#oil-write) · [桌面小猫](#pawcursor) · [单词卡片](#word-card)

<a name="oil-write"></a>

### [oil-write](https://github.com/oil-oil/oil-write) · 让 AI 采访你

<p align="center"><img src="assets/preview/oil-write.png" alt="小黑把话筒递给读者，追问哪件事让他失望。" width="435"></p>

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

<p align="center"><img src="assets/preview/pawcursor.gif" alt="作者的动作演示。小猫追着指针跑，抬爪拍它，还会蹭手。" width="620"></p>

**Windows 10 / 11（64 位）**　把鼠标移远，小猫会追过去。指针在它头顶轻轻来回移动，它会眯起眼睛蹭你。

**观察一下**　你突然把鼠标移到另一边，小猫是整个身子一起转，还是先转头？上面是作者的动作演示，镜头跟着小猫走。实际使用时桌面不动。

[看作者的玩法说明](https://github.com/miniongk/PawCursor#readme) · [回到收藏](#favorites)

---

<a name="word-card"></a>

### [单词卡片](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E5%8D%95%E8%AF%8D%E5%8D%A1%E7%89%87.org) · 李继刚的英文记忆卡

<p align="center"><img src="assets/preview/word-card.png" alt="示例词卡。小黑把太阳装进花心。sun 加 flower 组成 sunflower，向日葵。" width="480"></p>

**提示词**　输入一个英文单词，让 AI 拆开讲意思，再把联想故事、图和例句放到一张卡上。上图是手册自制的示例。

**试试看**　打开[李继刚的原文](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E5%8D%95%E8%AF%8D%E5%8D%A1%E7%89%87.org)，把代码框里的提示词复制给 AI。等它问你想记哪个词，发 `sunflower`。

> `sun` 是太阳，`flower` 是花。想象小黑把太阳装进花心，一朵向日葵就开了。
>
> I planted a sunflower. 我种了一棵向日葵。

[回到收藏](#favorites)

---

<a name="rules"></a>

## 5. 让 AI 按你的习惯做事

[AGENTS.md](AGENTS.md) 记录你希望 AI 平时怎么配合。比如你说「我没头绪」，它会给你几个方向，每个方向都说清第一步怎么试。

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

<details>
<summary>给 AI 助手看的安装说明</summary>

只有用户要求安装或更新时才操作。浏览手册或试用技能时，不改个人目录。只为当前助手安装，先确认它的个人技能目录。无法确认时先问用户。

1. 下载或更新完整仓库到长期保留的本地目录，包括根目录的两份豆包官方文档、`scripts/`、`assets/` 和 `skills/`。先核对来源和现有工作副本。只做快进更新。遇到本地修改或来源不符时保留原件，另取干净副本。
2. 先读最新版说明和安装脚本。下载完成后离线安装。只安装清单里的技能。技能正文可能提到包外工具，按实际可用情况说明，不从收藏链接另行下载。不运行技能示例，不安装额外依赖，不改模型、密钥、设置或个人规则。
3. 初次安装用第 1 条命令。用户要求更新时用第 2 条。只更新本工具有安装记录且本地未改动的技能。

在本地仓库目录执行 [skills/install.py](skills/install.py)。Factory Droid 默认安装到 `~/.factory/skills`。Windows 可把 `python3` 换成 `py -3`。

```sh
python3 skills/install.py
python3 skills/install.py --update
```

其他兼容助手需在命令后追加 `--skills-dir` 和已核实的个人技能目录。安装记录和备份在该目录同级的 `.ai-starter-kit`。更新时只在新版 `you-decide` 和 `max` 都就绪后，将有安装记录且未改动的 `your-call` 移到备份。退出码 2 表示有保留项，1 表示出错。

没有 Python 3 时，读 `skills/install.py` 里的 `NAMES` 和 `REQUIRED`。先核对 `skills/` 内各目录的 `SKILL.md` 和必需配套文件。缺件时停止并报告路径。只复制缺少的完整技能目录，跳过链接、同名项和异常项。逐项回读核对。更新时也只新增缺少的技能。

核对清单里的每个技能，报告安装结果、保留项及备份位置。提供本机仓库路径和两份豆包文档的路径，提醒用户可以让 `/seed-audio-1-5-pe` 写声音脚本。安装阶段不读取密钥、不执行配音脚本、不调用音频服务。提醒用户换个文件夹开新会话，检查技能是否启用。查线上资料需要联网，制作立体图需要 Node.js 20.10 或以上版本。小黑出图需要生图工具。

</details>

<a name="learn"></a>

## 6. 学习提示词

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

装过 [`/real-need`](#real-need) 的话，可以先拿它想清楚目标，再决定学什么。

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

[回到学习提示词](#learn) · [看技能目录](#skills)

---

<details>
<summary>来源与许可</summary>

1. [pstack](https://github.com/backnotprop/pstack) 提供了 sharpen、reframe、bro、teach 和配套的 how、why、unslop。[in-your-own-words](https://github.com/backnotprop/pstack/blob/main/skills/in-your-own-words/SKILL.md) 保留原文，补充中文触发说明。[ketchup](https://github.com/backnotprop/pstack/blob/main/skills/ketchup/SKILL.md) 用 ascii-board 的码图展示变化和待选方案。下方保留 MIT 许可。
2. grill-me 改编自 [Matt Pocock 的 skills](https://github.com/mattpocock/skills)，增加了中文引导和分轮提问。下方保留 MIT 许可。
3. [Anatomy](https://github.com/wheresryan22/anatomy) 的[许可](skills/anatomy/LICENSE)随技能保留。开关演示取自 [push-button](skills/anatomy/examples/push-button/build.mjs)，调整了配色、中文提示和自动播放。
4. deep-research 来自 [Gemini DemoLab](https://github.com/google-gemini/demolab/tree/main/skills/deep-research)，保留英文原文。见 [Apache 2.0 许可](skills/deep-research/LICENSE)。
5. ui-master 收录 [Impeccable](https://github.com/pbakaus/impeccable)、[Emil Kowalski](https://github.com/emilkowalski/skills) 等设计资料。个人称呼和专用项目路径已换成通用说法。见[来源、版本及许可](skills/ui-master/THIRD_PARTY_NOTICES.md)。
6. mentor 取自个人技能库，保留原文。eli5 参考社区通俗讲解方法，增加离线 HTML 图解。clean-intent 和 readme-master 来自个人技能库。stop-slop 的写作方法来源见[技能原文](skills/stop-slop/SKILL.md)。
7. [Ian Xiaohei Illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations/tree/0741fd1a914883e2e3b39233d046310b8ac11193/ian-xiaohei-illustrations) 由 Ian 创作。随包保留[原版技能](skills/ian-xiaohei-illustrations/)、[MIT 许可](skills/ian-xiaohei-illustrations/LICENSE)和[作者说明](skills/ian-xiaohei-illustrations/NOTICE.md)。[技能演示](#ian-xiaohei-illustrations)中的《信任桥》和《想法压机》为 Ian 原画，其他示例为手册按这套方法生成的插图。
8. real-need、you-decide、max 和 ascii-board 来自个人技能库。you-decide 去掉了对私人规则文档的引用，ascii-board 的模板隐去了项目和人员信息。
9. [PawCursor 动作演示](https://github.com/miniongk/PawCursor/blob/main/docs/actions.gif) 来自 miniongk 的 [PawCursor](https://github.com/miniongk/PawCursor)，保留原图和下方 MIT 许可。
10. [花叔设计 4.1.0](https://github.com/alchaincyf/huashu-design/tree/a2a4e94041c445cf87ff3d1d316c40c10178c305) 随包保留[原版技能](skills/huashu-design/)和 [MIT 许可](skills/huashu-design/LICENSE)。示例贴纸另按 [PolyForm Shield 1.0.0](skills/huashu-design/assets/style-specimens/xhs/_kit/stickers/LICENSE.md) 授权。手册用 Stage 制作了[小球下落](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/free-fall.html)，动图录自该网页。离线时双击 `assets/free-fall.html` 即可操作，文件内保留了花叔设计、React 和 React DOM 的许可。
11. [NOCT 50](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/noct.html) 是手册自制的代码动画。使用 [Three.js](https://github.com/mrdoob/three.js/tree/r180)、花叔设计 Stage 和 React，许可随网页保留。
12. [SeedAudio 提示词优化技能](skills/seed-audio-1-5-pe/)取自火山方舟官方发布源，随包版本 0.0.2。两份文档是火山引擎提供的 Markdown 原件，于 2026-12-27 核对。[语音合成 3.0 官网](https://docs.volcengine.com/docs/doubao-voice/seed-tts-3-0-http-streaming?lang=zh)于 12 月 21 日更新，[音频生成 1.5 官网](https://docs.volcengine.com/docs/ark/generate-audio-api?lang=zh)于 12 月 24 日更新。门外小猫的故事是手册示例。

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

[技能文件夹](skills/) · [插图](assets/skills-illustrations/)
