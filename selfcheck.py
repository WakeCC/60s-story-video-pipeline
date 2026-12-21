#!/usr/bin/env python3
"""自检: 总控技能已装/依赖技能齐全度/无密钥/ffmpeg与python"""
import os, shutil, sys
CORE = ["story-video-pipeline"]
DEPS = ["story-studio","fixed_camera_video_series","muse-video-prompt-skill",
"volcengine-doubao","multi-voice-dubbing","narrated_video_music_mix","sfx-library",
"elevenlabs-sound-effects","video-restore","scenario-video-color-grade",
"remotion-captions","cover-title-analytics","social-video-reframe","rea-video","ai-video-replica"]
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/workspace/custom-skills")
ok = True
for n in CORE:
    p = os.path.join(dest, n, "SKILL.md")
    print(f"{'OK   ' if os.path.isfile(p) else '缺失 '} {n}"); ok = ok and os.path.isfile(p)
missing = [n for n in DEPS if not os.path.isfile(os.path.join(dest, n, "SKILL.md"))]
print(f"依赖技能: 已装 {len(DEPS)-len(missing)}/{len(DEPS)}" + (f",缺 {', '.join(missing)}(见DEPENDENCIES.md)" if missing else ""))
for root, _, files in os.walk(dest):
    for f in files:
        if f == ".env" or f.endswith((".key", ".pem")):
            print(f"警告 疑似密钥文件: {os.path.join(root,f)}"); ok = False
for t in ["ffmpeg", "python3"]:
    print(f"{'OK   ' if shutil.which(t) else '缺失 '} {t}"); ok = ok and bool(shutil.which(t))
print("自检通过" if ok else "自检未通过")
sys.exit(0 if ok else 1)
