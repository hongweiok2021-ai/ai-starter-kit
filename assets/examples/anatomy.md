## [/anatomy](../../skills/anatomy/SKILL.md) · 做能操作的立体模型

<p align="center"><img src="../preview/anatomy.gif" alt="按下开关，铜片接通电路，灯泡亮起。松开后弹簧复位，灯灭。" width="520"></p>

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

<p align="center"><img src="../skills-illustrations/09-anatomy.png" alt="小黑转动摇柄，大轮转 1 圈，小轮就转 2 圈。" width="380"></p>

> 两个外齿轮咬在一起，转向相反。大轮顺时针转半圈，走过 12 个齿，小轮就逆时针转了 1 圈。大轮转满 1 圈，小轮就转了 **2 圈**。

看现成的模型只要浏览器。按这套技能制作新模型，需要 Node.js 20.10 或更高版本，用 Chrome 或 Chromium 检查效果。

</details>

也可说「把机械键盘的按键做成可以按下、松开的立体讲解网页」

[技能全文](../../skills/anatomy/SKILL.md) · [文件夹](../../skills/anatomy/) · [来源 · Ryan](https://github.com/wheresryan22/anatomy) · [回目录](../../README.md#skills)
