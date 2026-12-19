[![AI 使用手册 · 把一大段要求，缩成一个词。点击打开互动手册](assets/preview/cover.png)](https://hongweiok2021-ai.github.io/ai-starter-kit/)

<h1 align="center">AI Starter Kit</h1>

<p align="center">
  <a href="https://hongweiok2021-ai.github.io/ai-starter-kit/"><strong>打开互动手册 ↗</strong></a>　·　
  <a href="#install">安装和更新</a>　·　
  <a href="#skills">挑一个技能</a>　·　
  <a href="AGENTS.md">AI 协作规则</a>　·　
  <a href="https://hongweiok2021-ai.github.io/ai-starter-kit/#oil-write">GitHub 收藏</a>
</p>

把经常对 AI 说的要求和步骤存起来，就是一个技能（Skill）。比如 AI 刚说了一堆你没听懂的话，回一句 `/bro`，它就会把刚才的回答换成大白话。

有些技能也能自动触发。比如你说「把这段口述整理一下」，支持自动选择技能的助手就可能用上 `/clean-intent`。

## 1. 点图试试

### 1.1　[/eli5 · 画面是怎么动起来的？](https://hongweiok2021-ai.github.io/ai-starter-kit/#eli5)

[![点蓝圆，直径从 40 像素变到 80 像素。再点一次，恢复原样。](assets/preview/eli5.gif)](https://hongweiok2021-ai.github.io/ai-starter-kit/#eli5)

### 1.2　[/teach · 只有 3 张词卡，为什么翻不完？](https://hongweiok2021-ai.github.io/ai-starter-kit/#teach)

[![词卡翻到第 3 张，再点下一张就会回到第 1 张。](assets/preview/teach.gif)](https://hongweiok2021-ai.github.io/ai-starter-kit/#teach)

### 1.3　[/anatomy · 按住开关，里面发生了什么？](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/push-button.html)

[![按住开关，铜片接通电路，灯泡亮起来。松开后弹簧复位，灯泡熄灭。](assets/preview/anatomy.gif)](https://hongweiok2021-ai.github.io/ai-starter-kit/assets/push-button.html)

<a id="install"></a>

## 2. 安装和更新

把下面这句话发给能联网、能读写本地文件、支持 `SKILL.md` 的 AI 助手。

```text
帮我安装 https://github.com/hongweiok2021-ai/ai-starter-kit 里的技能。
```

已下载文件夹时，用 AI 助手打开整个文件夹，直接说「帮我安装这套技能」。

装好后，换个文件夹开新对话，试试 `/eli5 像素是什么？`。想离线看手册，双击下载目录里的 `index.html`。

以后想用新版，发这句。

```text
更新 https://github.com/hongweiok2021-ai/ai-starter-kit 里的技能。
```

更新会备份旧版。你改过的技能、原来就有的同名技能都会保留。

### 2.1 让 AI 按你习惯的方式做事

[AGENTS.md](AGENTS.md) 写的是平时怎么配合。比如你说「我没头绪」，AI 会给你几个方向，每个都告诉你第一步怎么试。

安装技能不会改你的个人规则。想在别的项目里用这套规则，可以把下面这句话发给支持 `AGENTS.md` 的助手。

```text
把 https://github.com/hongweiok2021-ai/ai-starter-kit 里的 AGENTS.md 用到当前项目。已有规则时，先给我看合并建议，别覆盖原件。
```

<a id="skills"></a>

## 3. 挑一个技能

AI 已经知道你在做什么时，只输入技能名就行。开始新话题时，在技能名后加上原文或问题。点技能名看演示，手册里也能看技能全文。

| 想做什么 | 试试 |
| --- | --- |
| 画图讲懂一个概念，或者听懂刚才那句话 | [/eli5](https://hongweiok2021-ai.github.io/ai-starter-kit/#eli5) · [/bro](https://hongweiok2021-ai.github.io/ai-starter-kit/#bro) |
| 把一个想法问透，把散乱的话理顺，把问题问深 | [/grill-me](https://hongweiok2021-ai.github.io/ai-starter-kit/#grill-me) · [/clean-intent](https://hongweiok2021-ai.github.io/ai-starter-kit/#clean-intent) · [/sharpen](https://hongweiok2021-ai.github.io/ai-starter-kit/#sharpen) |
| 查原文、读懂作品、做可操作的立体图 | [/deep-research](https://hongweiok2021-ai.github.io/ai-starter-kit/#deep-research) · [/teach](https://hongweiok2021-ai.github.io/ai-starter-kit/#teach) · [/anatomy](https://hongweiok2021-ai.github.io/ai-starter-kit/#anatomy) |
| 用专业词说准要求、打磨界面、去掉文章里的 AI 腔 | [/reframe](https://hongweiok2021-ai.github.io/ai-starter-kit/#reframe) · [/ui-master](https://hongweiok2021-ai.github.io/ai-starter-kit/#ui-master) · [/stop-slop](https://hongweiok2021-ai.github.io/ai-starter-kit/#stop-slop) |
| 给文章配图，让小黑把一句话演出来 | [/ian-xiaohei-illustrations](https://hongweiok2021-ai.github.io/ai-starter-kit/#ian-xiaohei-illustrations) · [看 Ian 的原图](https://hongweiok2021-ai.github.io/ai-starter-kit/#github-ian-xiaohei-illustrations) |
| 给项目存档，换个 AI 接着做 | [/readme-master](https://hongweiok2021-ai.github.io/ai-starter-kit/#readme-master) |

小黑配图已收进技能包。问「这段怎么配图？」能拿到画面方案。想直接画出来，AI 助手还得能调用生图工具。

## 4. GitHub 收藏

- [oil-write](https://github.com/oil-oil/oil-write)　让 AI 采访你，从自己的经历写起。仅收藏。
- [Ian Xiaohei Illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations)　看看 Ian 怎么把「信任」画成一座桥。原版技能随包安装。

<details>
<summary>给 AI 助手看的安装说明</summary>

只有用户要求安装或更新时才操作。浏览手册或试用技能时，不改个人目录。只为当前助手安装，先确认它的个人技能目录。无法确认时先问用户。

1. 下载或更新仓库时，先核对来源和现有工作副本。只做快进更新。遇到本地修改或来源不符时保留原件，另取干净副本。
2. 先读最新版说明和安装脚本。下载完成后离线安装。只安装清单里的技能，不从收藏链接另行下载。不运行技能示例，不安装额外依赖，不改模型、密钥、设置或个人规则。
3. 初次安装用第 1 条命令。用户要求更新时用第 2 条。只更新本工具有安装记录且本地未改动的技能。

在本地仓库目录执行 [skills/install.py](skills/install.py)。Factory Droid 默认安装到 `~/.factory/skills`。Windows 可把 `python3` 换成 `py -3`。

```sh
python3 skills/install.py
python3 skills/install.py --update
```

其他兼容助手需在命令后追加 `--skills-dir` 和已核实的个人技能目录。安装记录和备份在该目录同级的 `.ai-starter-kit`。退出码 2 表示有同名项保留，1 表示出错。

没有 Python 3 时，读 `skills/install.py` 里的 `NAMES` 和 `REQUIRED`。先核对 `skills/` 内各目录的 `SKILL.md` 和必需配套文件。缺件时停止并报告路径。只复制缺少的完整技能目录，跳过链接、同名项和异常项。逐项回读核对。更新时也只新增缺少的技能。

报告安装结果和备份位置。提醒用户换个文件夹开新会话，检查技能是否启用。查线上资料需要联网，制作立体图需要 Node.js 20.10 或以上版本。

</details>

<details>
<summary>来源与许可</summary>

1. [pstack](https://github.com/backnotprop/pstack) 提供了 sharpen、reframe 的正文和 bro、teach 的改编基础。teach 也借鉴了 how 和 why。下方保留 MIT 许可。
2. grill-me 改编自 [Matt Pocock 的 skills](https://github.com/mattpocock/skills)，增加了中文引导和分轮提问。下方保留 MIT 许可。
3. [Anatomy](https://github.com/wheresryan22/anatomy) 的[许可](skills/anatomy/LICENSE)随技能保留。开关演示取自 [push-button](skills/anatomy/examples/push-button/build.mjs)，调整了配色、中文提示和自动播放。
4. deep-research 改编自 [Gemini DemoLab](https://github.com/google-gemini/demolab/tree/main/skills/deep-research)，针对中文资料核对和助手的联网条件做了调整。见 [Apache 2.0 许可](skills/deep-research/LICENSE)。
5. ui-master 收录 [Impeccable](https://github.com/pbakaus/impeccable) 的设计参考。见[来源、版本及许可](skills/ui-master/THIRD_PARTY_NOTICES.md)。
6. eli5 参考社区通俗讲解方法，增加离线 HTML 图解。clean-intent 和 readme-master 来自个人技能库。stop-slop 的写作方法来源见[技能原文](skills/stop-slop/SKILL.md)。
7. [Ian Xiaohei Illustrations](https://github.com/helloianneo/ian-xiaohei-illustrations/tree/0741fd1a914883e2e3b39233d046310b8ac11193/ian-xiaohei-illustrations) 由 Ian 创作。随包保留[原版技能](skills/ian-xiaohei-illustrations/)、[MIT 许可](skills/ian-xiaohei-illustrations/LICENSE)和[作者说明](skills/ian-xiaohei-illustrations/NOTICE.md)。收藏区展示 Ian 的原图。技能演示用的是手册按这套方法生成的插图。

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

</details>

[技能文件夹](skills/) · [插图](assets/skills-illustrations/)
