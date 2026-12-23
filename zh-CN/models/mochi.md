# Mochi

[← 全部模型](../../README.zh-CN.md) · [English](../../models/mochi.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=mochi&lang=zh)

> Genmo 2024 年开源的 10B 文生视频模型。官方仓库已下架，公司转做机器人；Hugging Face 上还有重新打包的权重。

| | |
|---|---|
| **最新版本** | 1 preview |
| **发布时间** | 2024-10-22 |
| **状态** | 已下线 |
| **厂商** | Genmo |
| **哪里能用** | 官方仓库已下架；Hugging Face 上有 ComfyUI 打包的权重 |
| **价格** | 免费（Apache 2.0） |
| **单条时长** | 最长 5.4 秒 |
| **分辨率** | 480p，30 帧 |
| **声音** | 无声 |
| **输入方式** | 纯文字 |

Genmo Playground 已关闭，作品可下载到太平洋时间 2026 年 12 月 28 日。新的 Mochi 2 是机器人世界模型，不是视频生成器。

## Mochi 提示词怎么写

**别这样写**

- 别要动画、卡通风格。
- 别要剧烈动作，画面容易变形。

[Mochi ↗](https://www.genmo.ai/blog/mochi-1-a-new-sota-in-open-text-to-video)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 变色龙眼部变色特写

极近特写：点明要展示的变化（皮肤变色），再加分辨率标签。

```text
Close-up of a chameleon's eye, with its scaly skin changing color. Ultra high resolution 4k.
```

<details><summary>中文译文</summary>

```text
变色龙眼睛的特写，布满鳞片的皮肤正在变色。超高分辨率 4k。
```

</details>

<sub>[Hugging Face Diffusers Mochi docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/mochi.md?plain=1#L91) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 航拍稀树草原上的象群

纪录片航拍写法：说明是航拍、什么在动，以及要带出周围风景。

```text
An aerial shot of a parade of elephants walking across the African savannah. The camera showcases the herd and the surrounding landscape.
```

<details><summary>中文译文</summary>

```text
航拍镜头：一支大象队伍行走在非洲稀树草原上。镜头展现象群和周围的风景。
```

</details>

<sub>[Hugging Face Diffusers Mochi docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/mochi.md?plain=1#L144) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 木碗上方抛接柠檬

先写一个小手势，再把道具、背景色和光线逐一交代，像拍静物广告。

```text
A hand with delicate fingers picks up a bright yellow lemon from a wooden bowl filled with lemons and sprigs of mint against a peach-colored background. The hand gently tosses the lemon up and catches it, showcasing its smooth texture. A beige string bag sits beside the bowl, adding a rustic touch to the scene. Additional lemons, one halved, are scattered around the base of the bowl. The even lighting enhances the vibrant colors and creates a fresh, inviting atmosphere.
```

<details><summary>中文译文</summary>

```text
一只手指纤细的手从装满柠檬和薄荷枝的木碗里拿起一颗亮黄色柠檬，背景是桃色。手轻轻把柠檬抛起又接住，展现它光滑的表皮。碗旁放着一个米色网兜，添了几分乡村味。碗底周围散落着几颗柠檬，其中一颗切成两半。均匀的光线让颜色更鲜亮，营造清新诱人的氛围。
```

</details>

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/gradio_ui.py#L17) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · 提示词原样取自演示脚本和 LoRA 示例配置。Genmo 官方仓库（genmoai/mochi）已下架，链接指向 fork 网络里保存的同一个提交。© 2024 Genmo，Apache-2.0。 · [▶ 官方样片](https://cdn-uploads.huggingface.co/production/uploads/647d3f9683cdb93baf76f963/83xA9RMgF4Rx3M1P-deav.mp4)</sub>

### 大理石台面上的瓷杯炸裂

先静后动，一个突然的动词引爆；出自仓库里训练特效 LoRA 的示例配置。

```text
A delicate porcelain teacup sits on a marble countertop. The teacup suddenly shatters into hundreds of white ceramic shards that scatter through the air. The scene is bright and crisp with dramatic lighting.
```

<details><summary>中文译文</summary>

```text
一只精致的瓷茶杯放在大理石台面上。茶杯突然炸裂成几百片白瓷碎片，在空中四散。画面明亮清晰，光线富有戏剧感。
```

</details>

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L50) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · 提示词原样取自演示脚本和 LoRA 示例配置。Genmo 官方仓库（genmoai/mochi）已下架，链接指向 fork 网络里保存的同一个提交。© 2024 Genmo，Apache-2.0。</sub>

### 瓷杯一点点碎成粉末

和炸裂版是同一只杯子，换成“开始碎裂”，爆开就变成了缓慢消散。

```text
A delicate porcelain teacup sits on a marble countertop. The ceramic structure begins to crumble into a fine, chalk-like powder, breaking down into countless microscopic white particles that drift upward in graceful patterns. The scene is bright and crisp with dramatic lighting illuminating the cloud of porcelain dust.
```

<details><summary>中文译文</summary>

```text
一只精致的瓷茶杯放在大理石台面上。陶瓷结构开始碎成细腻的、粉笔灰一样的粉末，化作无数微小的白色颗粒，以优雅的轨迹向上飘散。画面明亮清晰，戏剧性的光线照亮这团瓷粉。
```

</details>

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/contrib/modal/lora.yaml#L50) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · 提示词原样取自演示脚本和 LoRA 示例配置。Genmo 官方仓库（genmoai/mochi）已下架，链接指向 fork 网络里保存的同一个提交。© 2024 Genmo，Apache-2.0。</sub>

### 雪景水晶球爆开

点名飞出来的东西（玻璃、水、假雪），再要求高速摄影质感。

```text
A pristine snowglobe featuring a winter scene sits peacefully. The globe violently explodes, sending glass, water, and glittering fake snow in all directions. The scene is captured with high-speed photography.
```

<details><summary>中文译文</summary>

```text
一个装着冬日雪景的精致水晶雪球静静摆着。球体猛烈爆炸，玻璃、水和闪亮的假雪向四面八方飞溅。画面用高速摄影拍下。
```

</details>

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L46) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · 提示词原样取自演示脚本和 LoRA 示例配置。Genmo 官方仓库（genmoai/mochi）已下架，链接指向 fork 网络里保存的同一个提交。© 2024 Genmo，Apache-2.0。 · [▶ 官方样片](https://replicate.delivery/xezq/CfKnavergFottkJmh9Qzizc82XSjm3e081aoeETAyMEsSGcPB/output.mp4)</sub>

### 怀表炸成齿轮和弹簧

写清炸开的零件，再定下暖黄铜色调。

```text
A vintage pocket watch ticks quietly on an antique desk. Suddenly, it explodes into gears, springs and metal fragments that scatter through the air. The scene is richly detailed with warm, brass tones.
```

<details><summary>中文译文</summary>

```text
一块老式怀表在古董书桌上轻轻滴答。突然它炸开，齿轮、弹簧和金属碎片在空中四散。场景细节丰富，带暖黄铜色调。
```

</details>

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/demos/fine_tuner/configs/lora.yaml#L47) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · 提示词原样取自演示脚本和 LoRA 示例配置。Genmo 官方仓库（genmoai/mochi）已下架，链接指向 fork 网络里保存的同一个提交。© 2024 Genmo，Apache-2.0。</sub>

### 大提琴化成木屑

分阶段写瓦解过程：木面、琴身、琴弦，全程一束聚光灯。

```text
A cello is propped up against a wall, a single spotlight illuminating it. The wooden surface begins to decay into fine sawdust, the instrument gradually breaking apart as its form disintegrates into a cloud of earthen particles. The strings unravel into delicate fibers that float amidst the swirling wooden dust. The scene is vibrant and colorful.
```

<details><summary>中文译文</summary>

```text
一把大提琴靠墙立着，被一束聚光灯照亮。木头表面开始化成细木屑，琴身一点点裂开，散成一团泥土色的颗粒云。琴弦松开成细丝，在旋转的木屑中飘浮。画面色彩鲜明。
```

</details>

<sub>[Mochi 1 repository](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/contrib/modal/lora.yaml#L48) · [Apache-2.0](https://github.com/tovacinni/models/blob/15c9bad662df1fa3e7b53136423695b286484c08/LICENSE) · 提示词原样取自演示脚本和 LoRA 示例配置。Genmo 官方仓库（genmoai/mochi）已下架，链接指向 fork 网络里保存的同一个提交。© 2024 Genmo，Apache-2.0。</sub>

## 社区案例（5）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genmoai/status/1848762405779574990"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1848745801926795264/pu/img/ONMVPClUBWNoHmDu?format=webp&amp;name=small" alt="Mochi 1 预览版发布合集" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-574990&amp;lang=zh">Mochi 1 预览版发布合集</a></b><br><sub>Mochi 1 preview · @genmoai · 🔖 1.6k</sub><br>一连串写实短镜头：冰原上穿兽皮的旅人、红灯笼中的红裙女子、和鲨鱼一起游泳的人、火山口、沙丘、各种动物和一堆篝火。这是 Genmo 发布开源模型 Mochi 1 预览版时放出的合集。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=KNJ31GwCHKs"><img src="https://i.ytimg.com/vi/KNJ31GwCHKs/maxresdefault.jpg" alt="全城人狂奔回家搞创作" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-knj31gwchks&amp;lang=zh">全城人狂奔回家搞创作</a></b><br><sub>Mochi 1 preview · @AiFicFac</sub><br>上班族、警察、工人、护士和服务员在街头狂奔，最后人潮塞满整条大街，打出 Genmo Mochi 1 字样。AI Fiction Factory 拿“大家都跑着去用新模型做视频”这个梗拍的短片。</td><td width="33%" valign="top"><a href="https://x.com/genmoai/status/1901768522495037650"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1901768376818823168/pu/img/pbY_zdWOpN5NVoip?format=webp&amp;name=small" alt="烛光下冒着热气的炖菜和面包" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-037650&amp;lang=zh">烛光下冒着热气的炖菜和面包</a></b><br><sub>Mochi 1 · @genmoai · ♥ 3</sub><br>一碗炖菜冒着热气，旁边是面包，背景烛光摇曳。Genmo 称这是用 Mochi v1 做的圣帕特里克节短片。</td><td width="33%"></td>
</tr>
</table>

### 📜 历史与纪录

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genmoai/status/1968696629059297558"><img src="https://pbs.twimg.com/amplify_video_thumb/1968694438944710659/img/MZwqjeL_CYNu3njn?format=webp&amp;name=small" alt="向日葵上采蜜的熊蜂微距特写" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-297558&amp;lang=zh">向日葵上采蜜的熊蜂微距特写</a></b><br><sub>Mochi · @genmoai · 🔖 11</sub><br>熊蜂在明亮的向日葵花盘上忙碌，花盘纹理和细小的身体动作清晰可见。Genmo 在宣布 Mochi 小更新时放出的样片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/genmoai/status/1871809405865631833"><img src="https://pbs.twimg.com/ext_tw_video_thumb/1871809107885449216/pu/img/C8VKwK-N5WDRfCsA?format=webp&amp;name=small" alt="钩针圣诞小人在雪地跳舞" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=genmoai-631833&amp;lang=zh">钩针圣诞小人在雪地跳舞</a></b><br><sub>Mochi 1 preview · @genmoai · 🔖 1</sub><br>毛线钩出来的小精灵、篝火旁的圣诞老人、红鼻子驯鹿、小白熊和穿 Genmo 毛衣的绿色小人，在迷你节日布景里扭动跳舞。这是 Genmo 用 Mochi 做的圣诞问候。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
