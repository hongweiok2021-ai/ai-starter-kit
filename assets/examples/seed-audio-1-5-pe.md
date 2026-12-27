## [/seed-audio-1-5-pe](../../skills/seed-audio-1-5-pe/SKILL.md) · 把一句剧情写成有台词和音效的声音脚本

<p align="center"><img src="../skills-illustrations/21-seed-audio.png" alt="门外传来沙沙声。第 3 秒小黑轻声问「谁呀？」第 6 秒，一只猫探头叫了一声。" width="600"></p>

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
| 朗读台词 | [生成配音_v3.py](../../scripts/生成配音_v3.py) | `VOLC_AUDIO_API_KEY` |
| 按声音脚本生成 | [生成音频_seed1.5.py](../../scripts/生成音频_seed1.5.py) | `ARK_API_KEY` |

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

**仓库根目录的官方文档**　[豆包语音合成 3.0](../../豆包语音合成3.0.md) · [豆包音频生成 1.5](../../豆包音频生成1.5.md)

[技能全文](../../skills/seed-audio-1-5-pe/SKILL.md) · [文件夹](../../skills/seed-audio-1-5-pe/) · [来源 · 火山方舟](https://docs.volcengine.com/docs/ark/seed-audio-1-5?lang=zh) · [回目录](../../README.md#skills)
