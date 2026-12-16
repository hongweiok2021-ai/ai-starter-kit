[![AI 使用手册 · 把一大段要求，缩成一个词。点击打开互动手册](assets/preview/cover.png)](https://hongweiok2021-ai.github.io/ai-starter-kit/)

<h1 align="center">AI Starter Kit</h1>

<p align="center">
  <a href="https://hongweiok2021-ai.github.io/ai-starter-kit/"><strong>打开互动手册 ↗</strong></a>　·　
  <a href="#install">安装和更新</a>　·　
  <a href="#skills">挑一个技能</a>　·　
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

装好后，换个文件夹开新对话，试试 `/eli5 像素是什么？`。想离线看手册，双击下载目录里的 `AI使用手册.html`。

以后想用新版，发这句。

```text
更新 https://github.com/hongweiok2021-ai/ai-starter-kit 里的技能。
```

更新会备份旧版。你改过的技能、原来就有的同名技能都会保留。

<a id="skills"></a>

## 3. 挑一个技能

AI 已经知道你在做什么时，只输入技能名就行。开始新话题时，在技能名后加上原文或问题。点技能名看演示，手册里也能看技能全文。

| 想做什么 | 试试 |
| --- | --- |
| 画图讲懂一个概念，或者听懂刚才那句话 | [/eli5](https://hongweiok2021-ai.github.io/ai-starter-kit/#eli5) · [/bro](https://hongweiok2021-ai.github.io/ai-starter-kit/#bro) |
| 把一个想法问透，把散乱的话理顺，把问题问深 | [/grill-me](https://hongweiok2021-ai.github.io/ai-starter-kit/#grill-me) · [/clean-intent](https://hongweiok2021-ai.github.io/ai-starter-kit/#clean-intent) · [/sharpen](https://hongweiok2021-ai.github.io/ai-starter-kit/#sharpen) |
| 查原文、读懂作品、做可操作的立体图 | [/deep-research](https://hongweiok2021-ai.github.io/ai-starter-kit/#deep-research) · [/teach](https://hongweiok2021-ai.github.io/ai-starter-kit/#teach) · [/anatomy](https://hongweiok2021-ai.github.io/ai-starter-kit/#anatomy) |
| 用专业词说准要求、打磨界面、去掉文章里的 AI 腔 | [/reframe](https://hongweiok2021-ai.github.io/ai-starter-kit/#reframe) · [/ui-master](https://hongweiok2021-ai.github.io/ai-starter-kit/#ui-master) · [/stop-slop](https://hongweiok2021-ai.github.io/ai-starter-kit/#stop-slop) |
| 给项目存档，换个 AI 接着做 | [/readme-master](https://hongweiok2021-ai.github.io/ai-starter-kit/#readme-master) |

<details>
<summary>给 AI 助手看的安装说明</summary>

接手先读 [AGENTS.md](AGENTS.md)，确认当前助手的个人技能目录。

在本地仓库目录执行 [install.py](install.py)。Factory Droid 默认安装到 `~/.factory/skills`。Windows 可把 `python3` 换成 `py -3`。

```sh
python3 install.py
python3 install.py --update
```

其他兼容助手需在命令后追加 `--skills-dir` 和已核实的个人技能目录。安装记录和备份在该目录同级的 `.ai-starter-kit`。退出码 2 表示有同名项保留，1 表示出错。安装器不会配置账号、模型或密钥，不运行技能里的示例程序。查线上资料需要联网，制作立体图需要 Node.js 20.10 或以上版本。

</details>

[技能文件夹](skills/) · [插图](assets/skills-illustrations/) · [来源与许可](THIRD_PARTY_NOTICES.md)
