# 60秒故事视频流水线技能包

给一个题材，出来一条 60 秒竖屏故事视频。成语、历史典故、人物故事专用，9 步自动化流水线，人只做选题和验收。

![海报](assets/poster.webp)

## 9 步流程
1. 写稿分镜：题材→定版脚本，6 场，每场口播/画面/出场人物写死
2. 定妆锁定：先出人物参考图，性别/年龄/服装锁定，不换脸
3. 视频提示词：两段各一份，尾帧接力
4. 云端生成：2×30 秒拼 60 秒，抽帧验画面
5. 配音：12 个音色按题材选，同类型保持同一声音
6. 配乐音效：8 类情绪配乐库，按标签选曲混音
7. 画质调色：先修复后调色，伪文字重生成
8. 字幕合成：1080×1920，封面标题各 3 备选
9. 交付台账：核实才报成功

逻辑：顺序写死、能锁全锁、画面与口播逐句对应、不重复画面凑时长。

## 安装
```bash
git clone https://github.com/WakeCC/60s-story-video-pipeline.git
cd 60s-story-video-pipeline
bash install.sh
```
install.sh 把全部 16 个技能一次性装到 `~/workspace/custom-skills/` 并跑自检，装完即可跑完整 9 步。技能清单与来源见 [DEPENDENCIES.md](DEPENDENCIES.md)。

## 使用
把下面这段发给你的 AI，再给题材：
> 按 story-video-pipeline 技能的 A 链做一条 60 秒故事视频，题材是《XXX》。9 步顺序不可乱，人物性别身份逐个锁定核对，画面与口播逐句对应，按选音表选音色，成片 faststart 交付并记台账。

## 说明与坑
- 配音 Key 不随包走，自己配置；没有内置 30 秒竖屏视频生成的，自己备模型或 API
- 视频额度可能撞滚动上限，撞了停下等恢复，材料不重做
- 配乐库按标签抓取会有风格跑偏，正式用前逐首听感复核（见 docs/选音表与配乐库说明.md）
- 生成图中文逐字核简体字形
- 样本：examples/ 下张仲景饺子传说（冬至时令）、宋定伯捉鬼（悬疑反转），均为在制样本

## 许可
本仓自有内容（总控技能、文档、脚本、样本及自写技能）MIT。
第三方技能保留原许可与署名：
- story-studio（konlu/story-studio）：CC BY-NC-SA 4.0，署名、非商用、相同方式共享
- muse-video-prompt-skill：MIT
- rea-video（JuneYaooo/rea-video）、ai-video-replica 与 volcengine-doubao（hiwise/qm-muse-skill）：归各自作者，如作者要求移除请提 Issue
