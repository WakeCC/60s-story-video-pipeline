#!/usr/bin/env python3
"""Story Studio 豆包配音适配器（本地接线，2026-12-20）。

原始 doubao_tts.py 需要原始 API Key 走 WebSocket；本机 Key 在 Muse
Secure Vault（custom.doubao 连接器）中不可导出。本适配器保持相同
命令行接口，实际合成转调连接器 helper（SSE 接口，seed-tts-2.0），
Key 不进命令行、文件或日志。
"""
import argparse
import subprocess
import sys
from pathlib import Path

HELPER = Path.home() / "workspace/custom-connectors/custom.doubao/bin/doubao.py"
DEFAULT_SPEAKER = "zh_female_tianmeiyueyue_uranus_bigtts"  # 甜美悦悦，视频号旁白默认


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--text-file", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--speaker", default=DEFAULT_SPEAKER)
    p.add_argument("--resource-id", default="seed-tts-2.0")
    p.add_argument("--model")
    p.add_argument("--speech-rate", type=int, default=0)
    p.add_argument("--voice-confirmed", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    text = args.text_file.read_text(encoding="utf-8").strip()
    if not text:
        print("文本为空", file=sys.stderr)
        return 2
    if args.dry_run:
        print(f"dry-run ok: {len(text)} 字 speaker={args.speaker} resource={args.resource_id}")
        return 0
    if not args.voice_confirmed:
        print("未确认音色：加 --voice-confirmed 后再合成", file=sys.stderr)
        return 2
    if args.output.exists():
        print(f"输出已存在，不重复收费合成: {args.output}", file=sys.stderr)
        return 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, str(HELPER), "tts", "--text", text,
           "--speaker", args.speaker, "--out", str(args.output),
           "--resource-id", args.resource_id,
           "--speech-rate", str(args.speech_rate)]
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())
