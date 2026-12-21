# 技能清单（16 个已全部打包，install.sh 一次性安装）

第三方技能来源：rea-video（JuneYaooo/rea-video）、ai-video-replica 与 volcengine-doubao（hiwise/qm-muse-skill）、muse-video-prompt-skill、story-studio；其余为本仓作者自写。第三方技能归各自作者，保留原许可与署名。

| 技能 | 用途 | 步 |
|---|---|---|
| story-studio | 写稿分镜 | 1 |
| fixed_camera_video_series | 定妆锁定 | 2 |
| muse-video-prompt-skill | 视频提示词 | 3 |
| volcengine-doubao | 豆包配音 | 5 |
| multi-voice-dubbing | 多角色配音/选音 | 5 |
| narrated_video_music_mix | 配乐混音 | 6 |
| sfx-library | 音效库 | 6 |
| elevenlabs-sound-effects | 定制音效（可选，需Key） | 6 |
| video-restore | 画质修复 | 7 |
| scenario-video-color-grade | 调色 | 7 |
| remotion-captions | 字幕合成 | 8 |
| cover-title-analytics | 封面标题 | 8 |
| social-video-reframe | 横竖屏重构图 | 8 |
| rea-video | 参考视频拆解（复刻分支） | - |
| ai-video-replica | 参考视频复刻（复刻分支） | - |

环境：ffmpeg + Python3 必备。视频生成需 30 秒竖屏+参考图模型（Muse 内置或其他 API）。配音需豆包 TTS Key 自行配置。
