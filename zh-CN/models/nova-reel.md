# Amazon Nova Reel

[← 全部模型](../../README.zh-CN.md) · [English](../../models/nova-reel.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=nova-reel&lang=zh)

> 亚马逊云在 2026 年 9 月 30 日让 Nova Reel 下线，现在调用会直接报错。

| | |
|---|---|
| **最新版本** | 1.1 |
| **发布时间** | 2025-04-07 |
| **状态** | 已下线 |
| **厂商** | 亚马逊 |
| **哪里能用** | 已下线 |
| **价格** | 已停售 |
| **单条时长** | — |
| **分辨率** | — |
| **声音** | — |
| **输入方式** | 纯文字、图生视频 |

AWS 的写法建议对很多模型仍适用：像写图片说明那样写，别写成指令，别用“不要”“没有”。

[官方提示指南 ↗](https://docs.aws.amazon.com/nova/latest/userguide/prompting-video-generation.html) · [Amazon Nova Reel ↗](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-reel.html)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 浪中贝壳特写推近

Nova Reel 要的是画面描述而不是指令：先主体和动态，运镜放在结尾。

```text
Closeup of a large seashell in the sand, gentle waves flow around the shell. Camera zoom in.
```

<details><summary>中文译文</summary>

```text
沙滩上一只大贝壳的特写，柔和的海浪在贝壳周围涌动。镜头推近。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/01_text_to_video_generation.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。 · [▶ 官方样片](https://cdn.jsdelivr.net/gh/aws-samples/amazon-ai-samples@3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/videos/example_text_to_video.mp4)</sub>

### 只写运镜的图生视频

画面已由输入图给定时，两个词的运镜就能当整条提示词。

```text
Dolly forward.
```

<details><summary>中文译文</summary>

```text
镜头向前推进。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 第一人称走进飘雪森林

链式长视频的第一段：视角、天气、光线和匀速前推。

```text
First person view walking through light snowfall in a forest, sunlight through trees, dolly forward, cinematic
```

<details><summary>中文译文</summary>

```text
第一人称视角穿行在飘着小雪的森林里，阳光穿过树林，镜头向前推进，电影感
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/03_chaining_video_generations.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。 · [▶ 官方样片](https://cdn.jsdelivr.net/gh/aws-samples/amazon-ai-samples@3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/videos/snow_1.mp4)</sub>

### 续接：进入大雪纷飞的空地

第二段从上一段末帧起步，并重复核心元素（“继续前推”）。

```text
First person view entering a clearing with heavy snowfall, sun creating diamond-like sparkles, continuing dolly forward, cinematic
```

<details><summary>中文译文</summary>

```text
第一人称视角走进大雪纷飞的林间空地，阳光映出钻石般的闪光，镜头继续向前推进，电影感
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/03_chaining_video_generations.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 海滩晾衣绳上的棕榈 T 恤

把产品生活方式广告写成场景：先布料动态，再前景、背景和光线。

```text
fabric shirts ripple in the strong breeze, white collared t-shirts with black palm tree graphics in their centers hang rippling on a clothes line between two real palm trees. Lush greenery in the foreground opens to a beautiful beach and waves in the background. Soft sunlight.
```

<details><summary>中文译文</summary>

```text
布料衬衫在强劲的风中起伏，胸口印着黑色棕榈树图案的白色带领 T 恤挂在两棵真棕榈树之间的晾衣绳上随风飘动。前景茂盛的绿植向后打开，露出美丽的海滩和远处的海浪。柔和的阳光。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/01-text-to-video.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 固定机位拍海滩上的印花 T 恤

开头写“固定机位”，主体只做微小动作，图生视频的产品画面更稳。

```text
static camera: waves roll in, sandy beach, a man wearing a tshirt with a palm tree graphic on it. The man shifts his body subtley
```

<details><summary>中文译文</summary>

```text
固定机位：海浪涌来，沙滩，一个穿着棕榈树图案 T 恤的男人。男人微微挪动身体
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/02-image-to-video.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 热带海岛三段式巡游

Nova Reel 1.1 自动多镜头：一条提示词里写“先拍、转到、最后”。

```text
A cinematic video that showcases the beauty and calm of a tropical island. Start with a closeup of a shell in the sand near the surf. Transition to handheld shot (shakey) of a simple, welcoming hut at the edge of a jungle of palm trees bordering the sand, slowy approaching the hut's dark entrance. End with a drone shot of the beautiful isolated tropical island the hut is on.
```

<details><summary>中文译文</summary>

```text
一段电影感视频，展现热带海岛的美丽与宁静。从海浪边沙子里一枚贝壳的特写开始。过渡到手持镜头（晃动），缓缓走近沙滩边棕榈丛林旁一间朴素而温馨的小屋，逼近小屋幽暗的入口。最后以无人机镜头俯瞰小屋所在的这座美丽孤岛收尾。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 成品印花的慢动作微距

分镜中的一镜：先写景别类型，再用光线变化带出材质。

```text
Slow motion macro shot of a finished white t-shirt with the palm tree graphic being illuminated by changing light, showing the texture and print quality in detail.
```

<details><summary>中文译文</summary>

```text
一件印着棕榈树图案的白色成品 T 恤的慢动作微距镜头，光线变化将它照亮，细致呈现布料纹理和印花质量。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 地铁隧道里发光的红气球

运镜开头，单一发光主体及其光效，最后一个简短画质标签。

```text
Track right shot of single red balloon floating through empty subway tunnel. Balloon glows from within, casting soft red light on concrete walls. Cinematic 4k, moody lighting
```

<details><summary>中文译文</summary>

```text
一只红色气球飘过空荡的地铁隧道，摄影机向右横移跟拍。气球从内部发光，在水泥墙上投下柔和红光。电影级 4k，情绪化布光
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/sample-apps/01-aws-summit-seoul-2025-comicai-studio/tooncraft/02_image_to_video_expansion.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 环绕拍摄高端耳机

环绕运镜加强侧光，突出产品轮廓和做工。

```text
Orbit shot of premium over-ear headphones on a reflective surface. Dramatic side lighting accentuates the curves and edges, casting subtle shadows that highlight the product’s premium build quality.
```

<details><summary>中文译文</summary>

```text
环绕拍摄放在反光台面上的高端头戴式耳机。戏剧性的侧光突出曲线和边缘，投下细腻阴影，彰显产品的高端做工。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/sample-apps/01-aws-summit-seoul-2025-comicai-studio/tooncraft/02_image_to_video_expansion.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 城市尘爆慢动作

三行写出特效素材：发生什么、怎样占满画面、画质标签。

```text
Slow motion massive dust explosion in an urban setting.
                   Dust and debris erupt up to the sky occuping the full image.
                   Cinematic, 4K.
```

<details><summary>中文译文</summary>

```text
慢动作：城市环境中一场巨大的尘土爆炸。
尘土与碎片直冲天空，占满整个画面。
电影感，4K。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 驾驶舱视角跃入超空间

按节拍写第一人称科幻镜头：星光拉伸、仪表框景、蓝光增强。

```text
First-person view inside a spacecraft cockpit entering hyperspace.
                   Stars visible through windshield begin stretching into blue-white streaks, creating a radial tunnel effect.
                   Control panels with blinking lights frame the view.
                   The cockpit illuminates with cool blue glow as the hyperjump intensifies.
                   Capture the sensation of incredible speed from the safety of the pilot's seat.
```

<details><summary>中文译文</summary>

```text
超空间跃迁中飞船驾驶舱内的第一人称视角。
透过风挡可见的星星开始拉成蓝白色光带，形成放射状隧道效果。
闪烁灯光的控制面板框住视野。
随着超空间跳跃加剧，驾驶舱被冷蓝色光芒照亮。
从飞行员座位的安全处感受这不可思议的速度。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 棕榈图案草图与滚动的铅笔

产品分镜的第二镜（每镜一条提示词）：用草图、滚动的铅笔和窗光讲设计阶段。

```text
Close-up of design sketches of palm tree patterns spread on a wooden table, a pencil rolls slowly across the paper. Soft, natural lighting from a nearby window.
```

<details><summary>中文译文</summary>

```text
特写：一张木桌上铺着棕榈树图案的设计草图，一支铅笔在纸上缓缓滚过。附近窗户透进柔和的自然光。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb?plain=1#L216) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 车间里裁剪白色 T 恤布料

同一分镜的第三镜：生产环节保持整洁素雅，与品牌片调性一致。

```text
Wide shot of a clothing workshop with fabric being cut by machine into white t-shirt patterns. Clean, organized space with muted colors and professional equipment in operation.
```

<details><summary>中文译文</summary>

```text
服装车间的全景：机器正把布料裁成白色 T 恤的裁片。空间整洁有序，色调柔和，专业设备正在运转。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb?plain=1#L219) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 店内掠过棕榈 T 恤陈列

图生视频分镜：产品由图片给定，文字只动镜头并说明陈列静止。

```text
Slow tracking shot moving across the retail display, focusing on the palm tree t-shirt. Static clothing display with soft store lighting. Camera gradually moves from left to right, revealing more of the store environment in the background.
```

<details><summary>中文译文</summary>

```text
缓慢的跟拍镜头掠过零售陈列，聚焦棕榈树 T 恤。服装陈列静止不动，柔和的店内照明。镜头从左向右缓缓移动，逐渐露出背景中更多的店内环境。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb?plain=1#L329) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

### 后拉镜头展现泳池全景

后拉运镜加上水波、反光等少量环境动态，让产品照活起来。

```text
Slow dolly back shot revealing the entire poolside scene. Water ripples gently in the pool, reflective light plays across the t-shirt fabric. A tranquil resort atmosphere with subtle ambient movement.
```

<details><summary>中文译文</summary>

```text
缓慢后拉镜头，展现整个泳池边场景。池水轻轻荡漾，反射的光在 T 恤面料上晃动。宁静的度假村氛围，带着细微的环境动态。
```

</details>

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb?plain=1#L343) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · 版权归 Amazon.com, Inc. 或其关联公司（MIT-0）；因 Nova Reel 弃用该目录已删除，提示词从删除前最后一个提交的示例中原样摘录，另附中文翻译。</sub>

## 社区案例（4）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=g87NaWcszq0"><img src="https://i.ytimg.com/vi/g87NaWcszq0/maxresdefault.jpg" alt="虚构意面品牌广告《意面之城》" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-g87nawcszq0&amp;lang=zh">虚构意面品牌广告《意面之城》</a></b><br><sub>Amazon Nova Reel 1.0 · @Amazon News</sub><br>阳光下一座用意面搭起来的山城，街上摆满肉丸，随后切到冒热气的大通心粉卷、一家人吃晚饭和虚构品牌 Cafaro 的包装盒。Amazon Ads 用 Nova Reel 做的广告示范。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=RGFOx8_5J18"><img src="https://i.ytimg.com/vi/RGFOx8_5J18/maxresdefault.jpg" alt="一条提示词跟拍一匹孤狼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-rgfox8_5j18&amp;lang=zh">一条提示词跟拍一匹孤狼</a></b><br><sub>Amazon Nova Reel 1.1 · @Amazon Web Services</sub><br>同一匹毛尖泛银、琥珀色眼睛的狼，在金色光线下的森林和山坡上站立、喝水、趴着休息，全片约两分钟。AWS 用 Nova Reel 1.1 自动模式、一条提示词生成，展示角色跨镜头保持一致。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=D1RoeVp8qJQ"><img src="https://i.ytimg.com/vi/D1RoeVp8qJQ/maxresdefault.jpg" alt="《Above Zero》冰川与企鹅" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-d1roevp8qjq&amp;lang=zh">《Above Zero》冰川与企鹅</a></b><br><sub>Amazon Nova Reel 1.1 · @Amazon Web Services</sub><br>阴天下的冰川高墙、深裂缝、崩落入海的冰面，最后一只企鹅独自站在浮冰上，像一段自然纪录片。AWS 用 Nova Reel 1.1 手动模式，每个镜头先用 Nova Canvas 出一张起始图。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=XUt7TuMv7yQ"><img src="https://i.ytimg.com/vi/XUt7TuMv7yQ/maxresdefault.jpg" alt="浣熊在海底弹吉他" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-xut7tumv7yq&amp;lang=zh">浣熊在海底弹吉他</a></b><br><sub>Amazon Nova Reel 1.1 · @Amazon Web Services</sub><br>浣熊在水下凑近镜头，沙底躺着一把吉他，最后它抱着弹起来，橙红色的鱼从身边游过。AWS 称整条多镜头短片是 Nova Reel 1.1 自动模式只凭一句话排出来的。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
