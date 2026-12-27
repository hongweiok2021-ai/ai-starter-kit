"""豆包语音合成 3.0。只将台词与声音设置交给语音服务。"""
from __future__ import annotations

import os
import argparse, base64, json, pathlib, sys, urllib.error, urllib.parse, urllib.request, uuid


def synthesize(
    *,
    voice_id: str,
    text: str,
    out_path: pathlib.Path,
    model_id: str = 'doubao-seed-tts-3.0',
    language_code: str = 'auto',
    fmt: str = 'mp3',
    sample_rate: int = 24000,
    bit_rate: int = 64000,
    speed: float = 1.0,
    volume: float = 1.0,
    pitch: int = 0,
    instructions: list[str] | None = None,
    dry_run: bool = False,
    enable_subtitle: bool = False,
    silence_duration: int = 0,
    session_id: str | None = None,
    enable_markdown_filter: bool = True,
) -> tuple[pathlib.Path, list[dict]]:
    url = f'https://voice.cn-beijing.volces.com/api/v3/text-to-speech/{urllib.parse.quote(voice_id, safe="")}/streaming'

    output_format = {'format': fmt, 'sample_rate': sample_rate}
    if fmt != 'pcm':
        output_format['bit_rate'] = bit_rate

    body: dict = {
        'text': text,
        'model_id': model_id,
        'language_code': language_code,
        'output_format': output_format,
        'voice_settings': {
            'speed': speed,
            'volume': volume,
            'pitch': pitch,
            'instructions': instructions or [],
        },
        'enable_subtitle': enable_subtitle,
        'enable_markdown_filter': enable_markdown_filter,
        'silence_duration': silence_duration,
    }
    if session_id:
        body['session_id'] = session_id

    if dry_run:
        print(json.dumps(body, ensure_ascii=False, indent=2))
        return out_path, []
    key = os.environ.get("VOLC_AUDIO_API_KEY", "").strip()
    if not key:
        sys.exit("请先在本机配置 VOLC_AUDIO_API_KEY。")
    if out_path.exists() or (enable_subtitle and out_path.with_suffix(".json").exists()):
        sys.exit("已有同名文件，请换一个输出文件名。")
    headers = {
        'Content-Type': 'application/json',
        'X-Api-Key': key,
        'X-Request-Id': str(uuid.uuid4()),
    }
    req = urllib.request.Request(url, json.dumps(body, ensure_ascii=False).encode('utf-8'), headers)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    audio_chunks = bytearray()
    alignments: list[dict] = []
    final_reason = None

    try:
        with opener.open(req, timeout=180) as resp:
            for raw in resp:
                line = raw.decode('utf-8').strip()
                if not line:
                    continue
                ev = json.loads(line)
                etype = ev.get('event')
                if etype == 'audio' and ev.get('audio'):
                    audio_chunks.extend(base64.b64decode(ev['audio']))
                elif etype == 'alignment':
                    alignments.append(ev)
                elif etype == 'final':
                    final_reason = ev.get('reason')
                elif etype == 'error':
                    sys.exit('服务端合成失败，请检查音色和参数。')
    except urllib.error.HTTPError as e:
        sys.exit(f"请求失败（HTTP {e.code}），请检查语音服务是否开通、音色和参数是否匹配。")
    except (OSError, ValueError, AttributeError):
        sys.exit("连接失败或响应格式异常，请先核对本次请求结果。")
    if not audio_chunks or final_reason != "TTS_STREAM_FINAL_REASON_CLOSED":
        sys.exit("没有收到完整音频。请先核对本次请求结果。")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(audio_chunks)
    if enable_subtitle:
        sub_path = out_path.with_suffix('.json')
        sub_path.write_text(json.dumps({'alignments': alignments}, ensure_ascii=False, indent=2), encoding='utf-8')
    return out_path, alignments


def main() -> None:
    p = argparse.ArgumentParser(description='豆包语音合成 3.0 通用配音脚本')
    p.add_argument('--dry-run', action='store_true', help='仅预览请求体，不联网')
    p.add_argument('--voice', required=True, help='3.0 音色 ID')
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--text', help='待合成文本')
    g.add_argument('--text-file', help='待合成文本文件路径（UTF-8）')
    p.add_argument('--out', required=True, help='输出音频路径（如 配音/旁白.mp3）')
    p.add_argument('--model', default='doubao-seed-tts-3.0')
    p.add_argument('--lang', default='auto', help='语种/方言码，如 zh-CN、zh-CN-x-sichuan')
    p.add_argument('--format', default='mp3', choices=['mp3', 'pcm', 'ogg_opus'])
    p.add_argument('--sample-rate', type=int, default=24000)
    p.add_argument('--bit-rate', type=int, default=64000)
    p.add_argument('--speed', type=float, default=1.0, help='语速 0.5–2.0')
    p.add_argument('--volume', type=float, default=1.0, help='音量 0.5–2.0')
    p.add_argument('--pitch', type=int, default=0, help='音高 -12–12')
    p.add_argument('--instructions', action='append', default=[], help='表达指令，如 "温和自然"，可重复传入')
    p.add_argument('--subtitle', action='store_true', help='同时输出同名 .json 字词级时间戳')
    p.add_argument('--silence-ms', type=int, default=0, help='句尾追加静音毫秒数 0–30000')
    p.add_argument('--session-id', default=None, help='多轮连贯上下文 UUID')
    args = p.parse_args()

    text = args.text if args.text is not None else pathlib.Path(args.text_file).read_text(encoding='utf-8').strip()
    if not text.strip():
        p.error("台词不能为空")
    out_path, alignments = synthesize(
        dry_run=args.dry_run,
        voice_id=args.voice,
        text=text,
        out_path=pathlib.Path(args.out),
        model_id=args.model,
        language_code=args.lang,
        fmt=args.format,
        sample_rate=args.sample_rate,
        bit_rate=args.bit_rate,
        speed=args.speed,
        volume=args.volume,
        pitch=args.pitch,
        instructions=args.instructions,
        enable_subtitle=args.subtitle,
        silence_duration=args.silence_ms,
        session_id=args.session_id,
    )
    if args.dry_run:
        return
    print(f'完成：{out_path}（{out_path.stat().st_size / 1024:.1f} KB，字幕段数 {len(alignments)}）')


if __name__ == '__main__':
    main()
