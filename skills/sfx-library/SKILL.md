---
name: sfx-library
description: 音效库/拟音：为视频、短剧找脚步、打斗、环境声等音效。优先免费可商用素材库（Pixabay、Mixkit、Freesound CC0），找不到或要定制时转 elevenlabs-sound-effects 生成。用户说加音效、拟音、环境声、脚步声、打斗声，或 story-video-pipeline 声音步需要音效时使用。
---

# 音效库 / 拟音（sfx-library）

## 路线顺序

1. **免费素材库先行**（无 Key、立即可用）：
   - Pixabay Sound Effects：pixabay.com/sound-effects/，免费商用免署名。
   - Mixkit：mixkit.co/free-sound-effects/，免费商用。
   - Freesound：freesound.org，只取 CC0 许可的，逐条核许可页并记录来源链接；CC-BY 须署名，非商用许可一律不用。
   - 搜索词用英文具体化：材质+动作+空间，如 `footsteps gravel slow`、`sword clash metal`、`rain on roof night`。
2. **定制生成**：素材库没有、要贴合画面节奏或特殊音色时，转 `elevenlabs-sound-effects`（需 ELEVENLABS_API_KEY，未配先报告不假装生成）。豆包 seed-audio-1.0（volcengine-doubao）可出旁白+音效+音乐混合轨，适合整段氛围，不适合逐个拟音点。
3. **程序合成兜底**：简单 UI 声、风雨噪声底可用 ffmpeg anoisesrc/滤波合成，标注为合成音。

## 落地规范

- 文件放项目 `assets/audio/sfx/`，命名 `场景-动作-v01.wav`，统一 48kHz。
- 每条记录：来源站点、原始链接、许可类型、下载日期，写进项目台账；许可不清不用。
- 混音：拟音点对齐画面动作帧，环境声做底噪压在旁白之下（与 narrated_video_music_mix 同一混音步处理），打斗/冲击声留瞬态不压限过头。
- 交付前完整听一遍：无水印音、无人声串入、循环环境声接缝无跳变。
