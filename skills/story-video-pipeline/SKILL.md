---
name: story-video-pipeline
description: 视频/短剧一条龙总流水线：串联全部已装视频技能——director-agent 编剧导演、ai-storyboard-director 分镜、character/scene/prop-asset 资产锁定、类型视觉设计、story-studio 故事写稿、ViMax 多镜头生成、云端内置生成、豆包配音、配乐混音、字幕渲染、faststart 交付。用户说「做故事视频」「做短剧」「视频一条龙」「按流水线做视频」，或给成语/历史典故/人物故事/短剧题材要出视频时使用。视频号「有点故事啊」量产默认走 A 链，短剧整集走 B 链。
---

# 故事视频流水线（story-video-pipeline）

把已装的视频技能串成一条固定链，每步调用对应技能，不重写其内部规则。开跑前先读本步技能的 SKILL.md。

## 双模式：先选一，再开跑（2026-12-21 定版）

每条视频开跑前先定模式，写进脚本头部和台账。一条视频可以混合，但每场只能有一种声音主导。

**模式一 · 旁白型（默认，重视旁白）**
- 故事靠旁白讲，人物不出声、不正脸说话，画面逐句对应旁白，不重复画面凑时长。
- 配音先出、实测时长对齐每段 30 秒再生成画面；旁白约 125 字一段（约 250 字一条）作参考，140–150 字一段实测会超 30 秒，不用。
- 字幕跟旁白逐句对齐。验收看三件事：旁白时长、画面对应、音色与题材匹配。

**模式二 · 对话型（人物说话，口型必须对上）**
- 故事靠人物台词推进。台词逐句写进视频提示词，标明说话人、台词原文、说话时镜头给谁；不说话的人写明闭嘴、不动嘴。
- 声画同步生成优先（单段上限 30 秒，声音画面一起出）；走后配音路线时，正脸说话镜头必须做对口型，不对口型不交付。
- 每段对话轮次控制在 4 轮以内，单句台词短句化，多人轮流说话时镜头切到说话人，不多人同框抢话。
- 口型验收逐句抽帧核：说话人对不对、嘴型开合跟台词节奏合不合、不说话的人有没有动嘴、台词和字幕一字不差。任一不对，重生成该段，不整条推倒，不凑合交付。
- 角色音色先建表锁定，同角色全程同一声音；台词字数同样受 30 秒约束，宁可删句不加速。

选模式看题材：成语典故、历史叙事、温情传说走旁白型；冲突、反转、笑点靠人物开口的走对话型。拿不准默认旁白型。

## 固定链（顺序不可乱）

1. **写稿分镜** → `story-studio`（~/workspace/custom-skills/story-studio/SKILL.md）
   - 只开 write 开关出稿和分镜；历史题材用历史叙事风，人物故事用玉玲风。
   - 脚本按定版格式：五锁定块 + 每场固定字段 + 出场/不在场名单 + 每人性别身份，不写散文版。
   - 历史人物性别铁律：每人写明性别身份，交付前逐个核对，不对重做。
2. **人物定妆锁定** → `fixed_camera_video_series`
   - 先出定妆图锁人物长相服装，后续每段引用同一锁定描述；奶蛙题材改走奶蛙模型包 `~/workspace/characters/naiwa/`，不走本步通用锁定。
3. **视频提示词** → `muse-video-prompt-skill`
   - 2段式提示词模板；60 秒竖屏拆 2×30 秒（单段上限 30 秒），第 1 条尾帧接第 2 条首帧（串行尾帧接力），台账段数记 2。
   - 旁白型画面与口播逐句对应，绝不重复画面凑时长；对话型台词逐句写进提示词并标明说话人，不说话的人写明闭嘴。
   - 原片/参考为写实 3D 时风格锁定：全程 photorealistic 3D render + 材质反光/景深等质感词，禁用 game key art / illustration / cartoon，负面词加 no cartoon, no illustration。
4. **生成画面** → 云端内置视频生成（不用 Kaggle，Kaggle 留作 LoRA/MusicGen）
   - 生成后抽帧验证：人物性别、长相一致性、画面与口播对应、风格与参考同构图并排比；对话型逐句核口型（说话人、嘴型节奏、不说话者不动嘴）。不合格重生成该段，不凑合交付。
   - 撞 7 天滚动额度时停下如实报告已完成段数，不承诺恢复时间；已生成的段保留，额度恢复后续跑下一段。
5. **配音** → 豆包 TTS 2.0（custom.doubao 连接器，Key 已配；story-studio 走其 scripts/doubao_tts_connector.py 适配器）
   - 音色按故事选，不固定甜美悦悦：脚本先打题材/情绪/主角性别年龄标签，按 `multi-voice-dubbing` 的选音表选主旁白（温情传说小何/鸡汤女、女性爱情清新女声、历史正剧云舟/儒雅逸辰、热血小天、讽刺爽快思思、轻松日常才用甜美悦悦），理由写进 voice-cast.json，报告写明选了哪个音色为什么。
   - 口播要有起伏停顿，不平读。多角色走 `multi-voice-dubbing` 角色音色表+逐句分配。
   - 旁白型配音先出、实测时长对齐 30 秒再生成画面，约 125 字一段；对话型声画同步优先，后配音必须对口型。
6. **配乐与音效混音** → `narrated_video_music_mix` + `sfx-library`
   - 按故事节拍选曲分段，音乐压在旁白之下可闻不抢词。
   - 脚步/打斗/环境声走 sfx-library：免费素材库（Pixabay/Mixkit/Freesound CC0，逐条记许可）先行，定制转 elevenlabs-sound-effects（需 ELEVENLABS_API_KEY，未配报告）；拟音点对齐动作帧。
7. **画质与调色** → `video-restore`（超分/去闪烁/伪文字修复）+ `scenario-video-color-grade`（统一 LUT）
   - 先修复后调色，同集所有镜头同一 LUT；伪文字首选重生成，错字画面不交付。
8. **字幕与合成** → `remotion-captions` + ffmpeg 合成
   - 字幕与口播对齐；封面标题走 `cover-title-analytics`（3 封面+3 标题备选、A/B 记台账）。
   - 成片一律 `-movflags +faststart`。一稿多投横竖屏转换走 `social-video-reframe`。
9. **交付与台账**
   - 聊天原生附件交付（边下边播优先），直链只作兜底且附 expires_at、纯文本裸链接。
   - 推视频号草稿后必须回返全字段台账、核实草稿箱数量变化才报成功；MUSE-1 汇总 `~/workspace/wechat-channels-ops/logs/draft-ledger.json`，草稿不进 published 两本账。

## B 链：短剧/多镜头整集（2026-12-20 串入 ai-film-skills + ViMax）

1. **编剧导演** → `director-agent`：点子/小说→可读剧本、人物行动、对白、导演方案。
2. **生产控制** → `ai-short-drama-production`：节拍合同、资产索引、调度图、布光图、动作账本、生成前 QC。
3. **资产锁定** → `character-asset` + `scene-asset` + `prop-asset`：人物三视图、场景主图+反打、道具合同，跨镜头同一世界。
4. **类型视觉** → 按题材选一：`wuxia-design` 武侠 / `epic-design` 史诗 / `fantasy-design` 奇幻 / `horror-design` 恐怖 / `noir-design` 黑色犯罪 / `romance-design` 爱情 / `war-design` 战争 / `cyberpunk-design` 赛博朋克 / `female-image-aesthetics` 女性影像。历史古风题材注意：guofeng 实验包未装，用 wuxia/epic + 资产合同兜底并标注。
5. **分镜摄影** → `ai-storyboard-director`：观看顺序、调度、机位光学、运镜节奏，编译六模块母提示词。
6. **生成** → 二选一：`vimax`（多镜头并行、角色参考复用，需三 API Key，花钱先报量确认）或 `produce-ai-video` 统筹云端内置生成。单镜测试先行，过了再批量。
7. **对口型** → `lip-sync-avatar-reel`：只对正脸说话镜头做，豆包配音转 16kHz 单声道 WAV 喂模型；免费走 Kaggle T4 跑 MuseTalk 1.5 / LatentSync 1.5，付费云 API 花钱先报量确认。
8. **声音后期** → A 链第 5–9 步原样复用；多角色配音走 `multi-voice-dubbing`，复刻音色先走 voice-clone-tts 登记进音色表。

## 分支

- 参考视频复刻：先 `rea-video` 拆解或 `ai-video-replica` 复刻，再进 A 链第 3 步。
- UGC/带货：改走 `muse-ugc-video`，不进本链。
- 只要其中一步（如只写稿、只配音）：只跑对应步，不默认全开。
- 剪映草稿：story-studio 的 draft 开关单独开，不替代合成步。
- 市场/选题研究：`d-official-market-analysis` 出报告，写入知识库须用户批准后走 `d-data-analysis-semantic-layer`。

## 已知卡点（2026-12-20）

- 豆包 Speech Key 已配（custom.doubao，seed-tts-2.0）：story-studio 已接适配器 doubao_tts_connector.py 并实测合成成功（2026-12-20），不重复要 Key。volcengine-doubao 技能的环境变量仍未设，用它前先接线。
- museflow-video v4 未实测：不进本链，实测通过后再评估替换生成步。
- 视频额度为 7 天滚动、不可预估：生成失败先查额度，不盲重试。
- ViMax 未配三 API Key（LLM/图像/视频）、依赖未装：B 链第 6 步走 ViMax 前先确认，未配改走 produce-ai-video + 云端生成。
- ai-film-skills 实验包 3 个未装（hard-sci-fi-visual-director、whitebox-previs-executor、guofeng-visual-director）：要用先补装。
