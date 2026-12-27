"""豆包 Seed Audio 1.5。提交文字或用户明确指定的参考素材，下载成品。"""
import urllib.error
import urllib.parse
import argparse
import json
import os
import pathlib
import sys
import urllib.request

ENDPOINT = "https://ark.cn-beijing.volces.com/api/v3/contents/generations"
MODEL = "doubao-seed-audio-1-5-261128"


def build_payload(a):
    text = a.prompt
    if a.prompt_file:
        text = pathlib.Path(a.prompt_file).read_text(encoding="utf-8")
    content = []
    if text:
        content.append({"type": "text", "text": text})
    for r in a.ref or []:
        content.append({"type": "audio_url", "audio_url": {"url": r}, "role": "reference_audio"})
    if a.video:
        content.append({"type": "video_url", "video_url": {"url": a.video}, "role": "reference_video"})
    if a.image:
        content.append({"type": "image_url", "image_url": {"url": a.image}, "role": "reference_image"})
    if not content:
        sys.exit("必须提供 --prompt 或 --prompt-file")

    audio_config = {"sample_rate": a.sample_rate}
    for k in ("speech_rate", "loudness_rate", "pitch_rate"):
        v = getattr(a, k)
        if v is not None:
            audio_config[k] = v

    payload = {
        "model": MODEL,
        "content": content,
        "output_format": a.format,
        "audio_config": audio_config,
        "watermark": a.watermark,
    }
    include = []
    if a.subtitle:
        include += ["subtitles.srt", "subtitles.jsonl"]
    if a.video and a.with_video:
        include.append("video_url")
    if include:
        payload["include"] = include
    return payload


def download(url, path):
    if urllib.parse.urlsplit(url).scheme != "https":
        sys.exit("未收到有效的 HTTPS 下载地址。")
    if path.exists():
        sys.exit("文件已存在，请更换输出名。")
    # 使用独立的下载请求，生成接口的凭据不随下载请求发送。
    with urllib.request.urlopen(url, timeout=300) as r:
        data = r.read()
    if not data:
        sys.exit("未收到文件内容。")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as f:
        f.write(data)
    print(f"已保存：{path}")


def main():
    p = argparse.ArgumentParser(description="豆包 Seed Audio 1.5 音频生成（同步）")
    p.add_argument("--prompt", help="提示词正文（要有对白时请写出具体台词）")
    p.add_argument("--prompt-file", help="提示词文件（UTF-8）")
    p.add_argument("--ref", action="append", help="参考音频/音色，可重复，最多 6 个：https URL、speaker://<ID>、file://<ID>")
    p.add_argument("--video", help="参考视频 URL（TV2A / TAV2A，4–360 秒，mp4/mov）")
    p.add_argument("--image", help="参考人物图片 URL（TI2A，不能和音频/视频同传）")
    p.add_argument("--with-video", action="store_true", help="带参考视频时同时下载配好音的成品视频")
    p.add_argument("--out", required=True, help="输出音频路径，如 配音/旁白.wav")
    p.add_argument("--format", default="wav", choices=["wav", "mp3", "pcm", "ogg_opus"])
    p.add_argument("--sample-rate", type=int, default=48000, help="默认 48000（ogg_opus 只支持 48000）")
    p.add_argument("--speech-rate", type=int, help="语速 [-50,100]，0 不变；输出成品视频时不要用")
    p.add_argument("--loudness-rate", type=int, help="音量 [-50,100]")
    p.add_argument("--pitch-rate", type=int, help="音调 [-12,12]")
    p.add_argument("--subtitle", action="store_true", help="下载同名 .srt（句级）和 .jsonl（字级）字幕")
    p.add_argument("--watermark", action="store_true", help="结尾加音频水印（默认不加）")
    p.add_argument("--dry-run", action="store_true", help="只打印请求体，不发请求")
    a = p.parse_args()

    if not (a.prompt or a.prompt_file) or (a.prompt and a.prompt_file):
        p.error("请提供 --prompt 或 --prompt-file 其中一项。")
    payload = build_payload(a)
    if a.dry_run:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    key = os.environ.get("ARK_API_KEY", "").strip()
    if not key:
        sys.exit("请先在本机配置 ARK_API_KEY。")
    out = pathlib.Path(a.out)
    targets = [out]
    if a.subtitle:
        targets.extend(out.with_suffix(ext) for ext in (".srt", ".jsonl"))
    if a.with_video:
        targets.append(out.with_suffix(".mp4"))
    if any(path.exists() for path in targets):
        sys.exit("已有同名文件，请换一个输出文件名。")
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            resp = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"请求失败（HTTP {e.code}），请检查方舟模型权限和参数。")
    if resp.get("error"):
        sys.exit("服务端生成失败，请在控制台查看记录。")
    content = resp.get("content") or {}
    audios = content.get("audios") or []
    if not audios:
        sys.exit("没有收到音频地址，请在控制台核对结果。")
    for i, audio in enumerate(audios):
        target = out if i == 0 else out.with_name(f"{out.stem}_{i + 1}{out.suffix}")
        download(audio["url"], target)
    for sub in content.get("subtitles") or []:
        fmt = sub.get("format", "").lower().split(".")[-1]
        if fmt in ("srt", "jsonl"):
            download(sub["url"], out.with_suffix("." + fmt))
    if a.with_video and content.get("video_url"):
        download(content["video_url"], out.with_suffix(".mp4"))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        sys.exit("生成或下载未完成。请先查控制台记录，避免重复提交。")
