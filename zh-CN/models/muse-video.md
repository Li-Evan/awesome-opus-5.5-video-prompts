# Muse Video

[← 全部模型](../../README.zh-CN.md) · [English](../../models/muse-video.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=muse-video&lang=zh)

> Meta 的视频模型，在 Muse App、Instagram 和 Meta API 里用。用文字加参考素材生成 4–30 秒的 720p 有声视频，还能续拍和改片。

| | |
|---|---|
| **最新版本** | 2 |
| **发布时间** | 2026-12-16 |
| **状态** | 可用 |
| **厂商** | Meta |
| **哪里能用** | Muse App、Meta AI、Instagram、Edits；Meta Model API |
| **价格** | API $0.08/秒（输入视频同价计费）；App 内限量免费 |
| **单条时长** | 4–30 秒 |
| **分辨率** | 720p |
| **声音** | 对白、配乐、音效 |
| **输入方式** | 纯文字、图生视频、多参考素材、视频输入与编辑 |

名人、政治人物和大型影视公司角色会被拦。API 生成结果保留 30 天，不是零数据留存。

## Muse Video 提示词怎么写

**公式**

```text
[一件事：谁在哪里做什么]，[风格]。
[名字] from @Image1，场景用 @Image2。
[按先后写画面]。[运镜]。
[名字]说："[原话]"。
环境声：[声音]。[只有不想要配乐时才写 no music]
```

**要这样写**

- 素材写成 @Image1、@Video1、@Audio1（大小写要一致），并说明各自用途。
- 人物第一次出现写“名字 from @Image1”，之后直接用名字。
- 约 10 秒、只讲一件事效果最好；超过 20 秒又要一镜到底，写 one continuous shot, no cuts。
- 台词和画面上的字逐字加引号，注明谁说，每句只写一次。
- 续拍时把原片叫作 the previous video，只写接下来发生什么。
- 角色手里拿什么要写明；打斗、追逐拆成短镜头。

**别这样写**

- 别点名写不想要的东西，反而可能让它出现。
- 别写“之后加标题”这类制作备注，会被直接画进视频。
- 给了参考音色，就别再写“低沉男中音”之类的形容词。
- 改片时别堆“100% 保留、只改某处”，直接说改什么。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**每个素材打标签说明用途，10 秒左右只做一件事。**

```text
Mina from @Image1 opens a paper-lantern stall at dusk on the street from @Image2.
She lights one lantern and the warm glow spreads across her face. Slow push-in, one continuous shot.
Mina says: "Open until the last one sells." Soft street chatter, a bicycle bell far off. No music.
```

**续拍写法：只描述接下来发生的事。**

```text
Continue the previous video: the stallholder hands the last lantern to a child, who holds it up and walks off into the crowd. The camera stays where it is. No speech.
```

[官方提示指南 ↗](https://dev.meta.ai/docs/skills/muse-video-2-guide.md) · [Muse Video ↗](https://dev.meta.ai/docs/muse-video)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 30 秒毛毡偶茶铺故事（五个镜头）

用编号分镜、固定招牌文字、角色身高和两张角色设定图，撑住 30 秒的一致性。

```text
Stop-motion animation of handmade felt puppets on a miniature set, with the slightly stepped motion and the tactile felt and knit textures of real stop-motion. No speech. No music. Only soft natural sounds: wind, crunching snow, a door bell, a kettle and tea pouring.

Pip from @Image1, a felt hedgehog puppet in a mustard knitted scarf, opens a tiny tea shop on a snowy street at dawn. The sign above the door reads "PIP'S TEA", and Pip turns the door sign to "OPEN". Pip spots Wren from @Image2, a felt sparrow puppet in a red bobble hat, on the frosty window ledge, brings it inside and pours it the first cup of the day.

Shot by shot:
1. Wide shot of a snowy miniature street at dawn, pink and gold light, snow falling gently. The tiny tea shop has a green wooden door with a glass pane, a frosty front window with a snowy ledge, and a painted wooden sign above the door that reads exactly "PIP'S TEA". Pip opens the door from inside and steps onto the doorstep.
2. Close shot of the door: a small sign hanging on the door reads "CLOSED". Pip turns it around so that it reads "OPEN".
3. Pip looks along the shopfront and spots Wren, sitting on the frosty window ledge, fluffed up against the cold.
4. Pip gently scoops Wren up in both paws and carries it inside through the door.
5. Inside the warm, cozy tea shop, Wren sits on the wooden counter next to a tiny teacup. Pip lifts a small teapot and pours steaming tea into the cup, the first cup of the day. Wren looks up at Pip.

All lettering is already painted before the first shot and stays unchanged through every camera move: the sign above the door reads exactly "PIP'S TEA" on one line, and the door sign reads exactly "OPEN" after Pip turns it. The window glass and the walls are blank.

Pip is about 20 cm (8 inches) tall and Wren about 10 cm (4 inches) tall. Pip wears the mustard knitted scarf and Wren wears the red bobble hat in every shot.

References:
@Image1: character sheet of Pip, the felt hedgehog puppet.
@Image2: character sheet of Wren, the felt sparrow puppet.
```

<details><summary>中文译文</summary>

```text
手工毛毡偶在微缩布景中的定格动画，带真实定格动画那种略微一顿一顿的动作，以及毛毡和针织的触感纹理。没有对白，没有音乐。只有轻柔的自然声：风声、踩雪声、门铃、水壶和倒茶声。

@Image1 中的 Pip 是一只戴芥末黄针织围巾的毛毡刺猬偶，黎明时分在雪街上开张一家小小的茶铺。门上方的招牌写着“PIP'S TEA”，Pip 把门上的牌子翻到“OPEN”。Pip 发现 @Image2 中的 Wren——一只戴红色毛球帽的毛毡麻雀偶——待在结霜的窗台上，就把它带进屋，给它倒上当天第一杯茶。

分镜：
1. 黎明时分微缩雪街的全景，粉金色光线，雪轻轻飘落。小茶铺有一扇带玻璃的绿色木门、结霜的前窗和积雪的窗台，门上方挂着手绘木招牌，上面一字不差地写着“PIP'S TEA”。Pip 从里面打开门，走到门阶上。
2. 门的近景：门上挂的小牌子写着“CLOSED”。Pip 把它翻过来，变成“OPEN”。
3. Pip 沿着店面望过去，看见 Wren 蹲在结霜的窗台上，冻得把羽毛都蓬了起来。
4. Pip 用两只小爪轻轻捧起 Wren，带它进门。
5. 温暖舒适的茶铺里，Wren 坐在木柜台上一只小茶杯旁。Pip 提起小茶壶，把热气腾腾的茶倒进杯里，这是当天第一杯茶。Wren 抬头看着 Pip。

所有文字在第一个镜头前就已画好，任何运镜中都保持不变：门上方招牌一行写着“PIP'S TEA”，Pip 翻过之后门牌写着“OPEN”。窗玻璃和墙面没有任何文字。

Pip 高约 20 cm（8 英寸），Wren 高约 10 cm（4 英寸）。每个镜头里 Pip 都戴着芥末黄针织围巾，Wren 都戴着红色毛球帽。

参考：
@Image1：毛毡刺猬偶 Pip 的角色设定图。
@Image2：毛毡麻雀偶 Wren 的角色设定图。
```

</details>

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/01_multi_shot_story/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · 版权归 Meta Platforms, Inc. 及关联公司（MIT）；视频提示词从 cookbook 的 README 中原样摘录，另附中文翻译。 · [▶ 官方样片](https://github.com/user-attachments/assets/f63c6ffe-e399-43ce-8b0f-e375e3893bac#t=0,22)</sub>

### 只重做结尾：续接生成

结尾不理想时从第 22 秒续接，重申场景、风格、比例和参考图，不必重做整段 30 秒。

```text
Hard cut to inside the warm, cozy tea shop, after Pip has carried Wren in through the door in the previous video. Wren from @Image2, a felt sparrow puppet in a red bobble hat, sits on the wooden counter next to a tiny teacup. Pip from @Image1, a felt hedgehog puppet in a mustard knitted scarf, lifts a small teapot and pours steaming tea into the cup, the first cup of the day. Wren looks up at Pip.

Stop-motion animation of handmade felt puppets on a miniature set, with the slightly stepped motion and the tactile felt and knit textures of real stop-motion. No speech. No music. Only soft natural sounds: a kettle and tea pouring.

Pip is about 20 cm (8 inches) tall and Wren about 10 cm (4 inches) tall. Pip wears the mustard knitted scarf and Wren wears the red bobble hat in every shot.

References:
@Image1: character sheet of Pip, the felt hedgehog puppet.
@Image2: character sheet of Wren, the felt sparrow puppet.
```

<details><summary>中文译文</summary>

```text
硬切到温暖舒适的茶铺内部，接在前一段视频里 Pip 把 Wren 抱进门之后。@Image2 中戴红色毛球帽的毛毡麻雀偶 Wren 坐在木柜台上一只小茶杯旁。@Image1 中戴芥末黄针织围巾的毛毡刺猬偶 Pip 提起小茶壶，把热气腾腾的茶倒进杯里，这是当天第一杯茶。Wren 抬头看着 Pip。

手工毛毡偶在微缩布景中的定格动画，带真实定格动画那种略微一顿一顿的动作，以及毛毡和针织的触感纹理。没有对白，没有音乐。只有轻柔的自然声：水壶和倒茶声。

Pip 高约 20 cm（8 英寸），Wren 高约 10 cm（4 英寸）。每个镜头里 Pip 都戴着芥末黄针织围巾，Wren 都戴着红色毛球帽。

参考：
@Image1：毛毡刺猬偶 Pip 的角色设定图。
@Image2：毛毡麻雀偶 Wren 的角色设定图。
```

</details>

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/01_multi_shot_story/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · 版权归 Meta Platforms, Inc. 及关联公司（MIT）；视频提示词从 cookbook 的 README 中原样摘录，另附中文翻译。 · [▶ 官方样片](https://github.com/user-attachments/assets/f63c6ffe-e399-43ce-8b0f-e375e3893bac#t=22)</sub>

### 摩卡壶与虹吸壶分屏科普

四张阶段图钉在具体秒数上，两侧的物理过程用随时间变化的液位描述，标签锁死不动。

```text
A 20-second split-screen explainer animation with no speech and no music, one continuous shot with no cuts and a locked-off static camera. It animates between the four stage drawings in order: it starts exactly on the stage drawing in @Image1, passes through the stage drawing in @Image2 at about 8 seconds and the stage drawing in @Image3 at about 15 seconds, and ends on the stage drawing in @Image4. All four drawings show the same scene: a cutaway aluminum moka pot on a gas burner in the left half and a glass siphon coffee maker on a gas burner in the right half, divided by a thin vertical white line, on a plain light warm-gray background. The devices, the burners, the layout and the labels stay exactly as drawn; only the liquids, the bubbles and the right burner's flame change.

Left, moka pot: the left burner under the moka pot keeps burning with blue flames from the first frame to the last. From 0 to 3 seconds the water in the bottom water chamber heats and small bubbles form. From 3 seconds, steam pressure pushes the water up through the coffee and the central column into the top chamber: the water goes up the filter basket's tube and through the ground coffee, which stays packed in the filter basket and darkens, and dark brown coffee bubbles out of the side opening near the top of the hollow central column and runs down into the top collecting chamber. The water level in the bottom water chamber falls steadily: about one third full at 8 seconds, a shallow layer at 15 seconds, a thin layer over the bare floor at 20 seconds. At the same time the coffee level in the top collecting chamber rises steadily: about one third full at 8 seconds, about half full at 15 seconds and about 60 percent full at 20 seconds, with the top of the column always standing above the coffee. Throughout the clip the water in the bottom chamber only goes down and the coffee in the top chamber only goes up.

Right, siphon: from 0 to 3 seconds the water in the lower flask heats over the blue flame and starts to bubble. From 3 to 8 seconds the water rises up through the glass tube into the upper funnel, the level in the lower flask falling as the funnel fills, and the water soaks the ground coffee and turns dark brown. From 8 to 12 seconds the coffee brews in the upper funnel, gently bubbling under a light-brown foam, while a shallow layer of water stays in the flask below the end of the tube. At 12 seconds the right burner under the siphon switches off and its blue flame goes out; it is the only burner that goes out. From 12 to 20 seconds the coffee is pulled back down through the glass filter and the tube into the lower flask: the level in the upper funnel sinks while dark brown coffee streams out of the bottom end of the tube and the lower flask fills up, leaving a low dome of spent coffee grounds on the glass filter.

Labels: six labels in dark-gray sans-serif type with thin leader lines, already printed on the background before the shot begins and unchanged throughout. On the left, from top to bottom, they read exactly "Collecting chamber", "Filter basket" and "Water chamber"; on the right, from top to bottom, "Upper funnel", "Glass filter" and "Lower flask". The background, the devices and the burners carry no other writing.

Sound: only the soft hiss of the gas flames, the bubbling and gurgling of the liquids, and a click as the right burner switches off. No speech, no music.

References: @Image1 is stage 1 and the first frame; @Image2 is stage 2, at about 8 seconds; @Image3 is stage 3, at about 15 seconds; @Image4 is stage 4 and the last frame.
```

<details><summary>中文译文</summary>

```text
一段 20 秒的分屏科普动画，没有对白和音乐，一镜到底、没有剪辑，机位固定不动。它按顺序在四张阶段图之间做动画：从 @Image1 的阶段图精确开始，约第 8 秒经过 @Image2，约第 15 秒经过 @Image3，最后停在 @Image4。四张图画的是同一个场景：左半边是燃气灶上的剖面铝制摩卡壶，右半边是燃气灶上的玻璃虹吸壶，中间一条细白竖线分隔，背景是素净的浅暖灰。器具、灶头、布局和标签严格保持原图，只有液体、气泡和右侧灶头的火焰在变。

左侧摩卡壶：壶下的左灶头从第一帧到最后一帧一直燃着蓝色火焰。0 到 3 秒，下壶水室里的水受热，冒出小气泡。第 3 秒起，蒸汽压力把水顶上去，穿过咖啡粉和中央导管进入上壶：水沿粉槽下方的导管上升、穿过咖啡粉（粉始终压实在粉槽里，颜色变深），深棕色咖啡从空心中央导管顶部附近的侧孔冒着泡涌出，流进上方的收集室。下水室水位稳步下降：第 8 秒约三分之一，第 15 秒浅浅一层，第 20 秒只剩薄薄一层盖着壶底。与此同时，上收集室的咖啡液面稳步上升：第 8 秒约三分之一，第 15 秒约一半，第 20 秒约 60%，导管顶端始终高出液面。整段里下室的水只减不增，上室的咖啡只增不减。

右侧虹吸壶：0 到 3 秒，下球里的水在蓝色火焰上加热并开始冒泡。3 到 8 秒，水沿玻璃管升入上方漏斗，下球水位随之下降，水浸透咖啡粉变成深棕色。8 到 12 秒，咖啡在上漏斗里萃取，浅棕色泡沫下轻轻翻泡，下球里仍留着浅浅一层水（低于管口末端）。第 12 秒，虹吸壶下的右灶头关闭，蓝色火焰熄灭；这是唯一熄灭的灶头。12 到 20 秒，咖啡经玻璃滤器和玻璃管被吸回下球：上漏斗液面下降，深棕色咖啡从管子下端流出，下球逐渐装满，玻璃滤器上留下一个低矮的咖啡渣圆丘。

标签：六个深灰色无衬线标签，带细引线，镜头开始前就已印在背景上，全程不变。左侧从上到下依次是“Collecting chamber”“Filter basket”“Water chamber”；右侧从上到下依次是“Upper funnel”“Glass filter”“Lower flask”。背景、器具和灶头上没有其他文字。

声音：只有燃气火焰轻微的嘶嘶声、液体的咕嘟冒泡声，以及右灶头关闭时的一声咔嗒。没有对白，没有音乐。

参考：@Image1 是阶段 1，也是首帧；@Image2 是阶段 2，约第 8 秒；@Image3 是阶段 3，约第 15 秒；@Image4 是阶段 4，也是尾帧。
```

</details>

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/02_stage_by_stage_explainer/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · 版权归 Meta Platforms, Inc. 及关联公司（MIT）；视频提示词从 cookbook 的 README 中原样摘录，另附中文翻译。 · [▶ 官方样片](https://github.com/user-attachments/assets/77336465-0161-455f-ac75-be99c65eb915#t=0,15)</sub>

### 科普片续接并落在最终图上

续接提示词只描述最后 5 秒发生什么，并把尾帧钉在一张图上。

```text
Continue the previous video as one continuous shot with no cuts, with the same locked-off static camera and the same split-screen layout, no speech and no music. These are the last 5 seconds of the explainer, and they end on the stage drawing in @Image1.

Left, moka pot: the left burner under the moka pot keeps burning with blue flames to the last frame. Steam pressure pushes the last of the water up through the coffee and the central column into the top chamber: a last gentle sputter of coffee comes out of the side opening near the top of the hollow central column and runs down into the top collecting chamber, whose coffee level rises slightly to about 60 percent full, with the top of the column standing above the coffee. The bottom water chamber ends with only a thin layer of water over its bare floor. The coffee in the top chamber stays in the top chamber.

Right, siphon: the right burner under the siphon stays off. The coffee keeps being pulled back down through the glass filter and the tube into the lower flask: the level in the upper funnel sinks until the funnel is empty, while dark brown coffee streams out of the bottom end of the tube and the lower flask fills up. A low dome of spent coffee grounds is left on the glass filter, inside the clear glass upper funnel, which stays in place on top of the flask.

Labels: the six labels in dark-gray sans-serif type with thin leader lines stay exactly as they are, unchanged to the last frame. On the left, from top to bottom, they read exactly "Collecting chamber", "Filter basket" and "Water chamber"; on the right, from top to bottom, "Upper funnel", "Glass filter" and "Lower flask". The background, the devices and the burners carry no other writing.

Sound: only the soft hiss of the left gas flame and the gurgling of the liquids. No speech, no music.

References: @Image1 is the final stage drawing and the last frame.
```

<details><summary>中文译文</summary>

```text
把前一段视频作为一个连续镜头接着做，不剪辑，保持同样固定的机位和分屏布局，没有对白和音乐。这是科普片的最后 5 秒，结束在 @Image1 的阶段图上。

左侧摩卡壶：壶下左灶头的蓝色火焰一直烧到最后一帧。蒸汽压力把最后的水顶上去，穿过咖啡和中央导管进入上壶：咖啡从空心中央导管顶部附近的侧孔最后轻轻喷溅几下，流进上收集室，液面略升到约 60%，导管顶端仍高出咖啡。下水室最后只剩薄薄一层水盖着壶底。上室里的咖啡就留在上室。

右侧虹吸壶：壶下右灶头保持熄灭。咖啡继续经玻璃滤器和玻璃管被吸回下球：上漏斗液面下降直到排空，深棕色咖啡从管子下端流出，下球逐渐装满。玻璃滤器上留下一个低矮的咖啡渣圆丘，位于透明玻璃上漏斗内，漏斗仍稳稳装在下球上。

标签：六个带细引线的深灰色无衬线标签保持原样，直到最后一帧都不变。左侧从上到下依次是“Collecting chamber”“Filter basket”“Water chamber”；右侧从上到下依次是“Upper funnel”“Glass filter”“Lower flask”。背景、器具和灶头上没有其他文字。

声音：只有左侧燃气火焰轻微的嘶嘶声和液体的咕噜声。没有对白，没有音乐。

参考：@Image1 是最终阶段图，也是尾帧。
```

</details>

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/02_stage_by_stage_explainer/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · 版权归 Meta Platforms, Inc. 及关联公司（MIT）；视频提示词从 cookbook 的 README 中原样摘录，另附中文翻译。 · [▶ 官方样片](https://github.com/user-attachments/assets/77336465-0161-455f-ac75-be99c65eb915#t=15)</sub>

### 一镜到底气泡水广告：果园到泳池

写清运镜路线、锁定产品外观、给出片尾卡原文，并用首帧图和片尾图定住两端。

```text
A 20-second ad for BRIGHTWATER sparkling water, in one continuous, fast-moving shot, no cuts, no speech. Start on the can from @Image1 among yuzu fruit on a sunlit branch, exactly as in the first frame @Image3. The camera pulls away and flies low and fast through the sunlit yuzu orchard, racing between the trees, and out over a turquoise pool, skimming just above the glittering water toward a second can of the same drink standing still on the stone edge of the pool, visible ahead as the camera approaches. The camera lands on that can, rushing in close to it, as a big splash of pool water erupts high behind and around it, sparkling droplets flying through the sunlight. Then the camera settles, and in the last three seconds it finishes on the end card from @Image4: the can standing at the pool's edge on the right, and on the left, over the turquoise water, large white bold condensed capitals reading exactly "BRIGHTWATER" with the line "Bright by nature." in smaller white type directly below it. The end card lettering stays still and unchanged until the end. The trees, water and sky carry no other writing.

Keep the can exactly as in @Image1 and @Image2 throughout: a tall slim pale butter-yellow matte can beaded with water droplets, a silver lid with a pull tab, a silver base, a white wave logo, "BRIGHTWATER" in white bold condensed capitals and "YUZU SPARKLING" in green capitals between two short green lines below it. The lettering on the can reads exactly "BRIGHTWATER" and "YUZU SPARKLING" and stays unchanged through the camera moves and the splash.

Sound: upbeat instrumental music, rushing air, and the big splash. No speech.

References: @Image1 is the product photo of the can; @Image2 shows the same can from three angles; @Image3 is the first frame; @Image4 is the final end card frame.
```

<details><summary>中文译文</summary>

```text
BRIGHTWATER 气泡水的 20 秒广告，一个快速运动的连续镜头，不剪辑、无对白。从阳光下枝头柚子果实间、@Image1 那只易拉罐开始，与首帧 @Image3 完全一致。摄影机拉开，贴低高速飞过洒满阳光的柚子园，在树间穿梭，冲到一片碧绿的泳池上方，贴着波光粼粼的水面掠向立在池边石台上的另一只同款饮料罐——飞近时它已在前方可见。摄影机落到那只罐子上、快速贴近时，身后和周围猛地炸起一大片池水水花，晶亮的水珠在阳光里飞溅。随后摄影机稳住，最后三秒停在 @Image4 的片尾卡上：右侧是立在池边的罐子，左侧碧水之上是白色粗体窄身大写字母“BRIGHTWATER”，正下方用较小的白字写“Bright by nature.”。片尾文字静止不变直到结束。树木、水面和天空上没有其他文字。

全程让罐子与 @Image1、@Image2 完全一致：高瘦的浅奶油黄哑光罐身，挂着水珠，带拉环的银色罐盖、银色罐底、白色波浪标志、白色粗体窄身大写“BRIGHTWATER”，下方两道绿色短线之间是绿色大写“YUZU SPARKLING”。罐身文字准确写作“BRIGHTWATER”和“YUZU SPARKLING”，运镜和水花中都不变形。

声音：轻快的纯音乐、呼啸的风声和那一声大水花。无对白。

参考：@Image1 是罐子的产品照；@Image2 是同一只罐子的三个角度；@Image3 是首帧；@Image4 是最终片尾卡画面。
```

</details>

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/03_single_image_product_ad/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · 版权归 Meta Platforms, Inc. 及关联公司（MIT）；视频提示词从 cookbook 的 README 中原样摘录，另附中文翻译。 · [▶ 官方样片](https://github.com/user-attachments/assets/4b5406c6-d3c9-476d-9d07-74c08686cca3)</sub>

### 雪天茶铺无缝循环首屏视频

网页首屏循环：固定机位，倒茶、热气和落雪保持匀速，左侧三分之一留暗给标题文字。

```text
One continuous shot, no cuts, static locked-off camera. Inside the cozy miniature snowy tea shop: Pip from @Image1, a hand-stitched felt hedgehog with brown wool-loop spines, cream face and a mustard-yellow knit scarf, stands behind the wooden counter on the right of frame and gently pours steaming tea from a small copper kettle into a white teacup, a thin steady stream, steam curling upward. Wren from @Image2, a small grey felt sparrow in a red knit beanie with a cream pom-pom, sits on the counter watching the pour, head tilting softly. Snow drifts past the lace-curtained window behind them, warm lamplight glows, hanging lavender sways almost imperceptibly. Calm, slow, seamless motion that loops cleanly from end back to start: the pour, steam and snowfall hold steady throughout. Use @Image4 for the target composition and framing; the left third stays calm, dark and empty. No speech, no music, gentle teashop ambience only. References: Pip is the hedgehog from @Image1; Wren is the sparrow from @Image2; the snowy shop set is @Image3; the composition keyframe is @Image4.
```

<details><summary>中文译文</summary>

```text
一个连续镜头，不剪辑，机位固定。温馨的微缩雪景茶铺内部：@Image1 的 Pip——一只手缝毛毡刺猬，棕色毛圈做的刺、奶油色的脸、芥末黄针织围巾——站在画面右侧木柜台后，用小铜壶把热茶轻轻倒进白色茶杯，细细一股稳定的茶流，热气袅袅上升。@Image2 的 Wren——戴奶白毛球红色针织帽的灰色毛毡小麻雀——蹲在柜台上看着倒茶，脑袋轻轻歪了歪。身后挂蕾丝窗帘的窗外雪花飘过，暖黄灯光，悬挂的薰衣草几乎难以察觉地轻晃。动作平静、缓慢、无缝，能从结尾干净地循环回开头：倒茶、热气和落雪全程保持稳定。按 @Image4 的目标构图取景；左侧三分之一保持安静、偏暗、留空。无对白、无音乐，只有茶铺里轻柔的环境声。参考：Pip 是 @Image1 的刺猬；Wren 是 @Image2 的麻雀；雪景店铺布景是 @Image3；构图关键帧是 @Image4。
```

</details>

<sub>[Meta Model Cookbook (Muse Video)](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/09_muse_image_video/05_muse_code_image_tool/README.md) · [MIT](https://github.com/meta-models/meta-model-cookbook/blob/473a10bff160f9579b7c5c217bea624b0bb5bff7/LICENSE) · 版权归 Meta Platforms, Inc. 及关联公司（MIT）；视频提示词从 cookbook 的 README 中原样摘录，另附中文翻译。 · [▶ 官方样片](https://github.com/user-attachments/assets/058d874f-be33-453f-a21b-4d1a0cbd245c)</sub>

## 社区案例（57）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-829791&amp;lang=zh">九分钟手绘风森林小动物寓言</a></b><br><sub>Muse Video 2 · @henrydaubrez · 🔖 67</sub><br>九分多钟、带旁白的森林小动物寓言，画风像上世纪七十年代的手绘长片。作者拿到 Muse Video 2 内测资格后十天做完，靠续接上一段推进剧情，主要精力花在旁白和节奏上。</td><td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxescu-514178&amp;lang=zh">一镜到底：探测车驾驶员的告别</a></b><br><sub>Muse Video 2 · @maxescu · 🔖 315 · <a href="https://x.com/maxescu/status/2135099680971514178">提示词 ↗</a></sub><br>以一张 Midjourney V9 图片为起点，Muse Video 2 生成 25 秒不切镜的特写：女驾驶员最后一次停好探测车，轻声和它道别。帖子给出完整提示词，台词和镜头选择都写清了。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mzixioxio155612/status/2133007196929904952"><img src="https://pbs.twimg.com/amplify_video_thumb/2133007162905657344/img/UhoB1GNefHZ9_38r?format=webp&amp;name=small" alt="海边车站戴耳机少女的风中特写" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mzixioxio155612-904952&amp;lang=zh">海边车站戴耳机少女的风中特写</a></b><br><sub>Muse Video · @mzixioxio155612 · 🔖 309 · <a href="https://x.com/mzixioxio155612/status/2133007731951120841">提示词 ↗</a></sub><br>穿黄色针织衫的年轻女子在海边站台回头看向镜头，海风把发丝吹过脸庞。作者用 Muse 反复改提示词生成，8000 字提示词放在下面免费用。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/maxescu/status/2134999097668968607"><img src="https://pbs.twimg.com/amplify_video_thumb/2134998924310061057/img/e99PqEazuS6MKm9D?format=webp&amp;name=small" alt="一张剧照扩成科幻喜剧预告片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=maxescu-968607&amp;lang=zh">一张剧照扩成科幻喜剧预告片</a></b><br><sub>Muse Video 2 · @maxescu · 🔖 150 · <a href="https://x.com/maxescu/status/2134999097668968607">提示词 ↗</a></sub><br>上面是一张 Midjourney V9 电影感剧照，下面是它扩出的 25 秒预告片：控制台、飞船、机库，同一个世界和色调，剪得飞快还带台词和笑点。Muse Video 2 按帖子里的短提示词生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/yangleiocx3/status/2106341712100532723"><img src="https://pbs.twimg.com/amplify_video_thumb/2106341470475022336/img/7Mo4N6_abwgtpLq_?format=webp&amp;name=small" alt="烟雨稻田里牵牛少女一镜到底" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yangleiocx3-532723&amp;lang=zh">烟雨稻田里牵牛少女一镜到底</a></b><br><sub>Muse Video · @yangleiocx3 · 🔖 116 · <a href="https://x.com/yangleiocx3/status/2106341712100532723">提示词 ↗</a></sub><br>少女举着荷叶挡雨，爬上水牛背仰面躺下，镜头一路升高，拍出整片稻田。Muse 一镜生成，帖里有完整的中文提示词。</td><td width="50%" valign="top"><a href="https://x.com/marcusyul/status/2133338116295725156"><img src="https://pbs.twimg.com/amplify_video_thumb/2133338091419267072/img/Pfg7uXHC4OrPCozA?format=webp&amp;name=small" alt="同一间小餐馆拍出几代电影质感" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=marcusyul-725156&amp;lang=zh">同一间小餐馆拍出几代电影质感</a></b><br><sub>Muse Video 2 · @marcusyul · 🔖 92</sub><br>同一位男客和女服务员守着餐馆吧台，画面从五十年代黑白、浓艳彩色、七十年代胶片颗粒一路变到现代特写。作者称这段 30 秒 Muse Video 2 视频只用了一条提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/Saccc_c/status/2133363014489592136"><img src="https://pbs.twimg.com/amplify_video_thumb/2133362498531438592/img/1u_BqXLHMR_dBugT?format=webp&amp;name=small" alt="漫画分镜变成的桌上对决动画" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=saccc_c-592136&amp;lang=zh">漫画分镜变成的桌上对决动画</a></b><br><sub>Muse Video 2 · @Saccc_c · 🔖 64</sub><br>阳光小院里，老人和少年在桌上推盘对决，下方同步展示黑白漫画分镜。作者先用 Higgsfield 画分镜，再当参考图交给 Muse Video 2，一次生成 30 秒动画，花费约 1.2 美元。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/Soranlan/status/2106005674169909638"><img src="https://pbs.twimg.com/amplify_video_thumb/2106005428429811713/img/xLXvwslRhdVEJC7g?format=webp&amp;name=small" alt="带毛孔质感的超近距时尚人像" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=soranlan-909638&amp;lang=zh">带毛孔质感的超近距时尚人像</a></b><br><sub>Muse Video · @Soranlan · 🔖 36 · <a href="https://x.com/Soranlan/status/2106005674169909638">提示词 ↗</a></sub><br>镜头贴着一位年轻女性的脸移动，现场闪光灯偶尔一闪，背后是虚化的展厅光斑。以上传照片为参考的长提示词，把毛孔、小瑕疵、唇纹和闪光逻辑都写得很细。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/supereasyit/status/2115445144636023217"><img src="https://pbs.twimg.com/amplify_video_thumb/2115445100218298368/img/czhQQ0Ke3kr1-CTH?format=webp&amp;name=small" alt="渡轮上独自出神的女孩，胶片情绪片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=supereasyit-023217&amp;lang=zh">渡轮上独自出神的女孩，胶片情绪片</a></b><br><sub>Muse Video · @supereasyit · 🔖 9 · <a href="https://x.com/supereasyit/status/2115445302132175099">提示词 ↗</a></sub><br>渡轮船舱里，条纹光影落在一个女孩脸上；随后她靠着栏杆看远处另一艘渡轮，又沿着甲板走远。作者说是 Muse 直出，提示词不长，放在评论区。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2105645639703183753"><img src="https://pbs.twimg.com/amplify_video_thumb/2105645218175557632/img/vTa-8qxPEWbJR06k?format=webp&amp;name=small" alt="闪光灯下的超近距离真实肤质人像" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-183753&amp;lang=zh">闪光灯下的超近距离真实肤质人像</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 1.5k · <a href="https://x.com/leaf_sanren/status/2105645639703183753">提示词 ↗</a></sub><br>镜头在极近距离绕着一位年轻女子的脸缓缓移动，偶尔有现场闪光灯亮起。用 Meta 的 Muse 生成，作者在帖子里贴出了按秒分段的中文长提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/bobolv235824/status/2128119887948329117"><img src="https://pbs.twimg.com/amplify_video_thumb/2128118578335608833/img/Tuszm7dosM5VUQpl?format=webp&amp;name=small" alt="睫毛、皮肤与红唇的超近微距" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bobolv235824-329117&amp;lang=zh">睫毛、皮肤与红唇的超近微距</a></b><br><sub>Muse Video · @bobolv235824 · 🔖 391 · <a href="https://x.com/bobolv235824/status/2128119922282873273">提示词 ↗</a></sub><br>竖屏超近景缓缓掠过金发女子的睫毛、毛孔、鼻尖和红润嘴唇，把皮肤质感推到最前面。用 Muse 生成，约 4000 字的长提示词贴在评论里。</td><td width="50%" valign="top"><a href="https://x.com/Yobert88ace/status/2130943227817804012"><img src="https://pbs.twimg.com/amplify_video_thumb/2130942939270696960/img/Zs-1mxNmJqk8U4UZ?format=webp&amp;name=small" alt="有无导演技能，同款动画片头对比" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=yobert88ace-804012&amp;lang=zh">有无导演技能，同款动画片头对比</a></b><br><sub>Muse Video · @Yobert88ace · 🔖 193</sub><br>24 秒的原创片头讲千禧年小城男孩偶遇神秘生物。同样用 Muse 做两版，左边直接生成，右边装开源技能 muse-video-skill；作者认为装技能后运镜更有电影感，但连续性出过错。</td>
</tr>
</table>

[故事与短片全部：18 个案例 + 2 条官方示例 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=muse-video&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/mattshumer_/status/2133332472737787904"><img src="https://pbs.twimg.com/amplify_video_thumb/2133332384225308672/img/VVNJ3eaQQf6yYOnc?format=webp&amp;name=small" alt="机械虫型战争机器爬过城市高楼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=mattshumer_-787904&amp;lang=zh">机械虫型战争机器爬过城市高楼</a></b><br><sub>Muse Video 2 · @mattshumer_ · 🔖 374</sub><br>黑色虫形机器人爬过楼体外墙，近距离展示机械细节，又和蜜蜂似的小无人机对上，还有个蜜蜂骑上机器蚂蚁、被打上“CENSORED”的搞笑镜头。作者说只用一条文字提示词，就在 Higgsfield 上让 Muse Video 2 出了含 20 个切镜的 30 秒成片，花费 1.2 美元。</td><td width="50%" valign="top"><a href="https://x.com/7998l201/status/2106721239498903809"><img src="https://pbs.twimg.com/amplify_video_thumb/2106721076072116226/img/T3-4fW4nDV8ky-Fa?format=webp&amp;name=small" alt="白衣青衣两女子金色云海竞速" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-903809&amp;lang=zh">白衣青衣两女子金色云海竞速</a></b><br><sub>Muse Video · @7998l201 · 🔖 6 · <a href="https://x.com/7998l201/status/2106721239498903809">提示词 ↗</a></sub><br>镜头从身后追拍，白衣与青衣女子在浮岛、云瀑和朝阳楼阁间你追我赶。这段 10 秒长镜头由 Muse 生成，提示词按秒写明剧情和运镜要求。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/jarvis11x/status/2105686832063434859"><img src="https://pbs.twimg.com/amplify_video_thumb/2105684402546094081/img/IuGW_2At_IQUBJNv?format=webp&amp;name=small" alt="霓虹雨夜里的一分钟功夫对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=jarvis11x-434859&amp;lang=zh">霓虹雨夜里的一分钟功夫对决</a></b><br><sub>Muse Video · @jarvis11x · 🔖 86 · <a href="https://x.com/jarvis11x/status/2105686832063434859">提示词 ↗</a></sub><br>黑衣人与灰蓝长衫的对手在霓虹环绕的雨夜天台上快速拆招。整段 60 秒由 Muse Video 生成，分 6 段写的分镜提示词贴在回复里。</td><td width="50%"></td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/gillesguerraz/status/2133648217438847404"><img src="https://pbs.twimg.com/amplify_video_thumb/2133647724419457024/img/5ChCIDvkmL44hK4M?format=webp&amp;name=small" alt="同一句台词演出四种情绪的试镜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=gillesguerraz-847404&amp;lang=zh">同一句台词演出四种情绪的试镜</a></b><br><sub>Muse Video 2 · @gillesguerraz · 🔖 2.3k · <a href="https://x.com/gillesguerraz/status/2133648217438847404">提示词 ↗</a></sub><br>固定机位的试镜特写：画外的选角导演依次报出自豪、内疚、释然、怀疑，她每次演出对应的情绪，再说同一句三个词的短台词，口型也对得上。Muse Video 2 按帖子里带时间轴的提示词生成 30 秒一镜到底。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/bobolv235824/status/2125565638341263658"><img src="https://pbs.twimg.com/amplify_video_thumb/2125564363046359040/img/9peWw3IL0_JIBabZ?format=webp&amp;name=small" alt="素颜质感的女生面部特写" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=bobolv235824-263658&amp;lang=zh">素颜质感的女生面部特写</a></b><br><sub>Muse Video · @bobolv235824 · 🔖 7.5k · <a href="https://x.com/bobolv235824/status/2125585066898403702">提示词 ↗</a></sub><br>竖屏近景拍一位年轻女子的脸，她眼神和角度微微变化，皮肤纹理和碎发清晰可见。用 Muse 生成，评论区放出了长达 3500 词的完整提示词。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/venturetwins/status/2133637348395266115"><img src="https://pbs.twimg.com/amplify_video_thumb/2133636864808718336/img/FnRbmsx7ieOvyBwb?format=webp&amp;name=small" alt="手机随拍大叔遛卷毛狗" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=venturetwins-266115&amp;lang=zh">手机随拍大叔遛卷毛狗</a></b><br><sub>Muse Video 2 · @venturetwins · 🔖 671 · <a href="https://x.com/venturetwins/status/2133638554358313070">提示词 ↗</a></sub><br>竖屏手持画面里，一位大叔在车道上用蓝色牵引绳遛卷毛狗，乍看就是邻居随手拍的手机视频。Muse Video 2 纯文字一次生成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/OriSilver/status/2133708028155199697"><img src="https://pbs.twimg.com/amplify_video_thumb/2133707257309257728/img/mZBpRbV_3NtGytcw?format=webp&amp;name=small" alt="UGC 风格的软糖开袋特写" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=orisilver-199697&amp;lang=zh">UGC 风格的软糖开袋特写</a></b><br><sub>Muse Video 2 · @OriSilver · 🔖 980</sub><br>25 秒竖屏短片：戴戒指的手在暖光里打开一袋肌酸软糖，展示背面标签，把三颗软糖叠在指尖，做出普通用户随手拍的质感。用 Muse Video 2 生成，作者另附一篇讲提示词写法的长文。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/msjiaozhu/status/2134502568089018453"><img src="https://pbs.twimg.com/amplify_video_thumb/2134502519510573056/img/CWlsE8pmbJHXla6s?format=webp&amp;name=small" alt="傍晚观景台上的旅行口播" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=msjiaozhu-018453&amp;lang=zh">傍晚观景台上的旅行口播</a></b><br><sub>Muse Video 2 · @msjiaozhu · 🔖 748 · <a href="https://x.com/msjiaozhu/status/2134502570999865361">提示词 ↗</a></sub><br>年轻女子对着镜头聊天，转身看暮色中的河景，再回头微笑，人物始终一致，还带台湾腔。Muse Video 2 直出 30 秒，提示词在评论区。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106557061454803234"><img src="https://pbs.twimg.com/amplify_video_thumb/2106556785331224576/img/ODhqrrJiEZXk56jd?format=webp&amp;name=small" alt="玄关蹲下帮她扣鞋，换来额头一吻" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-803234&amp;lang=zh">玄关蹲下帮她扣鞋，换来额头一吻</a></b><br><sub>Muse Video · @7998l201 · 🔖 720 · <a href="https://x.com/7998l201/status/2106557061454803234">提示词 ↗</a></sub><br>她在门口单脚蹦着，高跟鞋的带子怎么也扣不上，男友蹲下帮她扣好，她弯腰亲了他一下。Muse 生成的 10 秒竖屏一镜到底，提示词按男友第一人称来写，中文全文在原帖。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/SUOHA_AI/status/2134569983120212199"><img src="https://pbs.twimg.com/amplify_video_thumb/2134566936260313088/img/vxPf3UHG7JlVZCKM?format=webp&amp;name=small" alt="街头生活感短片：两代 Muse 对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=suoha_ai-212199&amp;lang=zh">街头生活感短片：两代 Muse 对比</a></b><br><sub>Muse Video 2 · @SUOHA_AI · 🔖 408</sub><br>上下对比旧版 Muse Video 和 Muse Video 2：提示词照旧、只换主角，拍一位年轻女生拿着饮料逛小巷。作者觉得新版的长相、穿搭和手里的东西稳得多。</td><td width="50%" valign="top"><a href="https://x.com/DDJCXX/status/2134891617249292529"><img src="https://pbs.twimg.com/amplify_video_thumb/2134886410205446145/img/SKCvdouM-47PWwX4?format=webp&amp;name=small" alt="车内独白：精修版对比瑕疵版" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=ddjcxx-292529&amp;lang=zh">车内独白：精修版对比瑕疵版</a></b><br><sub>Muse Video 2 · @DDJCXX · 🔖 198</sub><br>两条都由 Muse Video 2 纯文字生成、说同一句话：左边按常见的高清电影感写法，精致得像广告；右边主动要求瑕疵，昏暗疲惫，像手机随手拍。完整写法见作者长文。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/leaf_sanren/status/2116479544127300077"><img src="https://pbs.twimg.com/amplify_video_thumb/2116468567508217856/img/2oPUxlmkmJvSs--v?format=webp&amp;name=small" alt="车里随手自拍般的写实短片" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-300077&amp;lang=zh">车里随手自拍般的写实短片</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 184 · <a href="https://x.com/leaf_sanren/status/2116479544127300077">提示词 ↗</a></sub><br>头发乱蓬蓬的绿卫衣男生坐在副驾，对着手机腼腆一笑，窗外街景缓缓后退。作者从抖音视频反推提示词，让 Muse 先出一张故意拍砸的自拍，再图生视频，两段提示词都公开了。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2105680036309483529"><img src="https://pbs.twimg.com/amplify_video_thumb/2105679642275495936/img/X3AcGfpWk4Etxlbd?format=webp&amp;name=small" alt="深夜沙发上的小龙虾约会" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-483529&amp;lang=zh">深夜沙发上的小龙虾约会</a></b><br><sub>Muse Video · @7998l201 · 🔖 143 · <a href="https://x.com/7998l201/status/2105680036309483529">提示词 ↗</a></sub><br>换上宽松男款 T 恤的女生把男友拉到沙发上，剥虾投喂、打闹、靠进怀里，整段是暖光下手机随手拍的质感。用 Muse 直接生成的竖屏续集，结尾有一句台词。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106398601324978451"><img src="https://pbs.twimg.com/amplify_video_thumb/2106398427294932993/img/Ep9DqyHcx7_8W4Ak?format=webp&amp;name=small" alt="清晨第一视角：帮她重系衬衫扣子" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-978451&amp;lang=zh">清晨第一视角：帮她重系衬衫扣子</a></b><br><sub>Muse Video · @7998l201 · 🔖 106 · <a href="https://x.com/7998l201/status/2106398601324978451">提示词 ↗</a></sub><br>10 秒手持一镜，恋人视角：穿超大白衬衫的女生让对方帮忙重系扣错的扣子，接着凑过来亲了一下脸颊。提示词按秒用中文写成，Muse 一次生成。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106185393574203745"><img src="https://pbs.twimg.com/amplify_video_thumb/2106184663991820288/img/sTHDJpfetjzlHngP?format=webp&amp;name=small" alt="雨街同撑一把伞的暧昧瞬间" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-203745&amp;lang=zh">雨街同撑一把伞的暧昧瞬间</a></b><br><sub>Muse Video · @7998l201 · 🔖 35 · <a href="https://x.com/7998l201/status/2106185393574203745">提示词 ↗</a></sub><br>竖屏手机实拍感镜头：女生挤在同一把伞下，替对方擦掉脸上的雨水，然后笑着跑开。纯文字生成，中文提示词按秒安排动作，并写明镜头和声音。</td>
</tr>
</table>

[口播、UGC 与 Vlog 全部 16 条 →](https://li-evan.github.io/awesome-ai-video-prompts/?m=muse-video&c=ugc&lang=zh)

### 📜 历史与纪录

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/leaf_sanren/status/2115780679669858611"><img src="https://pbs.twimg.com/amplify_video_thumb/2115779867879108609/img/T9Y4DAPoTw-ehh5Q?format=webp&amp;name=small" alt="藏区石板巷里的牦牛与红袍行人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=leaf_sanren-858611&amp;lang=zh">藏区石板巷里的牦牛与红袍行人</a></b><br><sub>Muse Video · @leaf_sanren · 🔖 50 · <a href="https://x.com/leaf_sanren/status/2115780679669858611">提示词 ↗</a></sub><br>手持镜头跟着一头牦牛和一位红袍行人走进挂满经幡的湿石板小巷，远处是雪山。作者参照抖音热门视频反推提示词，再交给 Muse 生成，帖子里公开了两条完整版本。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2105634195863457928"><img src="https://pbs.twimg.com/amplify_video_thumb/2105633414774951936/img/Rf_ezkMyRL1KXCVx?format=webp&amp;name=small" alt="古风画卷里的咸阳城楼怀古" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-457928&amp;lang=zh">古风画卷里的咸阳城楼怀古</a></b><br><sub>Muse Video · @7998l201 · 🔖 30 · <a href="https://x.com/7998l201/status/2105634195863457928">提示词 ↗</a></sub><br>照着许浑《咸阳城东楼》做的古风彩绘短片：文士登上城楼，看渭水、芦苇和秦汉旧苑，山雨欲来。用 Muse 纯文字生成，提示词分五段、每段十秒。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/zhu185178/status/2116558883405853182"><img src="https://pbs.twimg.com/amplify_video_thumb/2116558358933327872/img/h_0Te4n3e2AHTYtP?format=webp&amp;name=small" alt="把《清明上河图》里的宋朝街市拍活" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=zhu185178-853182&amp;lang=zh">把《清明上河图》里的宋朝街市拍活</a></b><br><sub>Muse Video · @zhu185178 · 🔖 337</sub><br>码头上扛货的脚夫、人挤人的拱桥、摊贩成排的街市，照着《清明上河图》还原出北宋的市井日常。作者用 Muse 制作。</td><td width="50%" valign="top"><a href="https://x.com/PixelAigc/status/2106621355865133102"><img src="https://pbs.twimg.com/amplify_video_thumb/2106621271597551616/img/Idm18Yi071jFRdvH?format=webp&amp;name=small" alt="唐宴上李白举杯演绎《将进酒》" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=pixelaigc-133102&amp;lang=zh">唐宴上李白举杯演绎《将进酒》</a></b><br><sub>Muse Video · @PixelAigc · 🔖 45 · <a href="https://x.com/PixelAigc/status/2106621355865133102">提示词 ↗</a></sub><br>45 秒写实电影风的《将进酒》：红灯笼下宾客满座，景别不断变化，李白端杯朝夜空敬酒。只用一段简短的中文提示词，交给 Muse 生成。</td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/techhalla/status/2133323010308477261"><img src="https://pbs.twimg.com/media/HZsXFTDWUAAKysv?format=webp&amp;name=small" alt="按分轨演奏的多机位乐队 MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=techhalla-477261&amp;lang=zh">按分轨演奏的多机位乐队 MV</a></b><br><sub>Muse Video 2 · @techhalla · 🔖 523</sub><br>一支约 6 分钟的教程视频，以复古郊区风乐队 MV 为例：鼓手、主唱各自跟着分开的音轨演奏演唱，中间穿插家里场景和骑车的孩子。先从一张全员画面做出 8 个机位的起始帧，再用上一段的尾帧接下一段 5 秒片段。</td><td width="50%" valign="top"><a href="https://x.com/li9292/status/2105727318291341602"><img src="https://pbs.twimg.com/amplify_video_thumb/2105727270090407936/img/RiQaLXxnXv3_ilPO?format=webp&amp;name=small" alt="杂志版式里的卡点换装短片" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=li9292-341602&amp;lang=zh">杂志版式里的卡点换装短片</a></b><br><sub>Muse Video · @li9292 · 🔖 33 · <a href="https://x.com/li9292/status/2105727318291341602">提示词 ↗</a></sub><br>同一位女生始终居中，服装、姿势和大号杂志字体跟着节拍切换，从 ONE HIT 封面一直换到西装版面。用 Muse，以参考图加逐秒中文提示词生成。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/cgnot996/status/2108157846005350754"><img src="https://pbs.twimg.com/amplify_video_thumb/2108154098436681728/img/tXmcL2f0oA4hcPgh?format=webp&amp;name=small" alt="水墨水彩讲述玄帝传说的MV" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=cgnot996-350754&amp;lang=zh">水墨水彩讲述玄帝传说的MV</a></b><br><sub>Muse Video · @cgnot996 · 🔖 19</sub><br>为歌曲《玄帝宫》做的水墨水彩风MV，有市井烟火，也有乘蛇腾云的身影，故事源自荆州的玄帝传说。创作者让 Grok Bot 调用本机 Claude Opus 5.5 编排，图片和动画由 Muse 生成。</td><td width="50%" valign="top"><a href="https://x.com/29meat_ai/status/2115038221801570564"><img src="https://pbs.twimg.com/amplify_video_thumb/2115037823107735552/img/vc_9BFT_XoWYxtCu?format=webp&amp;name=small" alt="二次元少女舞台热舞，运镜灯效拉满" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=29meat_ai-570564&amp;lang=zh">二次元少女舞台热舞，运镜灯效拉满</a></b><br><sub>Muse Video · @29meat_ai · 🔖 820</sub><br>穿白外套的二次元少女在紫色舞台上跳舞，接着分出左右分身，激光线交错，大字标题砸到画面上。角色图用 GPT Image 2.5 画，舞蹈由 Muse 生成，再让 Opus 5.5 把运镜和声音推到高潮。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/li9292/status/2105706754474639671"><img src="https://pbs.twimg.com/amplify_video_thumb/2105706675432747009/img/Xw51-_2HwOSZ1K7p?format=webp&amp;name=small" alt="故意拍糙的手机固定机位舞蹈" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=li9292-639671&amp;lang=zh">故意拍糙的手机固定机位舞蹈</a></b><br><sub>Muse Video · @li9292 · 🔖 37 · <a href="https://x.com/li9292/status/2105706754474639671">提示词 ↗</a></sub><br>素色房间里，女生随鼓点做一连串卡点动作，像手机架着直接拍的。用 Muse 按一份分段计时的中文提示词生成，里面专门要求噪点、运动模糊和曝光漂移。</td><td width="50%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=vastxie-844198&amp;lang=zh">水墨长镜头：红伞行人过石桥</a></b><br><sub>Muse Video 2 · @vastxie · 🔖 275 · <a href="https://x.com/vastxie/status/2133357705024942120">提示词 ↗</a></sub><br>同一段水墨长镜头，不给参考图，上面是 Muse Video 2（30 秒），下面是 Kling 4.5（45 秒）：红伞行人穿过山崖、石桥和瀑布。提示词全文贴在评论里。</td><td width="50%" valign="top"><a href="https://x.com/henrydaubrez/status/2133698122790695369"><img src="https://pbs.twimg.com/amplify_video_thumb/2133698005182373888/img/GZAZVM7LoEhy5dtI?format=webp&amp;name=small" alt="旧电器铺里转一整圈回到原点" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=henrydaubrez-695369&amp;lang=zh">旧电器铺里转一整圈回到原点</a></b><br><sub>Muse Video · @henrydaubrez · 🔖 126</sub><br>作者拿自己项目 Junkyard King 的一场戏测试 Muse Video：只给了点唱机一角、店门外景等两三张参考图，镜头就在堆满旧收音机和电视机的铺子里转一整圈回到起始画面，道具和布局从头到尾没走样。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/voidJan/status/2108198418728595864"><img src="https://pbs.twimg.com/amplify_video_thumb/2108196805137883138/img/EASTDVjoMDJbn0cf?format=webp&amp;name=small" alt="《星月夜》厚涂笔触流动起来" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=voidjan-595864&amp;lang=zh">《星月夜》厚涂笔触流动起来</a></b><br><sub>Muse Video · @voidJan · 🔖 79 · <a href="https://x.com/voidJan/status/2108198418728595864">提示词 ↗</a></sub><br>梵高画风的村路和屋顶在翻涌的蓝色夜空下流动，最后落到《星月夜》原作上并打出作品信息。作者用 Muse 和一段很短的风格提示词生成。</td><td width="50%" valign="top"><a href="https://x.com/andyfeng2016/status/2133435605774389670"><img src="https://pbs.twimg.com/amplify_video_thumb/2133434116909789184/img/QXF8Z4r_aInaYfxO?format=webp&amp;name=small" alt="一滴墨晕开的国风山水与金龙" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=andyfeng2016-389670&amp;lang=zh">一滴墨晕开的国风山水与金龙</a></b><br><sub>Muse Video · @andyfeng2016 · 🔖 12</sub><br>墨色在纸上铺成山河，青花瓷盘上手绘的锦鲤又出现在绸缎绣面间，再到灯会和掠过夜色群山的金龙。作者说只给了 Muse 一句话，30 秒内容连同转场都由它安排。</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://x.com/7998l201/status/2106699139908276470"><img src="https://pbs.twimg.com/amplify_video_thumb/2106698860794138624/img/eL5IyT_V2mJtO2TZ?format=webp&amp;name=small" alt="甩镜穿越雪山、水乡与大漠" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-276470&amp;lang=zh">甩镜穿越雪山、水乡与大漠</a></b><br><sub>Muse Video · @7998l201 · 🔖 1</sub><br>一对古装人物从冰雪世界跑进竹林水乡，再奔向敦煌风的大漠。三段 10 秒的 Muse 视频用甩镜转场拼在一起。</td><td width="50%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/kevin_t_ngo/status/2133594565752021034"><img src="https://pbs.twimg.com/amplify_video_thumb/2133592769004544001/img/iGPW4bUaKbnD7uKi?format=webp&amp;name=small" alt="视频模型打样再做成游戏特效" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=kevin_t_ngo-021034&amp;lang=zh">视频模型打样再做成游戏特效</a></b><br><sub>Muse Video 2 · @kevin_t_ngo · 🔖 2.1k</sub><br>传送环电弧、裂开的熔岩方块、蔓延的藤蔓左右对照：左边是 Muse Video 2 快速打的特效样稿，右边是 Astra 6.3 照着做出的游戏可用版本。</td><td width="50%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/osu7u/status/2134230798459159003"><img src="https://pbs.twimg.com/amplify_video_thumb/2134230770134953984/img/8SpxrqtifrAQBa8N?format=webp&amp;name=small" alt="女生在雪地里踩出一张大笑脸" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=osu7u-159003&amp;lang=zh">女生在雪地里踩出一张大笑脸</a></b><br><sub>Muse Video 2 · @osu7u · 🔖 1.6k</sub><br>手机随手拍的质感：女生在公园雪地里用脚画出一张大笑脸，最后摔得仰面躺倒。点子来自一条 Instagram 短视频，作者用 ChatGPT 生成首帧，再用 Muse Video 2 图生视频。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106735739107258714"><img src="https://pbs.twimg.com/amplify_video_thumb/2106735647520399360/img/lqgcTgvEBj1Yun5w?format=webp&amp;name=small" alt="男友视角：热舞女友一头撞上门框" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-258714&amp;lang=zh">男友视角：热舞女友一头撞上门框</a></b><br><sub>Muse Video · @7998l201 · 🔖 46 · <a href="https://x.com/7998l201/status/2106735739107258714">提示词 ↗</a></sub><br>全程男友第一视角：女生在温馨卧室里热舞，转着转着撞上门框，捂着额头凑近镜头皱眉抱怨。提示词按节拍分段写好，Muse 一镜到底生成了这 10 秒。</td>
</tr>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106643634095624466"><img src="https://pbs.twimg.com/amplify_video_thumb/2106643480743456768/img/tL1O9g1joG9s0g9M?format=webp&amp;name=small" alt="女友跟邻居家金毛争宠吃醋" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-624466&amp;lang=zh">女友跟邻居家金毛争宠吃醋</a></b><br><sub>Muse Video · @7998l201 · 🔖 6 · <a href="https://x.com/7998l201/status/2106643634095624466">提示词 ↗</a></sub><br>男友第一视角：她瞪着金毛、抱住他的胳膊宣示主权，最后笑着把人拉走。Muse 按分段提示词生成这条 10 秒竖屏小剧场，要求手机手持质感，并列出禁忌项。</td><td width="50%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="50%" valign="top"><p align="center"><a href="https://x.com/genel_ai/status/2119356659877191832"><img src="https://pbs.twimg.com/amplify_video_thumb/2119351277583007744/img/ey5Cp_zQbZU08gBK?format=webp&amp;name=small" alt="按平面图预演的办公室走位" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=genel_ai-191832&amp;lang=zh">按平面图预演的办公室走位</a></b><br><sub>Muse Video · @genel_ai · 🔖 354 · <a href="https://x.com/genel_ai/status/2119356662226223529">提示词 ↗</a></sub><br>女子走进忙碌的开放办公室，上方同步播放固定站位的灰色 Blender 预演。作者让 Muse 按平面图搭预演，用预演首尾帧让 Muse Video 生成实拍风画面，抽帧对照平面图纠偏，人物替换用可灵 4.0。</td><td width="50%" valign="top"><p align="center"><a href="https://x.com/7998l201/status/2106730824448217177"><img src="https://pbs.twimg.com/amplify_video_thumb/2106730564250439680/img/iiXB65PXgctJN4qb?format=webp&amp;name=small" alt="古风庭院舞蹈换人复刻" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=7998l201-217177&amp;lang=zh">古风庭院舞蹈换人复刻</a></b><br><sub>Muse Video · @7998l201 · 🔖 5 · <a href="https://x.com/7998l201/status/2106730824448217177">提示词 ↗</a></sub><br>身穿米白纱裙的女子在梅花与白石栏杆间起舞旋转。Muse 用一张人像定长相，服装、场景、动作和机位则照参考视频复刻。</td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
