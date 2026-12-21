# 张仲景饺子传说 · 定版脚本（A链第1步）

题材性质：民间传说，非饺子起源定论；不作疗效承诺。冬至 2026-12-22 前发布。
标题备选：饺子最初是给穷人治冻耳的 / 冬至吃饺子怕冻掉耳朵 / 一碗娇耳汤包出了饺子
封面标题（无标点）：饺子最初治冻耳

## 五锁定块
1. 风格锁定：photorealistic 3D render，写实历史剧质感，寒冬冷蓝灰基调、锅灶暖橙光对比，材质反光、雪粒、蒸汽、景深真实；竖屏 9:16。禁用 game key art / illustration / cartoon / anime。
2. 人物锁定：张仲景，男性，约60岁，东汉医者，清瘦长脸，灰白长须，束发戴深色布巾，青灰色粗布长袍外罩深褐披风，神情慈和坚定。穷人甲男性中年、穷人乙女性中年、孩童男孩约8岁，均穿打补丁的粗布冬衣，耳朵冻红。所有人物性别身份如上，逐段不变。
3. 场景锁定：东汉末年北方小城街边，冬日清晨，积雪土路、木棚大锅灶、陶碗、柴火；无现代物件、无招牌文字。
4. 视频后缀：cinematic photorealistic 3D, vertical 9:16, natural skin texture, volumetric steam, shallow depth of field, 30fps look, no text, no subtitles, no watermark。
5. 负面提示词：no cartoon, no illustration, no anime, no modern clothes, no modern buildings, no text, no Chinese characters, no watermark, no deformed hands, no extra fingers, no face morphing, no gender swap。

## 配音稿（纯口播，2段）
第1段：你吃的饺子，最初可能不是美食。民间传说，东汉末年，医圣张仲景告老回乡，正赶上寒冬。街边穷人衣不蔽体，不少人耳朵冻得发红溃烂。药再好，穷人也抓不起。他支起大锅，把羊肉、辣椒和祛寒的药材剁碎，用面皮包成耳朵的形状，下锅煮熟。
第2段：一碗碗热汤下肚，人们浑身发汗，冻伤的耳朵也慢慢缓了过来。这种吃食当时叫祛寒娇耳汤，后来人们学着包，慢慢就成了今天的饺子。传说未必是饺子的真正起源，但它记住了一件事，冬至吃饺子，吃的也是一份不让耳朵受冻的惦记。你家冬至吃饺子吗？

## 分场（每场固定字段）
### 场1（0-10秒）饺子特写转寒冬街头
- 背景：现代冬至餐桌一盘饺子蒸汽升起，镜头推近后化入东汉雪街（不用现代人物正脸）
- 旁白：你吃的饺子，最初可能不是美食。民间传说，东汉末年，医圣张仲景告老回乡，正赶上寒冬。
- 首帧：陶盘饺子特写，蒸汽
- 尾帧：张仲景（男性）披风沾雪走入雪街，背影转侧脸
- 演变过程：蒸汽充满画面→雪雾衔接→人物入画
- 首帧图片提示词：photorealistic 3D render, close-up of steaming dumplings on rustic ceramic plate, winter window light, no text
- 视频提示词：见 prompts.md 第1段 0-10秒
- 音频：旁白+轻微风雪声
- 负面提示词：同锁定块5
- 出场：张仲景（男性）；不在场：穷人甲乙、孩童

### 场2（10-20秒）冻耳的穷人
- 背景：街边木棚下，穷人蜷缩取暖
- 旁白：街边穷人衣不蔽体，不少人耳朵冻得发红溃烂。药再好，穷人也抓不起。
- 首帧：穷人甲（男性）捂耳，耳朵冻红
- 尾帧：张仲景蹲下查看孩童冻耳，神情凝重
- 演变过程：横移扫过人群→停在张仲景与孩童
- 首帧图片提示词：photorealistic 3D render, poor Han dynasty villagers in patched winter clothes huddling in snow, red frostbitten ears, no text
- 视频提示词：见 prompts.md 第1段 10-20秒
- 音频：旁白+风声压低
- 负面提示词：同锁定块5
- 出场：张仲景（男性）、穷人甲（男性）、穷人乙（女性）、孩童（男孩）；不在场：无

### 场3（20-30秒）支锅包娇耳
- 背景：大锅灶柴火燃起，案板剁馅包面皮
- 旁白：他支起大锅，把羊肉、辣椒和祛寒的药材剁碎，用面皮包成耳朵的形状，下锅煮熟。
- 首帧：羊肉辣椒药材在案板上
- 尾帧：耳形面食下锅，蒸汽升腾（第1段尾帧，接第2段首帧）
- 演变过程：剁馅→包成耳形→下锅
- 首帧图片提示词：photorealistic 3D render, hands chopping lamb and chili on wooden board beside iron cauldron, Han dynasty, steam, no text
- 视频提示词：见 prompts.md 第1段 20-30秒
- 音频：旁白+剁菜声、柴火声
- 负面提示词：同锁定块5
- 出场：张仲景（男性）手部与侧影；不在场：穷人乙、孩童正脸

### 场4（30-40秒）分汤
- 背景：锅边排队领汤，陶碗传递
- 旁白：一碗碗热汤下肚，人们浑身发汗，冻伤的耳朵也慢慢缓了过来。
- 首帧：承接场3尾帧蒸汽锅面
- 尾帧：孩童捧碗喝汤，脸颊泛红微笑
- 演变过程：盛汤→传递→喝汤
- 首帧图片提示词：photorealistic 3D render, steaming cauldron of ear-shaped dumplings in broth, Han dynasty street kitchen, no text
- 视频提示词：见 prompts.md 第2段 0-10秒
- 音频：旁白+盛汤声
- 负面提示词：同锁定块5
- 出场：张仲景（男性）、孩童（男孩）、穷人乙（女性）；不在场：穷人甲正脸

### 场5（40-50秒）娇耳变饺子
- 背景：百姓学着包，面食形状渐近现代饺子
- 旁白：这种吃食当时叫祛寒娇耳汤，后来人们学着包，慢慢就成了今天的饺子。
- 首帧：多双手包耳形面食
- 尾帧：一盘成形饺子，蒸汽
- 演变过程：包制特写→成品盘
- 首帧图片提示词：photorealistic 3D render, villagers hands folding ear-shaped dumplings together, warm firelight, no text
- 视频提示词：见 prompts.md 第2段 10-20秒
- 音频：旁白+柴火声
- 负面提示词：同锁定块5
- 出场：穷人甲（男性）、穷人乙（女性）手部；不在场：张仲景正脸、孩童

### 场6（50-60秒）冬至惦记
- 背景：雪街全景转现代冬至餐桌（只拍手与饺子，不露现代人物正脸）
- 旁白：传说未必是饺子的真正起源，但它记住了一件事，冬至吃饺子，吃的也是一份不让耳朵受冻的惦记。你家冬至吃饺子吗？
- 首帧：张仲景望着喝汤人群，雪渐小
- 尾帧：现代餐桌饺子盘，窗外雪花，定格
- 演变过程：人物远景→蒸汽化入现代餐桌
- 首帧图片提示词：photorealistic 3D render, elderly Han dynasty physician watching villagers drink hot soup in snow, warm and cold light contrast, no text
- 视频提示词：见 prompts.md 第2段 20-30秒
- 音频：旁白+音乐收尾
- 负面提示词：同锁定块5
- 出场：张仲景（男性）远景；不在场：穷人甲乙正脸、孩童正脸
