# AI 入门包

12 个常用技能和一本能动手试的中文手册。打开 [AI 使用手册](./AI使用手册.html) 的本地文件就可以离线体验。GitHub 文件页显示网页源码。

## 1. 怎么装

把下面这句话发给能联网、能读写本地文件的 AI 助手。

> 帮我安装 https://github.com/hongweiok2021-ai/ai-starter-kit 里的技能。

助手需要支持 `SKILL.md`。请它把仓库下载到本机，读 [AGENTS.md](AGENTS.md)，再按当前助手使用的目录安装。换个文件夹开新对话，试试 `/eli5 像素是什么？`。不同助手的技能入口可能不同。

## 2. 怎么用

手册里有 24 个技能示例。上下文已经够用时，只输入技能名。材料还没给 AI，就在技能名后加原文或问题。

| 想做什么 | 试试 |
| --- | --- |
| 画图讲懂一个概念，或者听懂刚才那句话 | [eli5](skills/eli5/SKILL.md) · [bro](skills/bro/SKILL.md) |
| 把一个想法问透，把散乱的话理顺，把问题问深 | [grill-me](skills/grill-me/SKILL.md) · [clean-intent](skills/clean-intent/SKILL.md) · [sharpen](skills/sharpen/SKILL.md) |
| 查原文、读懂作品、做可操作的立体图 | [deep-research](skills/deep-research/SKILL.md) · [teach](skills/teach/SKILL.md) · [anatomy](skills/anatomy/SKILL.md) |
| 用专业词说准要求、打磨界面、去掉文章里的 AI 腔 | [reframe](skills/reframe/SKILL.md) · [ui-master](skills/ui-master/SKILL.md) · [stop-slop](skills/stop-slop/SKILL.md) |
| 给项目存档，换个 AI 接着做 | [readme-master](skills/readme-master/SKILL.md) |

## 3. 怎么更新

> 更新 https://github.com/hongweiok2021-ai/ai-starter-kit 里的技能。

请助手获取新版后再更新。原来装过的同名技能、自己改过的文件都会保留。更新会留下旧版备份，旧版手动安装的技能没有安装记录，默认跳过。

## 4. 安装细节

在本地仓库目录执行 [install.py](install.py)。Factory Droid 默认安装到 `~/.factory/skills`。Windows 可把 `python3` 换成 `py -3`。

```sh
python3 install.py
python3 install.py --update
```

其他兼容助手需在命令后追加 `--skills-dir` 和已核实的个人技能目录。安装记录和备份在该目录同级的 `.ai-starter-kit`。退出码 2 表示有同名项保留，1 表示出错。安装器不会配置账号、模型或密钥，不运行技能里的示例程序。查线上资料需要联网，制作立体图需要 Node.js 20.10 或以上版本。

## 5. 文件和来源

- [技能目录](skills/) 提供技能正文和配套文件。[插图](assets/skills-illustrations/)和[开关演示](assets/push-button.html)随手册一起使用。
- [来源与许可](THIRD_PARTY_NOTICES.md) 列出第三方材料和改编情况。手册里的 GitHub 收藏只供阅读。
