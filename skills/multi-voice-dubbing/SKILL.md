---
name: multi-voice-dubbing
description: 多角色配音分工：短剧/故事视频的角色音色表+逐句分配+逐句合成+对齐混音。用户说多角色配音、给每个角色配音色、短剧对白配音，或 story-video-pipeline B 链进入配音步时使用。配音引擎走豆包 TTS（custom.doubao 已配 Key）。
---

# 多角色配音分工（multi-voice-dubbing）

## 角色音色表（开工先建，存项目 voice-cast.json）

每角色一行：角色名、性别、年龄段、speaker ID、resource_id（普通 2.0 音色 seed-tts-2.0，复刻音色 seed-icl-2.0）、语速、音量、情绪基调。
- 音色只用 `_uranus_bigtts` 后缀配 seed-tts-2.0；`_moon_bigtts`/`_saturn_bigtts` 会报 55000000 不匹配。
- 已验音色：甜美悦悦 zh_female_tianmeiyueyue_uranus_bigtts（视频号旁白默认）；男声 zh_male_yangguangqingnian_uranus_bigtts。
- 新音色先单句试音确认账号有权使用，再进表；同剧角色音色必须可区分（性别/年龄/音色至少差两项）。
- 复刻音色走 voice-clone-tts 先建，再登记进表；不克隆未经授权的真人声音。

## 逐句分配与合成

1. 剧本拆句表：句号、角色、台词、情绪、目标时长（按画面镜头），存项目 lines.json。
2. 逐句调用 custom.doubao helper 合成（一句一文件 `lines/001-角色.mp3`），同句同音色已有成功文件不重复收费合成。
3. ffprobe 读每句真实时长；超镜头时长先改台词或调语速（speech-rate -50..100），不粗暴加速音频。
4. 完整试听核对：错字、多音字、数字读法、英文名、句尾吞字；有问题改文本重合成该句。
5. 按镜头时间轴拼轨：对白轨、旁白轨分开，句间留自然停顿；与 sfx-library 音效、narrated_video_music_mix 配乐在同一混音步处理，对白永远在最上层。
6. 对口型镜头把该句音频转 16kHz 单声道 WAV 交 lip-sync-avatar-reel。

## 旁白音色按故事选（2026-12-20 用户令，取代固定甜美悦悦）

每条故事开工先给脚本打三个标签：题材类型、情绪基调、主角性别年龄，再按下表选主旁白音色，选定理由写进 voice-cast.json；同系列同类型保持同一音色，不每条乱换。甜美悦悦只作轻松日常/萌宠类，不再默认全用。

| 故事类型 | 首选音色 | speaker ID | 备选 |
|---|---|---|---|
| 温情民间传说/食物节气/人物温情 | 小何（自然亲切） | zh_female_xiaohe_uranus_bigtts | 鸡汤女 zh_female_jitangnv_uranus_bigtts（温情励志） |
| 女性主角/爱情/戏曲 | 清新女声 | zh_female_qingxinnvsheng_uranus_bigtts | Vivi zh_female_vv_uranus_bigtts（情感丰富） |
| 悲剧/冤案/沉重 | 鸡汤女 | zh_female_jitangnv_uranus_bigtts | Vivi |
| 权谋/冷峻/悬疑 | 高冷御姐 | zh_female_gaolengyujie_uranus_bigtts | 云舟 |
| 历史正剧/帝王将相 | 云舟（稳重男声） | zh_male_m191_uranus_bigtts | 儒雅逸辰 zh_male_ruyayichen_uranus_bigtts（成熟儒雅） |
| 神话/史诗 | 大壹（视频配音男声） | zh_male_dayi_uranus_bigtts | 云舟 |
| 热血/少年/励志成语 | 小天（年轻男声） | zh_male_taocheng_uranus_bigtts | 少年梓辛 zh_male_shaonianzixin_uranus_bigtts |
| 讽刺/反转/干练叙事 | 爽快思思（爽朗） | zh_female_shuangkuaisisi_uranus_bigtts | 知性灿灿 zh_female_cancan_uranus_bigtts |
| 轻松日常/萌宠 | 甜美悦悦 | zh_female_tianmeiyueyue_uranus_bigtts | 小何 |
| 通用兜底 | 小何 / 云舟 | 见上 | — |

上表 12 个音色 2026-12-20 已逐个单句试音验证账号可用（seed-tts-2.0）。新音色仍须先试音再进表。语速随情绪微调：沉重 -10、热血 0~+10、温情 -5~0，以 ffprobe 真实时长对齐画面为准。音色终验交用户听，报告里写明本条选了哪个音色、为什么。
