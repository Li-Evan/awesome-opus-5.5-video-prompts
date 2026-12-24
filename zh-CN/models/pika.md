# Pika

[← 全部模型](../../README.zh-CN.md) · [English](../../models/pika.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=pika&lang=zh)

> Pika 在 MiniMax H3 上再训练出来的模型，用文字、图片或最多 12 个参考素材生成立体声视频；原生 480p 或 768p，可放大到 4K。

| | |
|---|---|
| **最新版本** | H3 Flex |
| **发布时间** | 2026-10-29 |
| **状态** | 可用 |
| **厂商** | Pika |
| **哪里能用** | Pika App 和 API；权重开放，但许可证不含美、欧盟、英、韩 |
| **价格** | 套餐每月 10 美元起；768p 5 秒扣 10 积分 |
| **单条时长** | 3–15 秒（自己跑开源权重为 5–15 秒） |
| **分辨率** | 原生 480p/768p，可放大到 4K |
| **声音** | 同步立体声，API 可分轨导出 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

## Pika 提示词怎么写

**公式**

```text
integrated_multimodal_description: [Shot 1] [画面]，[动作]，[运镜]，[同步声音]。[说话人] (S1) says, <d>[Chinese] [台词]</d>
overall_soundscape: [整段的环境声]
non_diegetic_music: [配乐；没有就写 N/A]
```

**要这样写**

- 画面描述用英文写，台词和招牌文字保留原语言。
- 说话人标 (S1)、(S2)，&lt;d>…&lt;/d> 里只放语言标签和原话。
- 运镜写成完整句子：往哪动、动多少、多快。
- 写明是一镜到底还是切镜，切镜给时间点，如 [Shot 2] At 00:03.000。
- 每个参考素材只安排一个明确用途。
- 想让提示词原样生效，就关掉 API 里的 rewrite。

**别这样写**

- 不要配乐也别空着，写 N/A。
- 别把动作、语气写进 &lt;d> 里。
- 参考素材别超限：图 9 张、视频 3 段、音频 3 段，总共 12 个。
- 按许可证，开源权重及其生成内容不能在美国、欧盟、英国、韩国使用。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**三个字段，一句短台词，不要配乐。**

```text
integrated_multimodal_description: [Shot 1] A medium shot in a cramped bike repair shop at dusk. A young mechanic spins a rear wheel on the stand, leans in to listen, then pinches a loose spoke and grins. The camera pushes in slowly toward her hands. The wheel ticks with each turn, then runs silent. The mechanic (S1) says, <d>[English] Found your rattle.</d>
overall_soundscape: Quiet street traffic, the soft hum of a fan, a wrench set down on metal.
non_diegetic_music: N/A
```

[官方提示指南 ↗](https://github.com/Pika-Labs/Pika-H3-Flex/blob/main/docs/prompt-guidance.md) · [Pika ↗](https://pika.art/blog/pika-h3-flex)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 花海草甸上的超现实时装肖像

Pika 的写法：像杂志文案一样细写服装、道具、调色和构图，最后用排除项保证画面干净。

```text
A surreal high-fashion full-figure portrait of a striking model with short cropped spiky black hair, seated on the mossy overgrown limbs of a twisting sculptural branch in a mountain meadow under a vivid blue sky with puffy white clouds. She wears a chartreuse-green knit mini turtleneck dress with matching long gloves, layered pearl necklaces, tall white knee socks and silver heeled shoes. Around her float oversized felted-wool flowers in coral, salmon and dusty pink on thorned vines. Clear silhouette, editorial and painterly, saturated and dreamlike. Warm analog film grade, lifted milky blacks, pigmented (not neon) midtones, fine 35mm grain and halation, premium retro-futurist creative-studio look. Square 1:1 composition. No text, no logos, no wordmarks, no watermarks.
```

<details><summary>中文译文</summary>

```text
一幅超现实的高级时装全身肖像：一位气质出众的模特，留着利落的黑色刺状短发，坐在高山草甸上一根扭曲如雕塑、爬满青苔的树枝上，头顶是湛蓝天空和蓬松白云。她穿黄绿色针织高领迷你裙，配同色长手套、层叠珍珠项链、白色长筒袜和银色高跟鞋。超大的羊毛毡花朵——珊瑚色、三文鱼色和灰粉色——缀在带刺藤蔓上，漂浮在她周围。轮廓清晰，兼具杂志大片与绘画感，色彩饱满、如梦似幻。温暖的模拟胶片调色，提亮的乳白暗部，浓郁而不荧光的中间调，细腻的 35mm 颗粒与光晕，高级复古未来主义创意工作室风格。1:1 方形构图。无文字、无 logo、无字标、无水印。
```

</details>

<sub>[Pika create plugin](https://github.com/Pika-Labs/pika-create-plugin/blob/2210616c3b947bd167d7ac24038015f597f74d5b/plugins/pika/skills/prompt-video/references/pika-2.5.md?plain=1#L13) · [MIT](https://github.com/Pika-Labs/pika-create-plugin/blob/2210616c3b947bd167d7ac24038015f597f74d5b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 锁定原片的时间码特效模板

特效改片模板（用 Seedance 运行）：先锁定原片一切要素，再用时间码写唯一的变化。

```text
Re-render this exact shot @Video1 in cinematic 4K. LOCK the original: [SUBJECT/IDENTITY — face, hair, build, wardrobe], performing [EXACT GESTURES, beat by beat]. Keep the SAME camera move ([CAMERA: static / pan / push-in / handheld], [timing]), the SAME framing ([SHOT SIZE + subject position]), the SAME lighting ([direction, hardness, color temp, time of day]) and the SAME palette ([dominant colors / mood]). CHANGE: [the VFX], time-coded — at [t0]–[t1]s [what the scene looks like before the change], then at [t2]s [the change triggers / VFX appears] and [how the scene reads after]. Everything not described by the change stays identical to @Video1. Photorealistic, high detail, consistent identity throughout.
```

<details><summary>中文译文</summary>

```text
用电影级 4K 重新渲染这个镜头 @Video1。锁定原片：[主体/身份——面部、发型、体型、服装]，做着[精确动作，逐拍描述]。保持相同的运镜（[镜头：固定 / 摇 / 推 / 手持]，[时间]）、相同的构图（[景别 + 主体位置]）、相同的光线（[方向、软硬、色温、时段]）和相同的配色（[主色/情绪]）。改动：[特效]，按时间码写——[t0]–[t1] 秒[改变之前的画面]，然后在 [t2] 秒[变化触发/特效出现]以及[之后画面呈现什么]。改动未提及的一切都与 @Video1 完全一致。照片级写实、细节丰富、全程身份一致。
```

</details>

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/4k-vfx/SKILL.md?plain=1#L99) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 四节拍电影感应用预告模板

15 秒应用广告分四个计时节拍，每拍绑定一张截图参考（面向 Seedance）。

```text
[Aesthetic] cinematic ad. [2-word genre]: [specific visual quality]. Pure black background.

BEAT 1 (Hook, 0–3s): [Camera action] — @Image1 is [exact UI description from Stage 1 feature map, as specific as possible, quoting actual UI text if visible]. [What happens — camera move + how the UI is framed or revealed].
BEAT 2 (Build A, 3–8s): [Camera cuts to] — @Image2 is [exact UI description]. [What the beat reveals about the feature — show the output or the moment of delight].
BEAT 3 (Build B / Reveal, 8–12s): [Camera sweeps to or pulls back] — @Image3 is [exact UI description]. [What the product overview or transformation moment shows].
BEAT 4 (Logo, 12–15s): Hard cut to black — @Image[last] is the [brand] wordmark. It materializes whole in a burst of [accent color] light and holds for the final overlay.

Style: [aesthetic-specific — e.g. "dark cinematic thriller, self-luminous UI on absolute black, electric blue accent"]. No text, no words rendered in motion.
```

<details><summary>中文译文</summary>

```text
[美学风格]电影感广告。[两个词的类型]：[具体视觉质感]。纯黑背景。

节拍 1（钩子，0–3 秒）：[镜头动作]——@Image1 是[第一阶段功能图谱中的精确界面描述，越具体越好，如有可见界面文字就引用原文]。[发生什么——运镜 + 界面如何入画或亮相]。
节拍 2（铺垫 A，3–8 秒）：[镜头切到]——@Image2 是[精确界面描述]。[这一拍展现该功能的什么——展示产出或惊喜瞬间]。
节拍 3（铺垫 B / 揭示，8–12 秒）：[镜头扫向或拉远]——@Image3 是[精确界面描述]。[产品全貌或转变瞬间展示什么]。
节拍 4（Logo，12–15 秒）：硬切到黑——@Image[last] 是[品牌]字标。它在一阵[强调色]光芒中完整浮现，停住留给最后的叠加层。

风格：[按美学定制——例如“暗色电影感惊悚，纯黑上自发光的界面，电光蓝点缀”]。画面中不生成任何文字或动态字词。
```

</details>

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/app-sizzle/references/template-a-cinematic.md?plain=1#L6-L13) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 带声音设定和表演节拍的创始人广告

把声音、服装锁定、镜头、表演节拍和台词分开写，让创始人广告角色一致、口型对得上（用于 Seedance）。

```text
The character (matching @Image1) in a setting whose visual style, palette, lighting and materials match @Image2.

CHARACTER VOICE: Sharp dry wit. Talks fast in clipped sentences with sudden pauses. Default slight smirk with one raised eyebrow. Eye-rolls on the pain points. Mischievous grin breaks through on punchlines but disappears immediately. Hands stay mostly still — the FACE does the work.
WARDROBE LOCK: wearing the same charcoal-washed brand graphic tee under an unbuttoned indigo-denim chore jacket throughout all 4 acts.

Shot C: The character lifts a charcoal-washed graphic tee toward camera, holding it flat at chest height. The shirt design exactly matches @Image3 — 'I SAW YOUR SEARCH HISTORY' with shocked cat illustration in bold white type. Match the print exactly, do not invent. Camera: slow lateral arc pan around toward eyeline. Background context: standing near the apparel rack against the brick wall on the right side of the loft, soft midday window light from camera-left.
Acting beats:
  • "You know that thing you almost typed?" — knowing low-key accusation; raised eyebrow on 'almost typed', slight head tilt.
  • "That weird search?" — held look, eyebrow stays up, hint of smirk arrives.
  • (silence) — beat lands, smirk grows, eyes flick to lens.
  • "Your cat saw it." — mischievous deadpan; lifts shirt slightly higher, single confident nod.
<<<voice_1>>>You know that thing you almost typed? That weird search? Your cat saw it.<<<voice_1>>>

Transition: Camera pulls back from the held shirt and arcs slightly left, the shirt lowers out of frame as we end on a medium shot with the apparel rack and brick wall now visible behind her.
Shot A: Medium shot, waist up, the character centered, looking at camera. Camera: slow subtle push-in dolly.
Acting beats:
  • "We turned it into a t-shirt." — matter-of-fact reveal; eyebrows up, slight smile arrives.
  • " — graphic tees with attitude." — the brand-line punctuation; smirk lands on 'attitude', eyes hold.
<<<voice_1>>>We turned it into a t-shirt — graphic tees with attitude.<<<voice_1>>>

Native lip-synced dialogue audio, no music overlay.
```

<details><summary>中文译文</summary>

```text
角色（与 @Image1 一致）身处一个视觉风格、配色、光线和材质都与 @Image2 一致的场景。

角色声音：犀利冷幽默。语速快，短句，突然停顿。默认带着挑起一边眉毛的淡淡坏笑。说到痛点时翻白眼。抖包袱时露出一丝调皮的咧嘴笑，但立刻收住。手基本不动——全靠脸来演。
服装锁定：四幕全程穿同一件炭灰水洗品牌图案 T 恤，外套一件敞开的靛蓝牛仔工装夹克。

镜头 C：角色把一件炭灰水洗图案 T 恤举向镜头，在胸前平展开。T 恤图案与 @Image3 完全一致——白色粗体字 'I SAW YOUR SEARCH HISTORY' 配一只震惊的猫插画。图案必须原样匹配，不得自行创作。运镜：缓慢横向弧线摇移，转到接近视线高度。背景：站在 loft 右侧靠砖墙的衣架旁，镜头左侧洒来柔和的正午窗光。
表演节拍：
  • “就是你差点敲进去的那个，知道吧？”——心照不宣的低调指控；说到“差点敲进去”时挑眉，头微微一歪。
  • “那个奇怪的搜索？”——目光停住，眉毛仍挑着，坏笑初现。
  • （沉默）——节拍落地，笑意加深，眼神扫向镜头。
  • “你家猫看到了。”——调皮的面无表情；把衣服再举高一点，笃定地点一下头。
<<<voice_1>>>就是你差点敲进去的那个，知道吧？那个奇怪的搜索？你家猫看到了。<<<voice_1>>>

转场：镜头从举着的 T 恤拉远并略向左弧移，T 恤垂出画面，落在一个中景上，这时能看到她身后的衣架和砖墙。
镜头 A：中景，腰部以上，角色居中看向镜头。运镜：缓慢轻微推近。
表演节拍：
  • “我们把它做成了 T 恤。”——平铺直叙地揭晓；眉毛上扬，露出淡淡笑意。
  • “——有态度的图案 T 恤。”——品牌口号收尾；说到“态度”时坏笑到位，目光定住。
<<<voice_1>>>我们把它做成了 T 恤——有态度的图案 T 恤。<<<voice_1>>>

原生口型同步对白音频，不叠加音乐。
```

</details>

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/founder-product-video/SKILL.md?plain=1#L760-L780) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 跳切 UGC 带货广告骨架

15 秒竖屏跳切广告骨架：钩子、三次跳切加结尾，每段都写构图和台词。

```text
HOOK (0–3 sec) <visual setting + creator framing + face/body cue>. Says to camera, fast and energetic: "<hook line>". <style anchor — POV handheld, authentic, raw>.

JUMP CUT 1 (3–6 sec) <wide POV — creator's body language, product partially in frame edge>. <face cue>, says fast: "<setup line>".

JUMP CUT 2 (6–9 sec) <next visual beat — could be the screen close-up showing @Image2 OR another reaction beat, depending on which beat the dialogue arc puts the reveal>. Says (or voice continues over the shot if it's a screen close-up), fast and confident: "<reveal line>".

JUMP CUT 3 (9–12 sec) <next visual beat — same logic; one of the JUMP CUTs is the screen close-up, the others are wide-POV reaction shots>. Says, fast: "<insight twist line>".

OUTRO (12–15 sec) <selfie POV, mid-chest framing, same setting>. Says to camera, fast: "<punchline line>".

avatar is image 1, asset is image 2
```

<details><summary>中文译文</summary>

```text
钩子（0–3 秒）<视觉场景 + 出镜者构图 + 表情/肢体提示>。对着镜头快速而有活力地说：“<钩子台词>”。<风格锚点——第一人称手持、真实、不修饰>。

跳切 1（3–6 秒）<广角主观视角——出镜者的肢体语言，产品在画面边缘露出一部分>。<表情提示>，快速说：“<铺垫台词>”。

跳切 2（6–9 秒）<下一个画面节拍——可以是展示 @Image2 的屏幕特写，也可以是另一个反应镜头，取决于对白走向把揭晓放在哪一拍>。快速自信地说（若是屏幕特写，则声音继续盖在画面上）：“<揭晓台词>”。

跳切 3（9–12 秒）<下一个画面节拍——同样逻辑；几个跳切里有一个是屏幕特写，其余是广角反应镜头>。快速说：“<点出反差的台词>”。

结尾（12–15 秒）<自拍视角，胸部以上构图，同一场景>。对镜头快速说：“<收尾金句>”。

出镜者是图 1，素材是图 2
```

</details>

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/ugc-ads/SKILL.md?plain=1#L160-L170) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 把改好的一帧套用到整段视频

先改一帧，再套用到整段视频，同时锁定人脸、动作和手持物品（用 Kling 运行）。

```text
Apply the change shown in <<<image_1>>> to <<<video_1>>>. Keep the person in
<<<video_1>>> with the EXACT same face, identity, expressions, motion and
timing; preserve the original video's kept sound track. The new
scene/background/clothing/lighting should match <<<image_1>>>. CRITICAL:
preserve every object the subject is holding or touching in <<<video_1>>> —
phones, products, drinks, bags, props — in the same hand and orientation every
frame. Keep mouth motion active through the final frame when the person is
speaking. Do not alter the person's identity.
```

<details><summary>中文译文</summary>

```text
把 <<<image_1>>> 中展示的改动应用到 <<<video_1>>> 上。保持 <<<video_1>>> 中人物的面部、身份、表情、动作和节奏完全一致；保留原视频的原声音轨。新的场景/背景/服装/光线应与 <<<image_1>>> 一致。关键：保留 <<<video_1>>> 中人物拿着或接触的每一件物品——手机、产品、饮料、包、道具——每一帧都在同一只手里、朝向不变。人物说话时，嘴部动作要一直持续到最后一帧。不得改变人物身份。
```

</details>

<sub>[Pika Plugins](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/skills/fix-my-look/SKILL.md?plain=1#L142-L149) · [Apache-2.0](https://github.com/Pika-Labs/Pika-Plugins/blob/f27b3ba28a7be7c5f3a74d8fdd54b770f5d8157b/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（14）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Rhaps0dy_Sky/status/2116252032411504951"><img src="https://pbs.twimg.com/amplify_video_thumb/2116251914157330432/img/LGqcMtNTXdmWt5x9?format=webp&amp;name=small" alt="青焰高塔、蓝色法术与赤色黄昏" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=rhaps0dy_sky-504951&amp;lang=zh">青焰高塔、蓝色法术与赤色黄昏</a></b><br><sub>Pika H3 Flex · @Rhaps0dy_Sky · 🔖 4</sub><br>手绘感动漫混剪：小船驶近缠绕青色火焰的高塔，兜帽女子身前凝起蓝光，红日下孤峰耸立，白发身影在林间俯身。作者在本地和 API 上都跑过 Pika H3 Flex。</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=T37_nxS_qQw"><img src="https://i.ytimg.com/vi/T37_nxS_qQw/maxresdefault.jpg" alt="孤独机器人记录星球末日" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-t37_nxs_qqw&amp;lang=zh">孤独机器人记录星球末日</a></b><br><sub>Pika 2.1 · @Director Dave Clark</sub><br>约两分钟的科幻短片：一台机器人赶在宇宙灾难降临前穿梭各个星球，记录文明最后的数据。作者用Midjourney和Pika 2.1制作。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/multiversoai/status/2116020803305382021"><img src="https://pbs.twimg.com/amplify_video_thumb/2116020609314324480/img/d-E7gpyD06grf2oV?format=webp&amp;name=small" alt="铁皮机器人和小鼠厨师的微缩工坊" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=multiversoai-382021&amp;lang=zh">铁皮机器人和小鼠厨师的微缩工坊</a></b><br><sub>Pika H3 Flex · @multiversoai · 🔖 2</sub><br>铁皮机器人和系围裙的小老鼠在台灯下的工作台上备餐，周围摆着线轴和瓶子，定格动画质感，用 Pika H3 Flex 生成。</td><td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=JSxINEqDOnA"><img src="https://i.ytimg.com/vi/JSxINEqDOnA/maxresdefault.jpg" alt="热恋渐渐褪色的胶片爱情短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-jsxineqdona&amp;lang=zh">热恋渐渐褪色的胶片爱情短片</a></b><br><sub>Pika · @Julie Wieland</sub><br>短片讲一段恋情从甜得发亮到慢慢褪色，用胶片质感的人像画面串起来。作者用Midjourney、Pika Labs和Premiere制作。</td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/Artedeingenio/status/2115865326529220929"><img src="https://pbs.twimg.com/amplify_video_thumb/2115864536339062784/img/BNXvh98mgSK3BTSF?format=webp&amp;name=small" alt="重力失控的都市里红衣女子求生" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=artedeingenio-220929&amp;lang=zh">重力失控的都市里红衣女子求生</a></b><br><sub>Pika H3 Flex · @Artedeingenio · 🔖 2 · <a href="https://x.com/Artedeingenio/status/2115865326529220929">提示词 ↗</a></sub><br>红衣女子穿行在出租车飘起、街道翻到头顶的大都市里。这是用 Pika H3 Flex 文生视频做的 15 秒短片，完整提示词已公开。</td><td width="50%" valign="top"><a href="https://x.com/theanu_Sayss/status/2115864065398780059"><img src="https://pbs.twimg.com/amplify_video_thumb/2115864009371189248/img/1l6dpMMppgCfXchb?format=webp&amp;name=small" alt="黑衣女侠独战一群红衣武者" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=theanu_sayss-780059&amp;lang=zh">黑衣女侠独战一群红衣武者</a></b><br><sub>Pika H3 Flex · @theanu_Sayss · 🔖 307</sub><br>黑衣女子在泛白的雪地石场上，对着围攻的红衣武者踢腿格挡。作者称整场打斗是 Pika H3 Flex 用一个 15 秒镜头生成的。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/0xbisc/status/2116025916816228459"><img src="https://pbs.twimg.com/amplify_video_thumb/2116022725991088128/img/VN-vL7a7Z0e4wJod?format=webp&amp;name=small" alt="踩着光板穿越星海的骑手" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=0xbisc-228459&amp;lang=zh">踩着光板穿越星海的骑手</a></b><br><sub>Pika H3 Flex · @0xbisc · 🔖 57 · <a href="https://x.com/0xbisc/status/2116025923191652700">提示词 ↗</a></sub><br>孤身骑手踩着发光的板子划过星海，拖出彗星般的光带，竖屏呈现。作者用抢先体验的 Pika H3 Flex 制作，提示词在回复里。</td><td width="50%"></td>
</tr>
</table>

### ✨ 动效设计与作品集

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/pika_labs/status/2118401331048378605"><img src="https://pbs.twimg.com/amplify_video_thumb/2118400778272755712/img/XC1QjR7vyWKehrst?format=webp&amp;name=small" alt="彩色几何与大字跟着节拍跳动" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pika_labs-378605&amp;lang=zh">彩色几何与大字跟着节拍跳动</a></b><br><sub>Pika H3 Flex · @pika_labs · ♥ 3</sub><br>彩色色块和图形按节奏拼出 MOVE 字样，由一张静态设计图驱动。Pika 以此展示 H3 Flex 做动态图形的能力。</td><td width="50%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://www.youtube.com/watch?v=6C-K6M2TH90"><img src="https://i.ytimg.com/vi/6C-K6M2TH90/maxresdefault.jpg" alt="蒙面DJ拖出霓虹光轨的MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yt-6c-k6m2th90&amp;lang=zh">蒙面DJ拖出霓虹光轨的MV</a></b><br><sub>Pika · @Kelly Boesch AI Art</sub><br>几位戴面罩的DJ在唱盘后化成一道道彩色光轨。静帧用Midjourney生成，再用Pika的关键帧功能Pikaframes做动画，配Suno生成的歌曲。</td><td width="50%" valign="top"><a href="https://x.com/kellyeld/status/2017975296998457690"><img src="https://pbs.twimg.com/amplify_video_thumb/2017975067175706624/img/VeUTUp-Wld5NBPIZ?format=webp&amp;name=small" alt="超现实彩妆肖像与鱼鸟接力变身" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kellyeld-457690&amp;lang=zh">超现实彩妆肖像与鱼鸟接力变身</a></b><br><sub>Pika · @kellyeld · 🔖 120</sub><br>作者自己填词、Suno 作曲，再用 Pika 关键帧做成 MV：居中的人像不断换脸妆、换头饰，身边的鱼和鸟也跟着登场。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kellyeld/status/2032453281180725525"><img src="https://pbs.twimg.com/amplify_video_thumb/2032453042344460288/img/g-7pUXzoespuaOEy?format=webp&amp;name=small" alt="行人穿过层叠盒子堆成的怪城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kellyeld-725525&amp;lang=zh">行人穿过层叠盒子堆成的怪城</a></b><br><sub>Pika · @kellyeld · 🔖 52</sub><br>三分钟 MV：小人走在房间层层堆叠的街道上，城市慢慢碎成灰色虚空里的一条岩石路。图片用 Midjourney，动画靠 Pika 关键帧，歌曲在 Suno 里重新做过。</td><td width="50%" valign="top"><a href="https://x.com/kellyeld/status/2013277289862041630"><img src="https://pbs.twimg.com/amplify_video_thumb/2013277125663424513/img/ZNqGM4g7Hf2v7Cpa?format=webp&amp;name=small" alt="红色拼贴装置里昆虫变人脸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kellyeld-041630&amp;lang=zh">红色拼贴装置里昆虫变人脸</a></b><br><sub>Pika · @kellyeld · 🔖 304</sub><br>为荣格主题视频做的另一版概念：红色综合材料画板上的昆虫与人脸靠 Pika 关键帧依次变化，配乐是 Suno 生成的《Transformation》。</td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/pika_labs/status/2118401329416872326"><img src="https://pbs.twimg.com/amplify_video_thumb/2118400726292692992/img/BUl_pBUY6UBgJoUx?format=webp&amp;name=small" alt="一镜到底绕楼环拍再推近阳台" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pika_labs-872326&amp;lang=zh">一镜到底绕楼环拍再推近阳台</a></b><br><sub>Pika H3 Flex · @pika_labs · 🔖 2</sub><br>镜头绕着白色公寓楼转动，一路推到阳台上的人面前再拉远，全程不切。Pika 官方用它展示 H3 Flex 的运镜控制。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/GlitterPixely/status/2115881903077392420"><img src="https://pbs.twimg.com/amplify_video_thumb/2115881126392672256/img/7X_JGpCJRTmC2RM1?format=webp&amp;name=small" alt="和毛绒怪兽拍一组搞怪大头贴" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=glitterpixely-392420&amp;lang=zh">和毛绒怪兽拍一组搞怪大头贴</a></b><br><sub>Pika H3 Flex · @GlitterPixely · 🔖 19 · <a href="https://x.com/GlitterPixely/status/2115881909490270514">提示词 ↗</a></sub><br>长发少女和她那只一脸不爽的白色毛怪在红色幕布前快切摆拍，用 Pika H3 Flex 生成。第一段视频的提示词放在回复里。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
