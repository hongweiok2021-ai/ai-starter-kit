## [/ketchup](../../skills/ketchup/SKILL.md) · 看进展，找出要我定的事

<p align="center"><img src="../skills-illustrations/17-ketchup.png" alt="学生回来问进展。小黑指着简报，计分正常、断网能用，错词隔几张再练还等他决定。" width="520"></p>

聊天已经刷了好几屏？AI 会从你上次发言往后查，把变化画成码图。所有还等你决定的事，连同建议和理由，也会一起列出来。

你离开前让 AI 检查词卡，回来后在原对话里发这句。

```text
/ketchup
```

它默认用 [`/ascii-board`](ascii-board.md) 的画法，只汇报，不改文件。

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

想让新对话接手整个项目，用 [`/readme-master`](readme-master.md) 留下项目存档。

</details>

[技能全文](../../skills/ketchup/SKILL.md) · [文件夹](../../skills/ketchup/) · [改编自 pstack](https://github.com/backnotprop/pstack/blob/main/skills/ketchup/SKILL.md) · [回目录](../../README.md#skills)
