---
name: video-restore
description: 画质修复：超分、去闪烁、去噪、伪文字修复、帧率补帧。用户说画质修复、超分、画面糊、闪烁、伪文字、AI 字乱码，或 story-video-pipeline 合成前质检发现画质问题时使用。调色走 scenario-video-color-grade，本技能管修复。
---

# 画质修复（video-restore）

## 顺序（不可乱）

1. **探源**：ffprobe 看分辨率/帧率/码率/色彩空间；抽帧确认问题类型（糊、噪、闪、伪文字、压缩块）。
2. **先去噪后超分**：ffmpeg hqdn3d/nlmeans 去噪在前，超分放大噪声等于放大问题。
3. **超分**：Real-ESRGAN（真人 x4plus、动画 anime6b），本机无 GPU 走 Kaggle T4 批量；只放大到目标规格（竖屏 1080×1920），不无脑 4K。
4. **去闪烁**：ffmpeg deflicker 或时序平滑；生成视频的亮度跳变先查是不是段间拼接问题，拼接处闪烁改重生成该段，不靠滤镜糊。
5. **伪文字修复**：首选重生成（提示词禁文字、画面避开招牌书页）；次选裁切避开；再选局部模糊/遮盖并标注。AI 生成的汉字逐字核对，错字画面不交付（五人墓碑记教训）。
6. **补帧**：RIFE 补到 30fps，仅当源帧率不足且动作卡顿时；不补到 60 造假流畅。
7. **调色收尾**：转 scenario-video-color-grade 统一 LUT，同一集所有镜头同一 LUT。
8. **质检**：修复前后同帧并排比，完整播放一遍；输出 H.264 yuv420p + faststart。

## 许可红线

只用商用安全模型（Real-ESRGAN、RIFE 为 MIT/BSD 系）；CodeFormer、Wav2Lip、SadTalker 等研究/非商用许可模型不进商用成片。
