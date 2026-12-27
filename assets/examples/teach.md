## [/teach](../../skills/teach/SKILL.md) · 看懂代码怎么运行，为什么这样写

<p align="center"><img src="../skills-illustrations/08-teach.png" alt="小黑掀开答题网页，露出 score++。正是这行代码让分数从 6 变成 7。" width="520"></p>

打开项目，指给 AI 看哪里没懂。它会顺着代码讲清一次操作怎么完成，再查当初为什么这样设计。查不到的原因会说明。你追问，它再往下讲。

原技能用英语回答，下面用中文演示。

```text
/teach 答对时，哪行代码
让分数从 6 变成了 7？
```

> 看答对时执行的 `score++`。`score` 存着分数，`++` 让它加 1。试试再答对下一题，分数会变成 8。展开下面的例子就能看到这行代码。

<p align="center"><img src="../preview/teach.gif" alt="在第 3 张「鸟」点下一张，回到第 1 张「猫」，再翻到狗和鸟。" width="620"></p>

**你发**　`/teach` 只有 3 张词卡，为什么翻不完？

> 看「下一张」按钮的代码。如果你已经在最后一张，再点一次，它就把位置调回开头。所以你看到的是**猫 → 狗 → 鸟 → 猫**。试试在「鸟」那张再点一下。

<details>
<summary>再看一个例子 · 连点正确答案，为什么只加 1 分？</summary>

**你发**　`/teach` 为什么我连点两次「猫」，只加了 1 分？

> 每道题都有个叫 `credited` 的记号，意思是「加过分了」。第一次答对，网页加 1 分，顺手做个记号。再点时，`if (credited) return` 让它看到记号就停下。换一道题，记号才会清掉。

<p align="center"><img src="../preview/score.gif" alt="连点两次猫，只加 1 分。到下一题点狗，得分变成 2。" width="390"></p>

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

- [`/how`](../../skills/how/SKILL.md) 追踪代码怎么运行。[文件夹](../../skills/how/)
- [`/why`](../../skills/why/SKILL.md) 查改动记录，找出当时的理由。[文件夹](../../skills/why/)
- [`/unslop`](../../skills/unslop/SKILL.md) 删掉解释里的套话。[文件夹](../../skills/unslop/)

[技能全文](../../skills/teach/SKILL.md) · [文件夹](../../skills/teach/) · [来源 · pstack](https://github.com/backnotprop/pstack/blob/main/skills/teach/SKILL.md) · [回目录](../../README.md#skills)
