# 开放授权的官方提示词

[← 返回首页](../../README.zh-CN.md) · [English](../../guide/open-prompts.md) · **简体中文**

模型厂商以开放协议发布的示例提示词，按模型分组，逐条注明来源和协议。[各来源的协议原文](../../licenses/README.md)。

## Muse Video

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

## Gemini Omni

### 黏土定格讲解蛋白质折叠

两行写清主题、材质、限制（不出现手）和准确性要求；笔记本里配了高思考级别。

```text
    claymation explainer of protein folding, everything is made out of clay,
    no hands, stop motion, accurate
```

<details><summary>中文译文</summary>

```text
用黏土动画讲解蛋白质折叠，所有东西都用黏土做成，不出现手，定格动画，内容准确
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_claymation_protein.mp4)</sub>

### 用 26 件奇特物品演示字母表

结构化需求：每个字母一件物品、配下三分之一字幕条、按帧控制节奏，并指定配乐。

```text
    The video shows items of the alphabet. An unusual item starting with each
    letter is shown sitting on a table (like a Capybara for C, disco globe for D
    and Lava Lamp for L). Show 3 to 5 letters at the same time, then move to the
    next group. All 26 letters must be represented by 26 items with matching lower
    thirds displaying the letter. Rapid fire, roughly 9 frames per item at 24FPS.
    Accompanied by calm smooth music.
```

<details><summary>中文译文</summary>

```text
视频展示字母表主题的物品。每个字母对应一件不寻常的物品，摆在桌上（比如 C 是水豚（Capybara）、D 是迪斯科球（disco globe）、L 是熔岩灯（Lava Lamp））。每次同时展示 3 到 5 个字母，然后换下一组。26 个字母必须用 26 件物品全部呈现，并配有显示该字母的对应下三分之一字幕条。快节奏切换，24FPS 下每件物品约 9 帧。配以舒缓流畅的音乐。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_alphabet_stop_motion.mp4)</sub>

### 雪中女子撑开黄色雨伞

用方括号时间码把一个手持长镜头分成两个节拍。

```text
[0-3s] A continuous handheld shot of a woman in a red coat standing still on a snowy city sidewalk looking forward. [3-6s] She slowly opens a bright yellow umbrella as soft snowflakes fall around her.
```

<details><summary>中文译文</summary>

```text
[0-3s] 连续的手持镜头：一位穿红色外套的女子静静站在积雪的城市人行道上，目视前方。[3-6s] 她缓缓撑开一把亮黄色的伞，柔软的雪花在她身边飘落。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_woman_walking_timing.mp4)</sub>

### 赛博朋克街角的竖屏霓虹雨

先写地点、光、倒影和飞行器，最后点明镜头类型；9:16 画幅同时在 API 调用里设置。

```text
    A futuristic cyberpunk street corner at night with glowing neon rain, reflections on
    wet pavement, and flying vehicles passing overhead. Cinematic vertical establishing shot.
```

<details><summary>中文译文</summary>

```text
夜晚一处未来感十足的赛博朋克街角，霓虹雨闪着光，湿漉路面上映着倒影，飞行器从头顶掠过。电影感的竖屏定场镜头。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_cyberpunk_street_portrait.mp4)</sub>

### 营火旁的巫师帽小狗与护目镜猫头鹰

用自然语言按顺序指派四张参考图（两个角色、两件配饰），不需要特殊标签。

```text
    In a single unbroken scene around a twilight campfire in a forest, use the provided
    images as character and wardrobe references: the golden retriever puppy from the first
    reference image is wearing the starry blue wizard hat from the second reference image,
    and the brown owl from the third reference image is wearing the brass steampunk goggles
    from the fourth reference image. Both characters sit happily together as embers float
    into the evening sky. Do not use the reference images as literal starting frames.
```

<details><summary>中文译文</summary>

```text
在黄昏森林营火旁的一个不间断场景中，把所给图片用作角色和服装参考：第一张参考图里的金毛幼犬戴着第二张参考图里带星星的蓝色巫师帽，第三张参考图里的棕色猫头鹰戴着第四张参考图里的黄铜蒸汽朋克护目镜。两个角色开心地坐在一起，火星飘向夜空。不要把参考图直接用作起始帧。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 把参考图变成书房墙上的画

参考图生视频：把参考图当作新房间墙上的一幅画，并说明它不是首帧。

```text
A continuous handheld shot moving slowly through a cozy Victorian study with warm fireplace lighting. Hanging framed on the wooden wall is a painting depicting the exact scene from the reference image. Do not use the reference image as the literal starting frame.
```

<details><summary>中文译文</summary>

```text
一个连续的手持镜头缓缓穿过一间温馨的维多利亚风格书房，壁炉光线温暖。木墙上挂着一幅装框的画，画的正是参考图中的场景。不要把参考图直接用作起始帧。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 洞穴内的循环光影过渡

把同一张图同时作为首帧和尾帧传入，让光影变化可以循环。

```text
Use the first image as the starting frame and the second image as the ending frame for a smooth continuous looping light transition inside the cavern.
```

<details><summary>中文译文</summary>

```text
把第一张图片用作起始帧，第二张图片用作结束帧，在洞穴内做一段流畅连续、可循环的光影过渡。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 跑车减速，旅人在路边挥手

续写上一段视频，用参考图引入新角色，同时重申沿用完全相同的机位。

```text
[0-10s] The single continuous tracking shot continues unbroken from the exact same camera perspective behind the car. The silver sports car gently slows down near the shoulder of the road as the traveler from the reference image with her yellow backpack comes into view by the railing and waves cheerfully.
```

<details><summary>中文译文</summary>

```text
[0-10s] 同一个连续的跟拍镜头从车后方完全相同的机位不间断地延续。银色跑车在靠近路肩处缓缓减速，这时参考图中那位背着黄色背包的女旅人出现在护栏旁，开心地挥手。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 把车改成金属蓝

对话式编辑：只说要改的那一点，并要求其余保持不变。

```text
Change the car color to metallic blue. Keep everything else the same.
```

<details><summary>中文译文</summary>

```text
把车的颜色改成金属蓝。其他一切保持不变。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。</sub>

### 每碰一次镜子就换画风

第二轮编辑按画面里的动作触发，而不是按时间码；第一段视频让她在 0:05、0:07、0:08、0:09 触碰镜子。

```text
The style of the video changes every time the person touches the mirror
```

<details><summary>中文译文</summary>

```text
每当这个人触碰镜子，视频的风格就改变一次
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_mirror_reflection_turn2.mp4)</sub>

### 像素机器人举起灯笼

对生成的像素风静帧做图生视频：只要求动作和飘动的晶尘。

```text
Animate the robot raising its lantern high as shimmering crystal dust swirls gently around the cavern.
```

<details><summary>中文译文</summary>

```text
让机器人高高举起灯笼，闪着微光的晶尘在洞穴中轻轻旋舞。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_robot_raising_lantern.mp4)</sub>

### 无人声无字幕的静谧营火

把不要的人声和画面文字直接写成 No 开头的否定句放进提示词。

```text
A peaceful campfire glowing softly in a misty forest at dusk. No dialogue or voiceover. No text overlay on screen.
```

<details><summary>中文译文</summary>

```text
暮色中薄雾笼罩的森林里，一堆营火静静散发着柔和的光。不要对白或旁白。画面上不要叠加任何文字。
```

</details>

<sub>[Gemini Cookbook Omni quickstart](https://github.com/google-gemini/cookbook/blob/4236ed1d47fba0f47971193eeaf76c24cf31543e/quickstarts/Get_started_Omni.ipynb) · [Apache-2.0](https://github.com/google-gemini/cookbook/blob/main/LICENSE) · 版权归 2026 Google LLC；提示词从笔记本代码单元中原样摘录（保留代码缩进，仅去掉首尾空行；代码里分行写的字符串已拼接），另附中文翻译。 · [▶ 官方样片](https://storage.googleapis.com/generativeai-downloads/videos/omni_campfire_misty_forest.mp4)</sub>

## Veo

### 花园小矮人唱流行歌

最短的文生视频写法：一句话交代谁、发出什么声音、在哪儿（笔记本里用 16:9、6 秒、开启音频生成）。

```text
a garden gnome singing a pop song in a whimsical outdoor garden
```

<details><summary>中文译文</summary>

```text
一个花园小矮人在充满童趣的户外花园里唱流行歌
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 陶轮上做碗时的一句赞叹

在 remarks 后用冒号写出台词，让动作镜头里带上一句人声；用 Veo 3.1 Fast 生成 9:16 带音频的视频。

```text
sculpting a bowl on a pottery wheel while the person sculpting remarks: wow, I love this one
```

<details><summary>中文译文</summary>

```text
在陶轮上塑一只碗，塑碗的人一边说：哇，这个我太喜欢了
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 白色转椅旋转中变成紫色

把变色绑在一次 360 度旋转上，变化有清楚的起点、过程和终点（Veo 3.1 Lite）。

```text
A sleek, modern white swivel chair begins to rotate smoothly in a full 360-degree circle. As it spins, a vibrant purple glow gradually washes over the fabric, transitioning the chair from pure white to a deep royal purple by the time it completes its rotation.
```

<details><summary>中文译文</summary>

```text
一把造型流畅、现代的白色转椅开始平稳地旋转整整 360 度。旋转过程中，鲜亮的紫色光晕逐渐漫过布面，到转完一圈时，椅子已从纯白变成浓郁的皇家紫。
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 花田拉远配俏皮音乐

图生视频：静帧已经给了场景，提示词只要求运镜和音乐。

```text
zoom out of the flower field, play whimsical music
```

<details><summary>中文译文</summary>

```text
从花田拉远镜头，播放俏皮的音乐
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_video_generation.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 一杯牛奶放到饼干盘旁

首尾帧控制：只有饼干和饼干加牛奶两张图作为两端，文字只描述中间发生的动作。

```text
a hand reaches in and places a glass of milk next to the plate of cookies
```

<details><summary>中文译文</summary>

```text
一只手伸进画面，把一杯牛奶放在装饼干的盘子旁边
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 花栗鼠爬下树坐到兔子身边

在两张森林画面之间插帧：写清角色、移动路径和最终位置。

```text
the chipmunk climbs down the tree to sit next to the rabbit
```

<details><summary>中文译文</summary>

```text
花栗鼠爬下树，坐到兔子旁边
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 蝴蝶飞来停在花上

视频续写：只描述现有片段接下来发生什么（给一段红花视频续 7 秒）。

```text
a butterfly flies in and lands on the flower
```

<details><summary>中文译文</summary>

```text
一只蝴蝶飞进画面，落在花上
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_advanced_controls.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 两人边喝咖啡边聊天

用两张人物参考图保持两人形象一致，文字补上场景、动作和聊天话题。

```text
a woman and a man drinking a cup of coffee in a cafe, chatting about the new restaurant around the block
```

<details><summary>中文译文</summary>

```text
一位女士和一位男士在咖啡馆里喝咖啡，聊着附近新开的那家餐厅
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 柯基跳上沙发看书

只用一张场景参考图锁定客厅，文字引入新角色和一连串动作。

```text
a Corgi walks around in a living room, then jumps on the couch and starts reading a book on the coffee table
```

<details><summary>中文译文</summary>

```text
一只柯基犬在客厅里走来走去，然后跳上沙发，开始看茶几上的一本书
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 把插花花瓶放上餐桌

用商品参考图让花瓶在被人端进来、放下的过程中保持一致。

```text
a person walks in carrying a vase full of flowers and places the vase on a kitchen table
```

<details><summary>中文译文</summary>

```text
一个人捧着插满鲜花的花瓶走进来，把花瓶放在厨房的餐桌上
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 女子推着蓝色行李箱穿过花田

把场景、商品、人物三类参考图合在一起，再用景别把它们框进同一画面。

```text
a wide shot of a woman wheeling a blue suitcase through a flower field
```

<details><summary>中文译文</summary>

```text
全景镜头：一位女士拖着蓝色行李箱穿过花田
```

</details>

<sub>[Google Cloud Veo notebooks](https://github.com/GoogleCloudPlatform/generative-ai/blob/8441a8ea38f0ea78ad185f2845ed6a38b6689ff2/vision/getting-started/veo3_reference_to_video.ipynb) · [Apache-2.0](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/LICENSE) · 版权归 Google LLC；提示词从笔记本代码单元中原样摘录（仅去掉首尾空行），另附中文翻译。</sub>

### 带机械猫头鹰的萨满肖像

高密度主体描写：皮肤、服装、道具和随身伙伴一起把角色定得非常具体。

```text
"A hyper-realistic, cinematic portrait of a wise, androgynous shaman of
indeterminate age. Their weathered skin is etched with intricate, bioluminescent
circuit-like tattoos that pulse with a soft, cyan light. They are draped in
ceremonial robes woven from dark moss and shimmering, metallic fiber-optic
threads. In one hand, they hold a gnarled wooden staff entwined with glowing
energy conduits and topped with a floating, crystalline artifact. Perched on
their shoulder is a small, mechanical owl with holographic wings and camera-lens
eyes that blink with a soft, red light. Their expression is serene and ancient,
eyes holding a deep, knowing look"
```

<details><summary>中文译文</summary>

```text
“一幅超写实、电影感的肖像：一位年龄难辨、雌雄莫辨的智慧萨满。饱经风霜的皮肤上蚀刻着繁复的、生物发光的电路状纹身，随柔和的青色光芒脉动。身披用深色苔藓和闪着微光的金属光纤丝线织成的仪式长袍。一只手握着一根盘结的木杖，杖身缠绕着发光的能量导管，顶端悬浮着一件水晶圣物。肩头栖着一只小巧的机械猫头鹰，长着全息翅膀，镜头般的眼睛闪着柔和的红光。神情宁静而古老，眼中是深邃、了然的目光”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#subject) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 戴手套的手取出藏在书脊里的芯片

按顺序写动作和情绪转折：小心切开、取出芯片，再由画外一声吱呀把平静变成警觉。

```text
"A gloved hand carefully slices open the spine of an ancient, leather-bound book
with a scalpel. The hand then delicately extracts a tiny, metallic data chip
hidden within the binding. The character's eyes, previously focused and calm,
widen in a flash of alarm as a floorboard creaks off-screen. They quickly palm
the chip, their head snapping up to scan the dimly lit room, their body tense
and listening for any other sound"
```

<details><summary>中文译文</summary>

```text
“一只戴着手套的手用手术刀小心地划开一本古老皮面书的书脊，随后轻巧地取出藏在装订里的一枚微小的金属数据芯片。角色原本专注而平静的双眼，在画面外地板吱呀一响时骤然睁大，闪过惊觉。他们迅速把芯片攥进手心，猛地抬头扫视昏暗的房间，身体紧绷，侧耳听着任何别的动静”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#action) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 巨型发光蘑菇的雨夜街道

一个场景搭出世界观：地点、光源、倒影，以及仅有的几种声音。

```text
"The scene is a rain-slicked, crumbling street in a forgotten city, shrouded in
perpetual twilight. Giant, bioluminescent mushrooms have sprouted from the
cracked asphalt, casting an eerie, pulsating green and purple glow onto the
decaying facades of skeletal skyscrapers. A gentle, constant rain creates
shimmering reflections in the puddles below, and the only sounds are the soft
patter of rain and a low, otherworldly hum from the glowing fungi"
```

<details><summary>中文译文</summary>

```text
“场景是一座被遗忘之城里被雨水浸得发亮、残破崩塌的街道，笼罩在永无止境的暮色中。巨大的发光蘑菇从开裂的沥青中冒出，在骨架般摩天楼的破败外墙上投下诡异、脉动的绿紫色光芒。绵绵细雨在下方的水洼里映出粼粼倒影，唯一的声音是轻柔的雨声，和发光菌群发出的低沉、异世界般的嗡鸣”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#scene-or-context) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 俯瞰树篱迷宫

开头先点明机位，再加一个跳色细节（红外套），让视线有落点。

```text
"A bird's-eye view of a vast, intricate maze made of high green hedges. A lone
figure in a red coat is visible, moving through the labyrinthine paths below"
```

<details><summary>中文译文</summary>

```text
“鸟瞰一座由高大绿篱组成的巨大而复杂的迷宫。一个身穿红色外套的孤独身影清晰可见，正沿着下方迷宫般的小径移动”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-angles) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 缓慢推近古老罗盘

把变焦从起始构图写到结束构图，运镜就有明确的终点。

```text
"A slow, dramatic zoom in on a mysterious, ancient compass lying on a dusty map.
The camera starts wide, showing the map and a flickering candle, then smoothly
zooms in until the intricate, glowing symbols on the compass face fill the
entire frame"
```

<details><summary>中文译文</summary>

```text
“缓慢而富有戏剧性地推近一只躺在落满灰尘的地图上的神秘古老罗盘。镜头起初是全景，展现地图和一支摇曳的蜡烛，然后平稳推近，直到罗盘表面繁复发光的符号填满整个画面”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#camera-movements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 从弹壳移焦到目击者

移焦写法：点明前景物体、后景人物，以及焦点转移的方向。

```text
"A medium shot of a detective's hand in the foreground, holding a single, spent
bullet casing. The camera then performs a slow rack focus, shifting from the
casing to reveal the anxious face of a witness in the background, now in sharp
focus"
```

<details><summary>中文译文</summary>

```text
“中景：前景中一位侦探的手，捏着一枚用过的弹壳。随后镜头缓慢移焦，焦点从弹壳转向背景中一位目击者焦虑的脸，使其清晰入焦”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#lens-and-optical-effects) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 城市天际线日夜延时

先声明机位固定，再列出随时间变化的东西：太阳、影子、城市灯火和车流。

```text
"A time-lapse of a bustling city skyline as day transitions to night. The camera
is static. Watch as the sun sets, casting long shadows, and the city lights
begin to twinkle on, with streaks of car headlights moving along the streets
below"
```

<details><summary>中文译文</summary>

```text
“繁忙城市天际线从白昼过渡到黑夜的延时摄影。镜头固定不动。看着太阳落下、投下长长的影子，城市灯火开始点点亮起，下方街道上车灯拉出一道道光带”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#temporal-elements) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 侦探审问冒汗的线人

两个角色的台词都写在冒号后，再点名仅有的环境声来营造紧张感。

```text
"A medium shot in a dimly lit interrogation room. The seasoned detective says:
Your story has holes. The nervous informant, sweating under a single bare bulb,
replies: I'm telling you everything I know. The only other sounds are the slow,
rhythmic ticking of a wall clock and the faint sound of rain against the window"
```

<details><summary>中文译文</summary>

```text
“昏暗审讯室里的中景。经验丰富的侦探说：你的说法漏洞百出。紧张的线人在一盏光秃秃的灯泡下直冒汗，答道：我知道的全告诉你了。除此之外，只有墙上时钟缓慢而有节奏的滴答声，和雨打在窗上的微弱声响”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#audio) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 原地跳切换装

跳切效果：写清哪些保持不变（背景、构图、光线），哪些每次切换都变。

```text
"A person sitting in the same position but wearing different outfits, with sharp
jump cuts between each outfit change. The background should stay static and the
person should reappear instantly in the new outfit, creating a fast-paced,
rhythmic jump cut effect. The lighting and framing should remain consistent to
emphasize the sudden changes"
```

<details><summary>中文译文</summary>

```text
“一个人坐在同一个位置，却穿着不同的服装，每次换装之间用利落的跳切。背景应保持静止，人物应瞬间换上新装重新出现，营造快节奏、有韵律的跳切效果。打光和构图应保持一致，以突出这些突然的变化”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#cinematic-terms) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 强风中的风格化橡树

配上负向提示词 urban background, man-made structures, dark, stormy, or threatening atmosphere：直接列出不想要的东西，不要写 no 或 don't。

```text
Generate a short, stylized animation of a large, solitary oak tree with leaves blowing vigorously in a strong wind. The tree should have a slightly exaggerated, whimsical form, with dynamic, flowing branches. The leaves should display a variety of autumn colors, swirling and dancing in the wind. The animation should feature a gentle, atmospheric soundtrack and use a warm, inviting color palette.
```

<details><summary>中文译文</summary>

```text
生成一段简短的风格化动画：一棵高大孤立的橡树，树叶在强风中剧烈翻飞。树形应略带夸张、童趣，枝条灵动飘逸。树叶应呈现丰富的秋色，在风中旋转起舞。动画应配以轻柔、有氛围感的配乐，采用温暖宜人的色调。
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide#negative-prompts) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 历史学者在巴黎档案馆寻找线索

可复用的角色与声音描述：原样粘贴进每个场景提示词并使用同一个 seed（三场中的第 1 场）。

```text
"A medium shot, with the camera slowly dollying forward in a dimly lit, grand
Parisian archive. Dust motes dance in a single beam of light from a high window.
Clara, a historian in her early 30s, with observant, dark brown
eyes that hold a quiet intensity. She has chin-length, black hair styled in a
classic bob. She is dressed in a sophisticated, dark navy-blue
wool coat, with a silk scarf patterned with subtle gold and cream designs tied
around her neck. She stands before a large, ancient wooden table, carefully
turning the fragile, yellowed page of a massive, leather-bound book. Her
expression is one of deep concentration. In a voice that is crisp
and clear, with a thoughtful, analytical tone and a standard American
accent, Clara says: It has to be here"
```

<details><summary>中文译文</summary>

```text
“中景，镜头缓缓向前推进，身处一间光线昏暗、宏伟的巴黎档案馆。尘埃在高窗透下的一束光中飞舞。克拉拉，一位三十出头的历史学者，一双观察敏锐的深棕色眼睛带着沉静的力度。她留着下巴长度的黑发，剪成经典波波头。她穿着考究的深藏青色羊毛大衣，颈间系着一条带有淡雅金色与米色花纹的丝巾。她站在一张巨大的古老木桌前，小心地翻动一本厚重皮面书脆弱泛黄的书页。她的神情全神贯注。她用清脆清晰、带着思索与分析口吻的标准美式口音说道：它一定就在这里”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#achieve-character-and-voice-consistency) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

### 无人机式升起展现辽阔风景

图生视频：首帧图（向日葵田前的蓝色皮卡）已经定好主体和风格，提示词只写运镜。

```text
"A sweeping drone-like aerial view starting from ground level and rising to
reveal the entire landscape in epic proportions"
```

<details><summary>中文译文</summary>

```text
“一段扫掠式的无人机视角航拍，从地面高度起步，不断升起，以史诗般的尺度展现整片风景”
```

</details>

<sub>[Google Cloud video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/best-practice#direct-camera-movement) · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) · 版权归 Google（Google Cloud 文档）；提示词从页面的代码块和表格中原样摘录（保留文档里的引号），另附中文翻译。Google 对页面正文采用 CC BY 4.0、对代码示例采用 Apache 2.0，这里多数提示词放在代码块里。</sub>

## 万相

### 怒海里挣扎的小帆船

先立一个主体，再堆风暴细节，最后指定推镜头和近景收尾。

```text
狂风巨浪的大海，镜头缓缓推进，一艘渺小的帆船在汹涌的波涛中挣扎漂荡。海面上白沫翻滚，帆船时隐时现，仿佛随时可能被巨浪吞噬。天空乌云密布，雷声轰鸣，海鸥在空中盘旋尖叫。帆船上的人们紧紧抓住缆绳，努力保持平衡。画面风格写实，充满紧张和动感。近景特写，强调风浪的冲击力和帆船的摇晃
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L6) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/txt2vid/out_video.mp4)</sub>

### 从首帧续拍：越野车上的电台通联

先描述首帧里已有的人和蒙尘的车，再让镜头推到面部特写。

```text
纪实摄影风格，前景是一位中国越野爱好者坐在越野车上，手持车载电台正在进行通联。他五官清晰，表情专注，眼神坚定地望向前方。越野车停在户外，车身略显脏污，显示出经历过的艰难路况。镜头从车外缓缓拉近，最后定格在人物的面部特写上，展现出他的坚定与热情。中景到近景，动态镜头运镜。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_pipeline.sh#L3) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/firstframe/out_video.mp4)</sub>

### 金凤凰掠过霓虹城市

局部重绘：先把新加的凤凰写细，再写下面城市和人群的反应。

```text
一只巨大的金色凤凰从繁华的城市上空展翅飞过，羽毛如火焰般璀璨，闪烁着温暖的光辉，翅膀雄伟地展开。凤凰高昂着头，目光炯炯，轻轻扇动翅膀，散发出淡淡的光芒。下方是熙熙攘攘的市中心，人群惊叹，车水马龙，红蓝两色的霓虹灯在夜空下闪烁。镜头俯视城市街道，捕捉这一壮丽的景象，营造出既神秘又辉煌的氛围。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L12) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/inpainting/out_video.mp4)</sub>

### 西安城墙化作数据流重组长安城

画面外扩里串起变化：定风格、无人机俯瞰、穿门触发，再从大远景推到特写。

```text
赛博朋克风格，无人机俯瞰视角下的现代西安城墙，镜头穿过永宁门时泛起金色涟漪，城墙砖块化作数据流重组为唐代长安城。周围的街道上流动的人群和飞驰的机械交通工具交织在一起，现代与古代的交融，城墙上的灯光闪烁，形成时空隧道的效果。全息投影技术展现历史变迁，粒子重组特效细腻逼真。大远景逐渐过渡到特写，聚焦于城门特效。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L15) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/outpainting/out_video.mp4)</sub>

### 小番茄落进牛奶的慢镜头

用慢镜头、红白反差、干净背景和垂直俯拍锁住一个瞬间。

```text
纪实摄影风格，一颗鲜红的小番茄缓缓落入盛着牛奶的玻璃杯中，溅起晶莹的水花。画面以慢镜头捕捉这一瞬间，水花在空中绽放，形成美丽的弧线。玻璃杯中的牛奶纯白，番茄的鲜红与之形成鲜明对比。背景简洁，突出主体。近景特写，垂直俯视视角，展现细节之美。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L21) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/flow/out_video.mp4)</sub>

### 给灰度视频上色：秋叶前的长发女孩

给灰度视频上色时，把每样东西的颜色都写出来，从黄裙子到红叶。

```text
镜头缓缓向右平移，身穿淡黄色坎肩长裙的长发女孩面对镜头露出灿烂的漏齿微笑。她的长发随风轻扬，眼神明亮而充满活力。背景是秋天红色和黄色的树叶，阳光透过树叶的缝隙洒下斑驳光影，营造出温馨自然的氛围。画面风格清新自然，仿佛夏日午后的一抹清凉。中景人像，强调自然光效和细腻的皮肤质感。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L24) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/gray/out_video.mp4)</sub>

### 椰树下的家庭庆祝派对

动作由姿态视频控制，文字只写有哪些人、各年龄段在干什么和光线。

```text
在一个热带的庆祝派对上，一家人围坐在椰子树下的长桌旁。桌上摆满了异国风味的美食。长辈们愉悦地交谈，年轻人兴奋地举杯碰撞，孩子们在沙滩上欢乐奔跑。背景中是湛蓝的海洋和明亮的阳光，营造出轻松的气氛。镜头以动态中景捕捉每个开心的瞬间，温暖的阳光映照着他们幸福的面庞。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L27) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/pose/out_video.mp4)</sub>

### 成鸟回巢喂雏鸟

按先后顺序讲动作、机位固定，适合用方框轨迹控制的场景。

```text
视频展示了一只成鸟在树枝上的巢中喂养它的幼鸟。成鸟在喂食的过程中，幼鸟张开嘴巴等待食物。随后，成鸟飞走，幼鸟继续等待。成鸟再次飞回，带回食物喂养幼鸟。整个视频的拍摄角度固定，聚焦于巢穴和鸟类的互动，背景是模糊的绿色植被，强调了鸟类的自然行为和生态环境。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L33) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/layout/out_video.mp4)</sub>

### 宫殿里挥手的银发精灵老人

有人脸参考图时，文字重申关键外貌，再补场景和环绕运镜。

```text
视频展示了一位长着尖耳朵的老人，他有一头银白色的长发和小胡子，穿着一件色彩斑斓的长袍，内搭金色衬衫，散发出神秘与智慧的气息。背景为一个华丽宫殿的内部，金碧辉煌。灯光明亮，照亮他脸上的神采奕奕。摄像机旋转动态拍摄，捕捉老人轻松挥手的动作。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L36) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/face/out_video.mp4)</sub>

### 换上草原骑马的淡紫长发骑手

写明服装、建模画风和固定机位，让换进来的角色融进原画面。

```text
视频展示了一个人在宽阔的草原上骑马。他有淡紫色长发，穿着传统服饰白上衣黑裤子，动画建模画风，看起来像是在进行某种户外活动或者是在进行某种表演。背景是壮观的山脉云的天空，给人一种宁静而广阔的感觉。整个视频的拍摄角度是固定的，重点展示了骑手和他的马。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L45) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。</sub>

### 油画女士戴上红心墨镜

一个清楚的小动作加一件新道具，保持古典油画风和固定机位。

```text
古典油画风格，背景是一条河边，画面中央一位成熟优雅的女人，穿着长裙坐在椅子上。她双手从怀里取出打开的红色心形墨镜戴上。固定机位。
```

<sub>[VACE repository (all-in-one video editing for Wan)](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/run_vace_wan.sh#L48) · [Apache-2.0](https://github.com/ali-vilab/VACE/blob/48eb44f1c4be87cc65a98bff985a26976841e9f3/LICENSE.txt) · 提示词原样取自示例命令；用到版权角色的两条没收录。© VACE 作者（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/ali-vilab/VACE-Benchmark/resolve/c70300e817d21c9fdb6bccddecadf8d57e02a0f3/assets/examples/expand_anything/out_video.mp4)</sub>

### 小蓝鸟起飞（首尾帧）

首尾两帧已经给定，文字只写中间怎么飞和仰拍机位。

```text
CG animation style, a small blue bird takes off from the ground, flapping its wings. The bird’s feathers are delicate, with a unique pattern on its chest. The background shows a blue sky with white clouds under bright sunshine. The camera follows the bird upward, capturing its flight and the vastness of the sky from a close-up, low-angle perspective.
```

<details><summary>中文译文</summary>

```text
CG 动画风格，一只蓝色小鸟从地面起飞，扇动翅膀。小鸟羽毛细腻，胸前有独特花纹。背景是蓝天白云，阳光明媚。镜头跟着小鸟向上移动，用近景仰视角拍下它的飞翔和天空的辽阔。
```

</details>

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L433) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/d37c589f-4b0f-4aef-bbf8-be854bee78b2)</sub>

### 穿红春服的女孩和卡通蛇过年

多张参考图时，把两个主体串进同一个动作，再加节日布置和光线。

```text
在一个欢乐而充满节日气氛的场景中，穿着鲜艳红色春服的小女孩正与她的可爱卡通蛇嬉戏。她的春服上绣着金色吉祥图案，散发着喜庆的气息，脸上洋溢着灿烂的笑容。蛇身呈现出亮眼的绿色，形状圆润，宽大的眼睛让它显得既友善又幽默。小女孩欢快地用手轻轻抚摸着蛇的头部，共同享受着这温馨的时刻。周围五彩斑斓的灯笼和彩带装饰着环境，阳光透过洒在她们身上，营造出一个充满友爱与幸福的新年氛围。
```

<sub>[Wan 2.1 repository](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/README.md?plain=1#L518) · [Apache-2.0](https://github.com/Wan-Video/Wan2.1/blob/9737cba9c1c3c4d04b33fcad41c111989865d315/LICENSE.txt) · 提示词原样取自 README 里的命令；和 Wan 2.2 重复的示例不再收录。© Wan 团队（阿里巴巴），Apache-2.0。</sub>

### 聚光灯下的拳击猫

一句话交代主体、穿着、动作和灯光，就够跑一次文生视频。

```text
Two anthropomorphic cats in comfy boxing gear and bright gloves fight intensely on a spotlighted stage.
```

<details><summary>中文译文</summary>

```text
两只拟人化的猫穿着舒适的拳击装备、戴着亮色拳套，在打着聚光灯的舞台上激烈对打。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L147) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。 · [▶ 官方样片](https://github.com/user-attachments/assets/3fe3b273-2702-4297-855d-c040aebbc385)</sub>

### 冲浪板上戴墨镜的猫

图生视频写法：开头先定风格，再依次写主体、背景、姿态和景别。

```text
Summer beach vacation style, a white cat wearing sunglasses sits on a surfboard. The fluffy-furred feline gazes directly at the camera with a relaxed expression. Blurred beach scenery forms the background featuring crystal-clear waters, distant green hills, and a blue sky dotted with white clouds. The cat assumes a naturally relaxed posture, as if savoring the sea breeze and warm sunlight. A close-up shot highlights the feline's intricate details and the refreshing atmosphere of the seaside.
```

<details><summary>中文译文</summary>

```text
夏日海滩度假风格，一只戴墨镜的白猫坐在冲浪板上。毛茸茸的猫咪直视镜头，神情放松。模糊的海滩景色构成背景：清澈见底的海水、远处的青山，以及点缀着白云的蓝天。猫咪姿态自然放松，仿佛在享受海风和暖阳。近景特写突出猫咪的细节和海边清爽的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L198) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。 · [▶ 官方样片](https://github.com/user-attachments/assets/0c9b1e36-6f3a-440b-8cb6-092a810c3136)</sub>

### 姿态视频和音频驱动的唱歌

有参考图、姿态视频和音频一起驱动时，提示词只需点出动作。

```text
a person is singing
```

<details><summary>中文译文</summary>

```text
一个人在唱歌
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/README.md?plain=1#L282) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 高草地里的小女孩和两头小毛驴

Wan 的电影感写法：先排光线、景别、构图标签，再写具体画面。

```text
Edge lighting, medium close-up shot, daylight, left-heavy composition. A young girl around 11-12 years old sits in a field of tall grass, with two fluffy small donkeys standing behind her. She wears a simple floral dress with hair in twin braids, smiling innocently while cross-legged and gently touching wild flowers beside her. The sturdy donkeys have perked ears, curiously gazing toward the camera. Sunlight bathes the field, creating a warm natural atmosphere.
```

<details><summary>中文译文</summary>

```text
边缘光，中近景，日光，左侧重构图。一个约 11、12 岁的小女孩坐在高草丛生的田野里，身后站着两头毛茸茸的小毛驴。她穿着简单的碎花裙子，头发扎成两条麻花辫，盘腿坐着，天真地笑着，轻轻抚摸身边的野花。健壮的小毛驴竖着耳朵，好奇地望向镜头。阳光洒满田野，营造出温暖自然的氛围。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L54) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 俯拍暗水中仰面漂浮的女子

中文标签开头（时间、光源、角度、镜头、色调），再用下摇镜头带出转头动作。

```text
黎明，顶光，俯视角度拍摄，日光，长焦，中心构图，近景，高角度拍摄，荧光，柔光，冷色调，在昏暗的环境中，一个外国白人女子在水中仰面漂浮。俯拍近景镜头中，她有着棕色的短发，脸上有几颗雀斑。随着镜头下摇，她转过头来，面向右侧，水面上泛起一圈涟漪。虚化的背景一片漆黑，只有微弱的光线照亮了女子的脸庞和水面的一部分区域，水面呈现蓝色。女子穿着一件蓝色的吊带，肩膀裸露在外。
```

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L26) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 烛光桌前说话的女子

过肩火光人像：把手、嘴和道具逐一写出来，动作才有落点。

```text
Right-heavy composition, warm colors, night time, firelight, over-the-shoulder angle. An eye-level close-up of a foreign woman indoors wearing brown clothes with colorful necklace and pink hat. She sits on a charcoal-gray chair, hands on black table, eyes looking left of camera while mouth moves and left hand gestures up/down. White candles with yellow flames sit on the table. Background shows black walls, with blurred black mesh shelf nearby and black crate containing dark items in front.
```

<details><summary>中文译文</summary>

```text
右侧重构图，暖色调，夜晚，火光，过肩角度。室内一位外国女子的平视特写，她穿棕色衣服，戴彩色项链和粉色帽子。她坐在深灰色椅子上，双手放在黑色桌子上，眼睛看向镜头左侧，嘴巴在动，左手上下比划。桌上放着几支燃着黄色火焰的白蜡烛。背景是黑色墙壁，附近是虚化的黑色网状架子，前面是装着深色物品的黑色箱子。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L56) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 两个男人争抢蓝色物件

图生视频的调度写法：每一次运镜都对应人物的一个动作变化。

```text
The camera captures two men fighting. They start lying on the ground, then the camera moves upward as they stand up. The camera shifts left, showing the man on the left holding a blue object while the man on the right tries to grab it, resulting in a fierce back-and-forth struggle.
```

<details><summary>中文译文</summary>

```text
镜头拍摄两个男人打斗。他们一开始躺在地上，随后镜头向上移动，拍他们站起来。镜头向左移，左边的男人拿着一个蓝色的东西，右边的男人试图去抢，两人激烈地来回争夺。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L90) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 后拉露出楼梯上的两个男人

图生视频短句套路：一个运镜、一个动作，再点明谁在左谁在右。

```text
The camera pulls back to show two foreign men walking up the stairs. The man on the left supports the man on the right with his right hand.
```

<details><summary>中文译文</summary>

```text
镜头后拉，露出两个正在上楼梯的外国男人。左边的男人用右手搀扶着右边的男人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L95) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 说话男子的表情变化

让人像开口说话时，按顺序写表情变化，不用描述长相。

```text
A man talks, his expression shifting from smiling to closing his eyes, reopening them, and finally smiling with closed eyes. His gestures are lively, making various hand motions while speaking.
```

<details><summary>中文译文</summary>

```text
一个男人在说话，表情从微笑变成闭眼，又睁开眼睛，最后闭着眼微笑。他手势活跃，说话时做出各种手部动作。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L97) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 用尺子在纸上画线的手

教学类特写：点名工具、用哪只手、画什么线，动作才不会飘。

```text
A close-up of someone measuring with a ruler and pen, drawing a straight line on paper with a black marker in their right hand.
```

<details><summary>中文译文</summary>

```text
特写：有人用尺子和笔测量，右手用黑色记号笔在纸上画出一条直线。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L98) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 驶过木板的模型车

只交代移动方向和经过的地面即可，画面质感由首帧图提供。

```text
A model car moves on a wooden board, traveling from right to left across grass and wooden structures.
```

<details><summary>中文译文</summary>

```text
一辆模型车在木板上移动，从右向左驶过草地和木制结构。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L99) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

### 左移后推近防波堤上的人

一句话串起两个运镜，完全不写静态场景。

```text
The camera moves left, then pushes forward to capture a person sitting on a breakwater.
```

<details><summary>中文译文</summary>

```text
镜头左移，然后向前推进，拍到一个坐在防波堤上的人。
```

</details>

<sub>[Wan 2.2 repository](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/wan/utils/system_prompt.py#L100) · [Apache-2.0](https://github.com/Wan-Video/Wan2.2/blob/1ea34ff48f87168174e12956e200b1d908b1c5ff/LICENSE.txt) · 提示词原样复制。001-003 来自 README；004-012 是 wan/utils/system_prompt.py 里给出的示例输出（去掉了列表序号）。</sub>

## PixVerse

### 太空漂浮的猫宇航员

最小的文生视频写法：主体、身份、地点一行说完。

```text
A cat astronaut floating in space
```

<details><summary>中文译文</summary>

```text
一只漂浮在太空中的猫宇航员
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/README.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 高山湖泊缓慢环绕航拍

一个运镜加一个地点；示例用 PixVerse V7 生成 1080p、12 秒、21:9。

```text
A slow aerial orbit around an alpine lake
```

<details><summary>中文译文</summary>

```text
环绕一座高山湖泊的缓慢航拍
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-models.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 雨夜公交站的孤独等待

把情绪落成一个运镜、一处有光的场景和一句氛围（写给 Seedance）。

```text
Slow dolly-in on a girl waiting alone at a rainy bus stop at night. Neon reflections in the rain; the long wait feels lonely.
```

<details><summary>中文译文</summary>

```text
缓慢推近一个在雨夜公交站独自等车的女孩。雨中霓虹倒影；漫长的等待透着孤单。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-vibe-creating.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 续写片段：卡车坠落司机跳车

续写视频：用 @video1 指代原片段，只说接下来发生什么（Seedance）。

```text
Continue @video1: the truck falls and the driver jumps out.
```

<details><summary>中文译文</summary>

```text
接着 @video1 往下拍：卡车坠落，司机跳了出来。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 动作来自视频、声音来自音频

每个参考各司其职：图片定长相、视频定动作、音频定声音（PixVerse V7）。

```text
@image1 follows the movement in @video1 and speaks with @audio1
```

<details><summary>中文译文</summary>

```text
@image1 跟着 @video1 里的动作，用 @audio1 的声音说话
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/references/video-reference.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 把午后光线改成日落

改视频：用一句祈使句只说一处改动。

```text
Turn the afternoon light into a sunset
```

<details><summary>中文译文</summary>

```text
把午后的光线变成日落
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/edit-video.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 镜头拉远揭示整张海报

给设计好的海报做动效：只描述揭示它的运动。

```text
Camera slowly pulls back revealing the full poster
```

<details><summary>中文译文</summary>

```text
摄影机缓缓拉远，露出整张海报
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 丝网海报逐层上色

直接动画化印刷过程，让颜色一层层出现。

```text
Screen-print colors appear one layer at a time
```

<details><summary>中文译文</summary>

```text
丝网印刷的颜色一层一层地出现
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 科幻海报上的霓虹脉动与薄雾

海报本体不动，只加两处微小运动让它活起来。

```text
Neon accents pulse subtly; atmospheric haze drifts
```

<details><summary>中文译文</summary>

```text
霓虹点缀轻轻脉动；雾气缓缓飘移
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/workflows/mondo-poster-to-video-pipeline.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 模板：替换视频中的一个元素

写明旧元素和新元素，并说清哪些动作和运镜必须保留（Seedance）。

```text
Strictly edit @video1, replacing [old feature] with [new feature]; preserve the requested action and camera.
```

<details><summary>中文译文</summary>

```text
严格编辑 @video1，把[原有特征]替换为[新特征]；保留指定的动作和镜头。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

### 模板：给视频添加元素

写清加什么、加在哪里或何时、哪些内容保持不变（Seedance）。

```text
In @video1, add [element] at [requested place/time]; preserve [unchanged content].
```

<details><summary>中文译文</summary>

```text
在 @video1 中，于[指定位置/时间]加入[元素]；保持[不变的内容]。
```

</details>

<sub>[PixVerse skills](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/skills/capabilities/seedance-prompt-optimize.md) · [MIT](https://github.com/PixVerseAI/skills/blob/eafb0eab6860a3da34c14788c59259897b061028/LICENSE) · 版权归 PixVerse（MIT）；提示词从命令示例和表格中原样摘录，部分写给 PixVerse 上提供的其他模型（Seedance）。另附中文翻译。</sub>

## Runway

### 日落花田里的金毛

Gen-4.5 文生视频：一句话写清主体、动作、地点和光线。

```text
A golden retriever running through a field of wildflowers at sunset
```

<details><summary>中文译文</summary>

```text
一只金毛寻回犬在日落时分的野花田里奔跑
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 一阵微风让静图活起来

图生视频：画面内容交给图片，只补一个轻柔的动。

```text
The scene comes to life with gentle wind
```

<details><summary>中文译文</summary>

```text
画面在轻柔的风中活了起来
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 缓慢右摇揭示群山

点名一个运镜，并说清它露出什么。

```text
Camera slowly pans right revealing a mountain range
```

<details><summary>中文译文</summary>

```text
摄影机缓缓向右摇，露出一道山脉
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 把实拍改成卡通风格

Gen-4 Aleph 视频转视频：对现有画面下一条改风格指令。

```text
Transform into an animated cartoon style
```

<details><summary>中文译文</summary>

```text
变成动画卡通风格
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

### 山间小屋从白天到夜晚

首尾两张图加一句过渡描述（示例是通过 Runway 调用 Seedance 2）。

```text
Smooth transition from day to night in a cozy mountain cabin
```

<details><summary>中文译文</summary>

```text
温馨的山间小屋从白天平滑过渡到夜晚
```

</details>

<sub>[Runway skills](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/skills/rw-integrate-video/SKILL.md) · [MIT](https://github.com/runwayml/skills/blob/16353db3500ea5e346460755205991081567902a/LICENSE) · 版权归 RunwayML, Inc.（MIT）；提示词从提交 16353db 的 rw-integrate-video 技能代码示例中原样摘录（该技能现已被替换），另附中文翻译。</sub>

## FLUX Video

### 气象主播对镜头说一句话

引号写台词，点明语气和灯光，并明确不要画面文字和字幕。

```text
A weather presenter on camera in front of a stylized storm map, speaking directly to
the lens: "Storm season is here, and this time, we're ready." Confident delivery,
clean studio lighting. No on-screen text, no subtitles.
```

<details><summary>中文译文</summary>

```text
一位气象主播站在风格化的风暴地图前，直视镜头说：“风暴季来了，这一次，我们准备好了。”语气自信，演播室灯光干净。画面里不要任何文字，不要字幕。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 人声、咖啡馆环境声与钢琴的分层

用大白话写混音：人声在前，环境声压低，音乐后段进入且不盖人声。

```text
Her line is foreground and fully intelligible. Café chatter and espresso hiss remain
low and diffuse. A restrained piano pulse enters beneath the final words without
masking them.
```

<details><summary>中文译文</summary>

```text
她的台词在前景，清晰可辨。咖啡馆的交谈声和浓缩咖啡机的嘶嘶声保持低而散。最后几个词响起时，一段克制的钢琴律动在人声之下进入，但不盖住人声。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 瓷杯落地与碎裂声同步

把声音绑在具体动作上（“杯子撞上瓷砖时”），让声音落在正确的帧上。

```text
As the cup hits the tile, it cracks with one sharp ceramic snap.
```

<details><summary>中文译文</summary>

```text
杯子撞上瓷砖的瞬间裂开，发出一声清脆的陶瓷脆响。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-audio-dialogue/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 首尾帧之间的花苞绽放

给了首尾帧，就只写中间怎么动、哪些东西必须不变。

```text
The camera continues a slow push-in as the closed flower opens naturally into the final
bloom. The stem remains fixed in place, the same soft morning light holds across the
shot, and a light breeze moves the surrounding leaves without changing the composition.
```

<details><summary>中文译文</summary>

```text
摄影机继续缓慢推近，闭合的花朵自然绽放成最终盛开的样子。花茎位置不动，同样柔和的晨光贯穿整个镜头，微风拂动周围的叶子，但不改变构图。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-keyframes-continuation/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 续写：骑马冲进浓雾

续写提示词要点明跨过接缝延续什么：动势、机位和声音。

```text
Continue from the rider's existing forward momentum. The camera keeps the same low
trailing angle as the horse crests the hill and enters dense fog; hoofbeats and wind
carry across the boundary without a reset.
```

<details><summary>中文译文</summary>

```text
顺着骑手原有的前冲势头继续。马匹翻过山脊进入浓雾时，摄影机保持同样的低位尾随角度；蹄声和风声跨过接缝延续，不重新开始。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-keyframes-continuation/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 沙漠公路的三镜硬切

给每个镜头编号、写明 HARD CUT，镜头间拉开景别和场所差异，音乐底贯穿全程。

```text
SHOT ONE: wide aerial of a desert highway at dawn, a single red car speeding through.
HARD CUT. SHOT TWO: interior close-up, the driver's hands drumming the wheel to the radio.
HARD CUT. SHOT THREE: from the roadside, the car shrinking into the heat haze.
Warm engine hum under one continuous music bed across all three shots.
```

<details><summary>中文译文</summary>

```text
镜头一：黎明时分沙漠公路的大远景航拍，一辆红色汽车飞驰而过。
硬切。镜头二：车内特写，司机的手跟着收音机敲打方向盘。
硬切。镜头三：从路边看去，汽车在热浪里越缩越小。
温暖的引擎嗡鸣垫在同一条音乐底下，贯穿三个镜头。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-prompt-doctor/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 70 年代 Super 8 家庭录像（模板）

写出这种介质的物理缺陷（颗粒、圆角片门、抖动、接片跳帧），别只说“复古”。

```text
Super 8 home-movie footage from the 1970s. [SUBJECT AND ACTION] in [SETTING], warm
afternoon light. Heavy warm-toned film grain, rounded film-gate corners, blooming
highlights, dust and hair visible in the gate, slight gate weave, occasional splice jump.
Handheld, softly focused, saturated faded film color.
```

<details><summary>中文译文</summary>

```text
1970 年代的 Super 8 家庭录像画面。[主体与动作]在[场景]里，午后暖光。浓重的暖色胶片颗粒、圆角片门、高光泛开、片门里的灰尘和毛发、轻微片门抖动、偶尔的接片跳帧。手持、焦点偏软、饱和但褪色的胶片色彩。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 80 年代 VHS 摄像机画面（模板）

4:3 黑边、色彩渗色、磁头切换带这些具体瑕疵，才能让年代感成立。

```text
1980s VHS camcorder footage, soft and visibly low-resolution, 4:3 pillarboxed.
[SUBJECT AND ACTION] in [SETTING]. Heavy chroma bleed, horizontal scan lines, a magenta
head-switching band along the bottom of frame, tracking-error flicker, washed-out
low-contrast color. Bright sources bloom as a soft haze rather than a sharp flare.
```

<details><summary>中文译文</summary>

```text
1980 年代 VHS 家用摄像机画面，柔和、清晰度明显很低，4:3 两侧黑边。[主体与动作]在[场景]里。严重的色彩渗色、横向扫描线、画面底部一条品红色磁头切换带、跟踪误差闪烁、发白的低对比色彩。亮光源晕成一团柔雾，而不是锐利眩光。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

### 60 年代 16mm 纪录片质感（模板）

胶片偏色、划痕和现场光共同定义年代纪录片质感。

```text
16mm documentary footage from the 1960s. [SUBJECT AND ACTION] in [SETTING]. Muted
green-leaning film stock, handheld weave, visible print wear and vertical scratches,
shallow depth of field from a fast prime, available light only.
```

<details><summary>中文译文</summary>

```text
1960 年代的 16mm 纪录片画面。[主体与动作]在[场景]里。偏绿的低饱和胶片、手持晃动、明显的拷贝磨损和竖向划痕、大光圈定焦镜头带来的浅景深、只用现场光。
```

</details>

<sub>[Black Forest Labs skills (FLUX 3 video)](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/skills/flux-3-archival-formats/SKILL.md) · [MIT](https://github.com/black-forest-labs/skills/blob/8907d515b0ac270a988ec7a239add81ee13d6cba/LICENSE) · 版权归 Black Forest Labs Inc.（MIT）；提示词从技能文件中原样摘录（仅去掉列表缩进），另附中文翻译。</sub>

## Higgsfield Cinema Studio

### 5 秒动态封面揭幕（模板）

开场无文字，标题、副标语、按钮依次入场，最后精确停在给定尾帧上。

```text
Premium 5-second motion cover reveal, smooth cinematic easing. The scene
starts WITHOUT any text or plates: [SCENE AT START + CONTEXT MOTION — e.g.
"the fluffy lime creature slowly rotates, its fur rippling in the light,
stars drifting"]. Then the title "[TITLE TEXT]" [ENTRANCE MOTION matched to
its typography], the tagline fades up beneath it, and the small rounded pill
button slides in with a soft bounce. All elements ease precisely into their
final positions and the video ends exactly on the provided end frame, holding
still for the last moments. Subtle camera push-in, no flicker, no extra text,
no new objects.
```

<details><summary>中文译文</summary>

```text
高级感 5 秒动态封面揭幕，顺滑的电影级缓动。开场画面里
没有任何文字或色块：[开场画面 + 环境运动——例如
“毛茸茸的青柠色小生物缓缓旋转，绒毛在光里起伏，
星星飘移”]。接着标题“[标题文字]”[与字体气质匹配的
入场动效]，副标语在其下方淡入上浮，小圆角胶囊按钮
带轻柔回弹滑入。所有元素精准缓动到最终位置，视频
严格结束在给定的尾帧上，最后片刻静止不动。轻微的
摄影机推近，无闪烁、无多余文字、无新物体。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/cover-animator.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 锁定机位的精灵动作循环（模板）

首尾用同一帧，再锁死机位、构图和朝向，得到可循环的游戏动作。

```text
<one action>. Camera locked, no camera movement, no zoom, subject stays fully in frame, plain static background. The character performs ONLY this action; nothing else happens. The subject keeps facing the same direction for the entire video.
```

<details><summary>中文译文</summary>

```text
<一个动作>。镜头锁定，不运镜、不变焦，主体始终完整在画面内，纯色静止背景。角色只做这一个动作，别的什么都不发生。整段视频中主体保持面朝同一方向。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-websites/references/game-2d-animation.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 静态产品图的克制亮相

广告图生视频：一个克制的运镜加“环境动态”，产品不容易变形。

```text
subtle product reveal, camera slowly pulls back, ambient motion
```

<details><summary>中文译文</summary>

```text
低调的产品亮相，摄影机缓缓拉远，带环境动态
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 手持霓虹雨街（首帧生成）

有首帧时，提示词只补镜头手感和氛围。

```text
cinematic handheld shot, neon rainy street
```

<details><summary>中文译文</summary>

```text
电影感手持镜头，霓虹雨夜街道
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/SKILL.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 草图定位编辑：把外套改红

画图改视频：标注帧和时间点指明位置，文字只说改什么。

```text
make the jacket red
```

<details><summary>中文译文</summary>

```text
把外套改成红色
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/higgsfield-generate/references/workflows.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 一个商品链接出四种 UGC 广告

一句话交代给视频代理：商品链接、四个广告角度、画幅和时长。

```text
Make UGC ads for my product https://shop.example.com/sneakers — try 4 different
angles: organic UGC, unboxing reveal, presenter review, and a TV-spot version.
9:16 for TikTok and Reels. 15 seconds each.
```

<details><summary>中文译文</summary>

```text
给我的产品做 UGC 广告 https://shop.example.com/sneakers ——试 4 个不同
角度：原生 UGC、开箱揭晓、主播测评和电视广告版。
9:16，用于 TikTok 和 Reels。每条 15 秒。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 把 PDF 做成西语竖屏讲解

说明源文件、时长、画幅和语言，并要求先看风格再生成。

```text
Turn report.pdf into a one-minute vertical explainer in Spanish. Show me the available styles first.
```

<details><summary>中文译文</summary>

```text
把 report.pdf 做成一分钟的西班牙语竖屏讲解视频。先给我看看有哪些风格可选。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

### 创始人周报口播视频

贴出逐字脚本，设定画幅、背景和语气；占位符处自行填写。

```text
Make a 60-second video of me with this script:

  Hey team — this week we shipped X and started Y. Three things to know:
  one, [...]. Two, [...]. Three, [...]. See you Friday.

Landscape, neutral background, conversational tone.
```

<details><summary>中文译文</summary>

```text
用这段脚本给我做一条 60 秒的视频：

  大家好——这周我们上线了 X，开始做 Y。有三件事要知道：
  第一，[...]。第二，[...]。第三，[...]。周五见。

横屏、中性背景、聊天式语气。
```

</details>

<sub>[Higgsfield skills](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/COOKBOOK.md) · [MIT](https://github.com/higgsfield-ai/skills/blob/27000402070db19d958789d05b3b52b6f4718d7c/LICENSE) · 版权归 Higgsfield AI（MIT）；提示词原样摘录（仅去掉引用符号），部分是发给 Higgsfield 代理的需求。另附中文翻译。</sub>

## P-Video

### 霓虹夜城里的跑车漂移

一句话把主体、机位、路面细节和声音都交代了。

```text
A sports car drifting through a neon-lit city at night, cinematic aerial shot, wet asphalt reflections, engine roar and tire screech.
```

<details><summary>中文译文</summary>

```text
一辆跑车在霓虹闪烁的夜晚城市里漂移，电影感航拍，湿沥青路面的倒影，引擎轰鸣和轮胎尖叫。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L28) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 对着镜头说一句台词

台词放进引号，前后留停顿，口型更自然。

```text
A woman faces the camera and says "I'll be there in five." She pauses, delivers the line, then rests. Natural mouth motion, soft window light, camera holds steady.
```

<details><summary>中文译文</summary>

```text
一位女子面对镜头说 "I'll be there in five." 她先停一下，说出这句台词，然后停住。口型自然，柔和的窗光，镜头稳住不动。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-prompting.md?plain=1#L40) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 70 年代罗马小馆里的低语

定稿版写法：年代、灯光、胶片颗粒、走位、一句台词、运镜和声音全写上。

```text
A narrative film scene, 1970s Roman trattoria at night, warm tungsten, cigarette haze, Super-8 grain. A man and a woman in period clothes sit at a small table with wine. She leans in and quietly says, "Then we leave before sunrise." The camera slowly dollies around the table. Audio: Italian radio pop from a small speaker, plates, low room tone, her line clear and close.
```

<details><summary>中文译文</summary>

```text
一段剧情片场景：1970 年代罗马的小馆子，夜晚，暖黄钨丝灯，烟雾缭绕，超 8 胶片颗粒。穿着那个年代衣服的一男一女坐在一张小桌旁喝酒。她身子前倾，轻声说："Then we leave before sunrise." 镜头绕着桌子缓缓移动。声音：小音箱里的意大利流行电台、盘子碰撞、低低的环境声，她的台词清晰贴耳。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 大西洋风暴里的守塔人

按顺序写节拍（贴近守塔人、巨浪拍来、拉远），再要求水体物理和尺度。

```text
A dramatic cinematic shot of an isolated lighthouse standing on a rocky cliff during an enormous Atlantic storm at dusk. The camera begins close to the lighthouse keeper standing outside near the railing as violent wind pulls at his coat. He turns toward the ocean just as a massive wave crashes against the cliff and sends water high above the lighthouse. The camera rapidly pulls back to reveal the scale of the storm. Photorealistic water physics, heavy rain, turbulent clouds, realistic human movement, and epic scale.
```

<details><summary>中文译文</summary>

```text
戏剧感电影镜头：黄昏时分大西洋超级风暴中，一座孤零零的灯塔立在礁岩悬崖上。镜头一开始贴近站在栏杆旁的守塔人，狂风撕扯着他的外套。他转身望向大海，正好一道巨浪拍上悬崖，水花高过灯塔。镜头迅速拉远，露出风暴的巨大规模。真实的水体物理、暴雨、翻滚的乌云、逼真的人物动作和史诗般的尺度。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L70) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 摄影棚里冒热气的手冲壶

打草稿版：主体、场景加一个小动作就够。

```text
A matte stainless pour-over kettle sits on a seamless light-gray studio sweep. Thin steam rises from the spout.
```

<details><summary>中文译文</summary>

```text
一把哑光不锈钢手冲壶放在浅灰色无缝摄影背景上，壶嘴升起细细的热气。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-2-pro-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 意式咖啡机三段式空镜

开场、中段、收尾各写清什么不变、什么在动，最后落回产品角度。

```text
OPEN: hold on matte-black espresso machine on white marble bar, soft window daylight, steam wisps from portafilter, shallow depth of field, product hero framing.
MID: same machine, slow dolly push-in along the bar; steam curls upward; chrome portafilter catches a soft highlight; marble grain readable.
CLOSE: settle on same machine centered in frame, steam still rising, bokeh cafe window behind — match end product angle.
```

<details><summary>中文译文</summary>

```text
开场：定格在白色大理石吧台上的哑光黑意式咖啡机，柔和的窗外日光，手柄处飘出丝丝蒸汽，浅景深，产品主视觉构图。
中段：同一台机器，镜头沿吧台缓缓推近；蒸汽打着卷上升；镀铬手柄映出柔和高光；大理石纹理看得清。
收尾：同一台机器停在画面正中，蒸汽仍在升起，背后是虚化的咖啡馆窗户，停在结束时的产品角度。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L62) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 门童走出电梯来到露台

每一段都点名同一个人，结尾定格姿势。

```text
OPEN: hold on bellhop in elevator, eye-level, brass reflections, jaw set.
MID: brass doors open; same bellhop walks forward in one shoulder-height track onto the terrace; coat catches wind; neon signs flicker once.
CLOSE: he stops facing camera, city lights soft behind him — match end pose.
```

<details><summary>中文译文</summary>

```text
开场：定住电梯里的门童，平视，黄铜反光，下巴绷紧。
中段：黄铜门打开；同一位门童在一个肩高跟拍镜头里走上露台；外套被风掀起；霓虹招牌闪一下。
收尾：他停下面对镜头，身后城市灯光柔和，停在结束姿势上。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/prompt-dramaturgy.md?plain=1#L52) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 视频换装：T 恤换成白衬衫

点名换哪件、列出保留项，最后强调其他都不动。

```text
Replace the olive-green t-shirt the woman is wearing with the white oxford button-down from the reference.
Preserve her face, hair, the earbuds case in her right hand, gestures, speech, studio, lighting, camera, and audio.
Only the top she is wearing should change; everything else stays as the source.
```

<details><summary>中文译文</summary>

```text
把这位女士身上的橄榄绿 T 恤换成参考图里的白色牛津纺衬衫。
保留她的脸、头发、右手里的耳机盒、手势、说话、影棚、灯光、机位和声音。
只换她穿的上衣，其他一切照原视频。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L48) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 把手里的耳机盒换成多肉

手持物替换，用同样的“保留清单”写法。

```text
Replace the matte-black earbuds case in the woman's right hand with the terracotta succulent from the reference.
Preserve her face, hair, olive t-shirt, gestures, speech, studio, lighting, camera, and audio.
Only the object in her hand should change; everything else stays as the source.
```

<details><summary>中文译文</summary>

```text
把女士右手里的哑光黑耳机盒换成参考图里的陶土盆多肉。
保留她的脸、头发、橄榄绿 T 恤、手势、说话、影棚、灯光、机位和声音。
只换她手里的东西，其他一切照原视频。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-replace-prompting.md?plain=1#L56) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

### 只改 SUV 的车漆

“只改 X，其余保留”能守住玻璃、反光和运镜。

```text
Change only the SUV body paint to deep metallic red. Preserve the vehicle geometry, glass, trim, headlights, tires, reflections and shadows. Keep the environment, lighting and camera movement unchanged.
```

<details><summary>中文译文</summary>

```text
只把 SUV 的车漆改成深金属红。保留车身形状、玻璃、饰条、大灯、轮胎、反光和阴影。环境、光线和运镜都不变。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L47) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。 · [▶ 官方样片](https://huggingface.co/datasets/pruna-test/documentation-media/resolve/e44745686f3074edb2d05093df969af5b848047f/prompt_guide/p-video-edit/automotive/auto_colorway/output_compressed.mp4)</sub>

### 按参考图给车顶加行李箱

要求新加的部件在运镜中始终固定对齐。

```text
Add the roof cargo box shown in the first reference to the SUV. Match its shape, matte-black material and proportions. Keep it rigidly attached and correctly aligned to the vehicle roof throughout the camera movement. Preserve the vehicle body, windows, trim, wheels, environment and lighting.
```

<details><summary>中文译文</summary>

```text
给 SUV 装上第一张参考图里的车顶行李箱。形状、哑光黑材质和比例都要一致。在整段运镜中牢牢固定在车顶、位置对齐。车身、车窗、饰条、车轮、环境和光线保持不变。
```

</details>

<sub>[Pruna video prompting guides](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/skills/guides/video-prompting/references/p-video-edit-prompting.md?plain=1#L59) · [Apache-2.0](https://github.com/PrunaAI/pruna-skills/blob/1a69de9103def138809123e2390f8e8f615d5cc1/LICENSE) · 提示词原样取自 Pruna 智能体技能里的 P-Video 写法指南。© Pruna AI，Apache-2.0。</sub>

## LTX

### 对镜头夸“最好用的工具”

先描述画面，再按顺序写声音和台词，连两句话之间的吸鼻声都写上。

```text
A medium close-up shot features a Caucasian man with a beard, wearing a green and white baseball cap without any letters on the front, and a light blue shirt over a white t-shirt. He is positioned in the center of the frame, looking intently directly at the camera, his eyes focused on camera. His facial expression is one of deep concentration, with his brow slightly raised. As he looks straight at the camera, a quick sniff sound is heard, and then he speaks with a deep male voice and a satisfied tone, saying, 'I think it's so good.' The camera remains static throughout, maintaining a shallow depth of field, which keeps the man in sharp focus while the background is softly blurred, showing a beige wall behind him. After a brief pause, another short, audible sniff is heard. The man then continues to speak, his voice maintaining the same quality, as he states, 'So good. So good.' He elaborates further, emphasizing his point with a final statement, 'This got to be, it's got to be the best tool I've ever seen.'
```

<details><summary>中文译文</summary>

```text
中近景：一个留胡子的白人男子，戴一顶正面没有任何字样的绿白相间棒球帽，白 T 恤外面套一件浅蓝衬衫。他位于画面中央，专注地直视镜头，眼睛盯着镜头。神情非常专注，眉毛微微挑起。他直视镜头时，传来一声很快的吸鼻声，然后他用低沉的男声、满意的语气说：'I think it's so good.' 全程镜头固定，浅景深，人物清晰、背景柔和虚化，身后能看到一面米色墙。停顿片刻后又传来一声短促清楚的吸鼻声。接着他用同样的声音继续说：'So good. So good.' 他进一步强调，最后说：'This got to be, it's got to be the best tool I've ever seen.'
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/README.md?plain=1#L59) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 在家办公的书桌一角

先写动作，再写光线，最后单独一句把所有声音列出来。

```text
A woman with long brown hair sits at a wooden desk in a cozy home office, typing on a laptop while occasionally glancing at notes beside her. Soft natural light streams through a large window, casting warm shadows across the room. She pauses to take a sip from a ceramic mug, then continues working with focused concentration. The audio captures the gentle clicking of keyboard keys, the soft rustle of papers, and ambient room tone with occasional distant bird chirps from outside.
```

<details><summary>中文译文</summary>

```text
一位棕色长发的女子坐在温馨家庭办公室的木书桌前，敲着笔记本电脑，偶尔瞄一眼旁边的笔记。柔和的自然光从大窗户照进来，在房间里投下暖色的影子。她停下来端起陶瓷马克杯喝了一口，然后继续专心工作。声音里有轻轻的键盘敲击声、纸张的沙沙声、房间的环境底噪，偶尔传来窗外远处的鸟鸣。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L201) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 厨师用镊子摆盘

精细的手部动作，配上对得上的后厨声音。

```text
A chef in a white uniform stands in a professional kitchen, carefully plating a gourmet dish with precise movements. Steam rises from freshly cooked vegetables as he arranges them with tweezers. The stainless steel surfaces gleam under bright overhead lights, and various pots simmer on the stove behind him. The audio features the sizzling of pans, the clinking of utensils against plates, and the ambient hum of kitchen ventilation.
```

<details><summary>中文译文</summary>

```text
一位穿白色厨师服的厨师站在专业厨房里，动作精准地给一道精致菜肴摆盘。他用镊子摆放刚出锅的蔬菜，热气升腾。不锈钢台面在明亮的顶灯下发亮，身后灶台上几口锅正小火炖着。声音里有煎锅的滋滋声、餐具碰盘子的叮当声和厨房排风扇的嗡嗡声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/t2v_lora.yaml#L208) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 晴天公园里的小路漫步

舒缓连续的动作，加上一层层户外声音；仓库里用来验证视频到视频训练。

```text
A man in a casual blue jacket walks along a winding path through a lush green park on a bright sunny afternoon. Tall oak trees line the pathway, their leaves rustling gently in the breeze. Dappled sunlight creates shifting patterns on the ground as he strolls at a relaxed pace, occasionally looking up at the scenery around him. The audio captures footsteps on gravel, birds singing in the trees, distant children playing, and the soft whisper of wind through the foliage.
```

<details><summary>中文译文</summary>

```text
一个穿蓝色休闲夹克的男人，在晴朗的午后沿着郁郁葱葱的公园里一条蜿蜒小路走着。高大的橡树立在路两旁，树叶在微风里轻轻作响。阳光透过树叶在地上投下晃动的光斑，他悠闲地走着，偶尔抬头看看周围的风景。声音里有踩在碎石路上的脚步声、树上的鸟叫、远处孩子的嬉闹和风吹树叶的沙沙声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L221) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

### 窗台上盯着小鸟的橘猫

耳朵抖动这类小动作让静坐的猫活起来，声音保持轻柔。

```text
A fluffy orange tabby cat sits perfectly still on a wooden windowsill, its green eyes intently tracking small birds hopping on a branch just outside the glass. The cat's ears twitch and rotate, following every movement. Warm afternoon light illuminates its fur, creating a soft golden glow. Behind the cat, a cozy living room with a bookshelf and houseplants is visible. The audio features gentle purring, occasional soft meows, muffled bird chirps through the window, and quiet ambient room sounds.
```

<details><summary>中文译文</summary>

```text
一只毛茸茸的橘色虎斑猫一动不动地坐在木窗台上，绿眼睛紧盯着玻璃外树枝上蹦跳的小鸟。猫耳朵不时抖动、转向，跟着小鸟的每一个动作。午后暖光照在它的毛上，泛出柔和的金色。猫身后是一间有书架和绿植的温馨客厅。声音里有轻轻的呼噜声、偶尔的小声喵叫、隔着窗户闷闷的鸟鸣和安静的室内环境声。
```

</details>

<sub>[LTX-2 repository](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/packages/ltx-trainer/configs/v2v_ic_lora.yaml#L232) · [Apache-2.0](https://github.com/Lightricks/LTX-2/blob/c3a7efb18256cba2d76cc32f5b47811d7c9ad642/LICENSE) · 提示词原样取自 README 和 LTX-2 训练器的示例配置（YAML 折行已合并）。© Lightricks，Apache-2.0，这是代码仓库的许可证；模型权重另有许可证。</sub>

## MAGI

### 动画少女走出森林看见大海

完整制作单式提示词：总体描述、角色与场景资料库、按秒分镜和对齐画面的声音时间轴。

```text
# global_caption

core_caption:A 10-second continuous animated sequence following a young girl from a dark, mist-filled forest to a sudden, bright clearing overlooking a vast ocean, shifting the emotional tone from mysterious tension to liberated relief.
format_and_structure:10-second Japanese anime-style narrative short. Features a linear chronological progression with a smooth environmental transition and one deliberate camera cut near the climax to emphasize emotional release.
narrative_and_emotional_design:The emotional arc is entirely visual and atmospheric, progressing from solitary, quiet movement in a confined, oppressive space to overwhelming awe, ending in peaceful relief in an expansive, bright environment.
visual_design:2D Japanese anime film aesthetic (8K high-definition finish). Begins with deep, desaturated greens, low-key lighting, wet textures, and volumetric mist. Progresses smoothly to bright, high-contrast cyan, brilliant sunlight, and a soft, hazy atmospheric perspective.
audio_design:Completely ambient and naturalistic. Driven by diegetic sounds: crunching footsteps on wet stones, rustling leaves, transitioning to swelling ocean waves, strong sea wind, and a subtle human breath. No dialogue or background music.

continuity_requirements:Strictly maintain the 2D Japanese anime aesthetic; do not shift to 3D CGI or photorealistic live-action styles. | Lock the character's identity and outfit: dark hair, light-colored coat, dark skirt, brown boots, and simple canvas backpack. | Ensure precise volume retention and anatomical consistency of the character's limbs during walking motions; prevent structural morphing. | Maintain spatial continuity of the background; do not let trees or ocean waves pop or warp into existence.

# reference_bank

## reference_bank1

reference_identifier:ref_girl
reference_type:character
label:Young Japanese Girl
role:Primary protagonist traversing the environment
description:A young female character in a 2D anime style, seen initially from behind, carrying a backpack.
appearance_or_design:Shoulder-length dark brown/black hair, wearing a loose light-colored coat, a dark mid-length skirt, brown boots, and a simple light-colored canvas backpack.

## reference_bank2

reference_identifier:ref_forest
reference_type:setting
label:Deep Forest Path
role:Starting environment providing a confined, mysterious atmosphere
description:A dense, dark woodland with a rocky, uneven path.
appearance_or_design:Towering pine and cedar trees, deep green hues, moss-covered rocks, wet stones reflecting faint light, scattered fallen leaves, and volumetric ground mist.

## reference_bank3

reference_identifier:ref_ocean
reference_type:setting
label:Vast Ocean
role:Climactic environment providing visual and emotional release
description:An expansive, bright coastal view suddenly revealed at the edge of the forest.
appearance_or_design:Bright blue water stretching to a distant horizon, sparkling surface reflections from intense sunlight, white crashing waves, and a clear blue sky.

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_forest_to_ocean_reveal

time_range_seconds:0.0 | 8.0
scene_reference_identifier:ref_forest
shot_caption:Starting from the exact framing of the input image, the camera steadily follows the girl from behind as she walks down the damp, rocky path. As she progresses, the canopy thins and the dark green environment gradually brightens, revealing patches of blue sky. The wind picks up, blowing her hair and coat backwards. She slows her pace and raises her arm to push aside a dense layer of foreground branches. As the foliage parts, the camera pushes smoothly past her shoulder to reveal a vast, sparkling blue ocean. The sudden influx of intense sunlight heavily backlights her silhouette, and her body language freezes in awe.
camera_lighting_and_composition:Smooth, stabilized follow-camera from a mid-level behind the subject, seamlessly pushing forward. Lighting begins as low-key volumetric lighting (dark greens, cyan shadows) and dynamically transitions into high-key, blooming sunlight from the front-center as the ocean is revealed, creating strong spatial depth.
motion_and_physical_logic:Articulated bipedal walking gait with realistic weight transfer on the wet, uneven stones; her coat and skirt hem sway naturally with her momentum. From 3.0s, frontal wind introduces secondary motion to her hair and clothing. At 5.0s, strict arm kinematics are used to push aside rigid foreground foliage, preventing hand distortion. The ocean surface exhibits high-fidelity fluid dynamics with rolling waves.

reference_identifiers:ref_girl | ref_forest | ref_ocean

audio_event_identifiers:audio_footsteps | audio_wind_buildup | audio_branch_sweep | audio_ocean_waves

## shot_timeline2

shot_identifier:shot_02_profile_relief

time_range_seconds:8.0 | 10.0
scene_reference_identifier:ref_ocean
shot_caption:Cut to a 2/3 front-profile medium close-up of the girl. Bright sunlight illuminates her face. She closes her eyes, takes a deep breath, and her shoulders visibly drop as a subtle, soft smile forms on her lips. Her hair and collar flutter wildly yet beautifully in the strong sea breeze. The camera slowly pans sideways to the expansive ocean, leaving her face and filling the frame with the bright sky and gentle waves.
camera_lighting_and_composition:Medium close-up shifting to a slow lateral pan. Soft, diffused sunlight wraps around the subject's face, casting natural anime-style cel shading on her neck. High contrast between the foreground subject and the bright, airy ocean background.
motion_and_physical_logic:Facial micro-kinematics: eyelids closing smoothly, chest expanding steadily with an inhale, and shoulders dropping under gravity to signify relaxation. High-frequency fluid dynamics applied to hair strands and fabric reacting continuously to a sustained directional wind.

reference_identifiers:ref_girl | ref_ocean

audio_event_identifiers:audio_ocean_waves | audio_deep_breath | audio_seagulls

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:audio_footsteps
event_type:foley

time_range_seconds:0.0 | 5.0
source_reference_identifier:ref_girl
audio_caption:Rhythmic, slightly hurried crunching footsteps on wet stones and damp leaves, accompanied by subtle fabric rustling.
synchronization_note:Sync perfectly with the girl's walking cadence; fade out as her pace slows.

## audio_event_timeline2

audio_event_identifier:audio_wind_buildup
event_type:ambient

time_range_seconds:3.0 | 8.0
source_reference_identifier:ref_forest
audio_caption:A rising, whistling wind rustling through dense pine needles, growing progressively louder.
synchronization_note:Volume increases linearly alongside the visual brightening of the scene.

## audio_event_timeline3

audio_event_identifier:audio_branch_sweep
event_type:foley

time_range_seconds:5.0 | 6.5
source_reference_identifier:ref_girl
audio_caption:The distinct, sharp brushing and snapping sound of stiff leaves and branches being pushed aside.
synchronization_note:Sync precisely with the girl's hand contacting and moving the foreground foliage.

## audio_event_timeline4

audio_event_identifier:audio_ocean_waves
event_type:ambient

time_range_seconds:4.0 | 10.0
source_reference_identifier:ref_ocean
audio_caption:Distant muffled waves that suddenly swell into a loud, expansive, and rhythmic crashing of sea surf.
synchronization_note:Low-pass filter off and dramatic volume spike exactly at 6.0s when the ocean visually dominates the frame.

## audio_event_timeline5

audio_event_identifier:audio_deep_breath
event_type:foley

time_range_seconds:8.0 | 9.5
source_reference_identifier:ref_girl
audio_caption:A soft, deliberate human inhale and quiet, relieved exhale.
synchronization_note:Sync with the expansion of the character's chest and dropping shoulders in the close-up.

## audio_event_timeline6

audio_event_identifier:audio_seagulls
event_type:ambient

time_range_seconds:8.5 | 10.0
source_reference_identifier:ref_ocean
audio_caption:The faint, echoing cries of seagulls soaring over the water.
synchronization_note:Introduce seamlessly during the camera pan away from the girl.

generation_requirements:Lock the starting frame perfectly to the provided input image, preserving the exact lighting, framing, and character posture. | Do not use cheap transitions such as flash-to-white, sudden crossfades, or teleportation; the transition from forest to ocean must be achieved spatially through character movement and camera push-in. | Ensure zero generation of modern elements: no cars, buildings, smartphones, or text. | Strictly enforce 2D anime physics; avoid realistic fleshy textures or 3D video game rendering styles. | Maintain strict structural rigidity of the character's face and limbs during the cut at 8.0s; do not allow facial features to warp or slide.
```

<details><summary>中文译文</summary>

```text
# global_caption

core_caption:一段 10 秒的连续动画序列：跟着一个小女孩从昏暗、雾气弥漫的森林走到一片突然开阔明亮、可以俯瞰无垠大海的地方，情绪基调从神秘紧张转为如释重负。
format_and_structure:10 秒日式动画风格叙事短片。时间线性推进，环境过渡平滑，在接近高潮处做一次有意的镜头切换，强调情绪释放。
narrative_and_emotional_design:情绪弧线完全靠视觉和氛围来呈现：从封闭压抑空间里孤独、安静的移动，推进到令人震撼的敬畏，最后在开阔明亮的环境里归于平静的释然。
visual_design:2D 日本动画电影美学（8K 高清成片质感）。开场是深沉低饱和的绿色、低调布光、湿润的质感和体积雾。随后平滑过渡到明亮高对比的青蓝色、耀眼的阳光和柔和朦胧的空气透视。
audio_design:全部是环境声和自然声。以画内声为主：踩在湿石头上的脚步声、树叶沙沙声，逐渐过渡为越来越大的海浪声、强劲的海风和一声轻微的人类呼吸。没有对白，也没有背景音乐。

continuity_requirements:严格保持 2D 日本动画美学；不要偏向 3D CGI 或照片级真人风格。 | 锁定角色的身份和服装：深色头发、浅色外套、深色裙子、棕色靴子和简单的帆布背包。 | 走路时确保角色四肢的体积保持一致、解剖结构稳定；防止结构变形。 | 保持背景的空间连续性；不要让树木或海浪凭空出现或扭曲。

# reference_bank

## reference_bank1

reference_identifier:ref_girl
reference_type:character
label:日本小女孩
role:穿行于环境中的主角
description:一个 2D 动画风格的年轻女性角色，一开始从背后看到她，背着背包。
appearance_or_design:齐肩的深棕色/黑色头发，身穿宽松的浅色外套、深色中长裙、棕色靴子，背一个简单的浅色帆布背包。

## reference_bank2

reference_identifier:ref_forest
reference_type:setting
label:密林小径
role:起始环境，提供封闭、神秘的氛围
description:一片浓密昏暗的林地，有一条石头多、高低不平的小路。
appearance_or_design:高耸的松树和雪松，深绿色调，长满苔藓的岩石，反射着微光的湿石头，散落的落叶，以及体积感的地面薄雾。

## reference_bank3

reference_identifier:ref_ocean
reference_type:setting
label:无垠大海
role:高潮环境，带来视觉和情绪上的释放
description:在森林边缘突然展现出来的一片开阔明亮的海岸景色。
appearance_or_design:湛蓝的海水一直延伸到远处的地平线，强烈阳光下波光粼粼的水面，翻涌的白色浪花和晴朗的蓝天。

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_forest_to_ocean_reveal

time_range_seconds:0.0 | 8.0
scene_reference_identifier:ref_forest
shot_caption:从输入图像的原始构图开始，镜头稳稳地从背后跟着小女孩走在潮湿多石的小路上。随着她往前走，树冠逐渐稀疏，深绿色的环境慢慢变亮，露出一块块蓝天。风变大了，把她的头发和外套向后吹起。她放慢脚步，抬起手臂拨开前景里一层浓密的树枝。枝叶分开时，镜头从她肩侧平滑向前推过，露出一片辽阔、波光粼粼的蓝色大海。突然涌入的强烈阳光给她的剪影打上很强的逆光，她的身体语言凝固在惊叹中。
camera_lighting_and_composition:平稳的跟拍镜头，位于主体身后中等高度，无缝向前推进。光线开始是低调的体积光（深绿色、青色阴影），随着大海显露，动态过渡为来自正前方、带光晕的高调阳光，营造出强烈的空间纵深。
motion_and_physical_logic:关节分明的双足步态，在潮湿不平的石头上有真实的重心转移；外套和裙摆随她的动势自然摆动。从 3.0 秒起，迎面的风给她的头发和衣服带来次级运动。5.0 秒时，用严格的手臂运动学拨开硬挺的前景枝叶，避免手部变形。海面呈现高保真的流体动态和翻滚的波浪。

reference_identifiers:ref_girl | ref_forest | ref_ocean

audio_event_identifiers:audio_footsteps | audio_wind_buildup | audio_branch_sweep | audio_ocean_waves

## shot_timeline2

shot_identifier:shot_02_profile_relief

time_range_seconds:8.0 | 10.0
scene_reference_identifier:ref_ocean
shot_caption:切到小女孩三分之二侧面的中近景。明亮的阳光照亮她的脸。她闭上眼睛，深吸一口气，肩膀明显放松下沉，嘴角浮起一个浅浅的、温柔的微笑。她的头发和衣领在强劲的海风中肆意而好看地飞舞。镜头缓缓横移向开阔的大海，离开她的脸，让明亮的天空和轻柔的海浪填满画面。
camera_lighting_and_composition:中近景转为缓慢的横向摇移。柔和的漫射阳光包裹住主体的脸，在她的脖子上投下自然的动画风格赛璐璐阴影。前景主体与明亮通透的海洋背景形成高对比。
motion_and_physical_logic:面部微动作：眼皮平滑合上，吸气时胸口稳定扩张，肩膀在重力作用下落下，表示放松。发丝和衣料在持续定向风的作用下不断做出高频的流体动态反应。

reference_identifiers:ref_girl | ref_ocean

audio_event_identifiers:audio_ocean_waves | audio_deep_breath | audio_seagulls

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:audio_footsteps
event_type:foley

time_range_seconds:0.0 | 5.0
source_reference_identifier:ref_girl
audio_caption:踩在湿石头和潮湿落叶上的脚步声，有节奏、略显急促，伴着轻微的衣料摩擦声。
synchronization_note:与小女孩走路的步频完全同步；随着她放慢脚步逐渐淡出。

## audio_event_timeline2

audio_event_identifier:audio_wind_buildup
event_type:ambient

time_range_seconds:3.0 | 8.0
source_reference_identifier:ref_forest
audio_caption:风穿过浓密松针的呼啸声渐起，越来越大。
synchronization_note:音量随场景视觉变亮线性增大。

## audio_event_timeline3

audio_event_identifier:audio_branch_sweep
event_type:foley

time_range_seconds:5.0 | 6.5
source_reference_identifier:ref_girl
audio_caption:硬挺的树叶和树枝被拨开时清晰、干脆的刮擦声和折断声。
synchronization_note:精确对上小女孩的手接触并拨动前景枝叶的时刻。

## audio_event_timeline4

audio_event_identifier:audio_ocean_waves
event_type:ambient

time_range_seconds:4.0 | 10.0
source_reference_identifier:ref_ocean
audio_caption:远处闷闷的海浪声，突然涨成响亮、开阔、有节奏的拍岸浪声。
synchronization_note:正好在 6.0 秒大海占据画面时，关掉低通滤波，音量骤然拉高。

## audio_event_timeline5

audio_event_identifier:audio_deep_breath
event_type:foley

time_range_seconds:8.0 | 9.5
source_reference_identifier:ref_girl
audio_caption:一声轻柔、刻意的吸气，和一声安静、放松的呼气。
synchronization_note:与特写中角色胸口扩张、肩膀下沉同步。

## audio_event_timeline6

audio_event_identifier:audio_seagulls
event_type:ambient

time_range_seconds:8.5 | 10.0
source_reference_identifier:ref_ocean
audio_caption:海鸥在水面上空翱翔，传来微弱、带回声的叫声。
synchronization_note:在镜头摇离小女孩的过程中自然引入。

generation_requirements:把起始帧严丝合缝地锁定在提供的输入图像上，保留原样的光线、构图和角色姿势。 | 不要用廉价的转场，比如闪白、突然叠化或瞬移；从森林到大海的过渡必须靠角色移动和镜头推进在空间里完成。 | 确保完全不出现现代元素：没有汽车、建筑、智能手机或文字。 | 严格执行 2D 动画物理规则；避免写实的肉感质地或 3D 电子游戏渲染风格。 | 在 8.0 秒的切换中，角色的脸和四肢结构必须保持稳固；不允许五官扭曲或滑移。
```

</details>

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_000.txt) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · 每条提示词就是一个完整的示例文件，原样复制。</sub>

### 黏土小人找红球

先锁定角色比例和定格动画的运动规则，再写五个节拍和对应拟音。

```text
# global_caption

core_caption:A 10-second stop-motion style 3D clay animation where a small clay figure searches a cozy room for a lost red ball, eventually finding it at his feet, beginning with a close-up of an empty clay plate.
format_and_structure:A continuous narrative short film with dynamic camera tracking and precise framing adjustments, mimicking the tactile, staccato motion of handmade stop-motion animation.
narrative_and_emotional_design:Warm, innocent, and lighthearted. The emotional arc progresses from sudden surprise, to clumsy searching, mild disappointment, and finally joyful relief.
visual_design:The starting state establishes a tactile 3D claymation aesthetic featuring a white-rimmed clay plate on a terracotta surface, illuminated by a warm yellow lamp. The environment features pastel blue walls, a wooden floor, and soft volumetric lighting. The materials display handmade imperfections, such as subtle thumbprints, minor dents, and uneven edges.
audio_design:Cheerful, warm ukulele and xylophone background music, layered with animated Foley including clay footsteps, soft thuds of interacting objects, a rolling ball, and a short, expressive character gasp. No dialogue.

continuity_requirements:Strictly maintain the lighting, color, and texture of the starting plate and terracotta surface throughout the initial camera movement. | The clay figure must maintain consistent proportions: a large round head, small body, black dot eyes, yellow knit vest, blue shorts, and red shoes. | Character movements must exhibit rigid, stiff-jointed articulation typical of stop-motion, completely avoiding fluid CGI morphing or limb stretching. | The physical volume of the red ball and blue button must remain constant when handled.

# reference_bank

## reference_bank1

reference_identifier:empty_plate_and_surface
reference_type:object
label:Starting Empty Plate
role:The visual anchor and starting point of the scene.
description:A shallow, white/light-blue tinted clay plate resting on a larger terracotta-colored clay base.
appearance_or_design:Features heavy tactile clay textures, subtle indentations, slightly uneven edges, illuminated by a warm yellow light source from the upper left.

## reference_bank2

reference_identifier:clay_figure
reference_type:character
label:Clay Figure
role:The main protagonist searching for the ball.
description:A clumsy but cute anthropomorphic clay character with exaggerated proportions.
appearance_or_design:Round head, small body, short limbs, black dot eyes, small nose, simple mouth. Wears a textured yellow knit-style clay vest, blue shorts, and red shoes. Surface has visible fingerprint textures.

## reference_bank3

reference_identifier:red_ball
reference_type:object
label:Red Ball
role:The lost object being searched for.
description:A small, perfectly spherical clay ball.
appearance_or_design:Bright red clay material with subtle matte finish and slight surface imperfections.

## reference_bank4

reference_identifier:blue_button
reference_type:object
label:Blue Button
role:A misleading object found during the search.
description:A flat, round object resembling a clothing button.
appearance_or_design:Pastel blue clay sculpted to look like a button with thread holes in the center.

## reference_bank5

reference_identifier:room_environment
reference_type:setting
label:Cozy Clay Room
role:The physical space where the action occurs.
description:A warm, miniature-style room constructed of clay.
appearance_or_design:Features textured wooden floorboards, pastel blue walls, a small bookshelf filled with colorful clay books, and a warm yellow desk lamp casting soft shadows.

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_discovery

time_range_seconds:0.0 | 2.0
scene_reference_identifier:room_environment
shot_caption:The camera tilts up from the empty plate to reveal the clay figure reacting with surprise.
camera_lighting_and_composition:Starts perfectly locked on the input image's composition of the plate and warm light. The camera smoothly tilts up and slightly pulls back to reveal the figure standing by the table. Volumetric warm light remains consistent.
motion_and_physical_logic:The figure looks down at the plate. His black dot eyes widen, his clay mouth shifts into a small 'O' shape, and he rapidly brings his stubby hands to his cheeks. His upper body leans backward in a rigid, startle response, shifting his center of gravity without deforming his legs.

reference_identifiers:empty_plate_and_surface | clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_gasp

## shot_timeline2

shot_identifier:shot_02_search

time_range_seconds:2.0 | 5.0
scene_reference_identifier:room_environment
shot_caption:The camera follows the figure as he searches the room and clumsily interacts with a book.
camera_lighting_and_composition:The camera tracks backward and pans laterally, maintaining a medium shot as it follows the figure's trajectory toward the bookshelf.
motion_and_physical_logic:The figure waddles with a clumsy, side-to-side weight transfer. He crouches near the bookshelf, his joints articulating stiffly. His hand accidentally collides with a clay book, causing it to tip outward. He rapidly darts his hands forward to push the book upright, demonstrating tactile weight-bearing physics.

reference_identifiers:clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_footsteps | sfx_book_thud

## shot_timeline3

shot_identifier:shot_03_false_hope

time_range_seconds:5.0 | 7.0
scene_reference_identifier:room_environment
shot_caption:A close-up of the figure's face as he finds the blue button and looks disappointed.
camera_lighting_and_composition:The camera swiftly pushes in for a close-up on the figure's face and upper torso, focusing on his facial features and the object in his hands.
motion_and_physical_logic:Holding the blue button, his wide sculpted smile smoothly transitions downward into a frown. His clay eyelids perform a single blink, and he executes a rigid shrug by lifting his shoulders straight up and down. He places the button back down out of frame.

reference_identifiers:clay_figure | blue_button | room_environment

audio_event_identifiers:bgm_track

## shot_timeline4

shot_identifier:shot_04_found_it

time_range_seconds:7.0 | 9.0
scene_reference_identifier:room_environment
shot_caption:The camera pulls back as the figure turns, spots the rolling red ball, and excitedly picks it up.
camera_lighting_and_composition:The camera pulls back to a medium-wide shot to capture the floor space. The warm desk lamp creates long, soft shadows across the wooden texture.
motion_and_physical_logic:The figure pivots on his heel. The red ball rolls smoothly across the floorboards, obeying friction, and bumps gently against his red shoe. He raises both arms, performs a stiff-legged hop that briefly suspends him in the air, and bends rapidly at the waist to scoop up the ball.

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track | sfx_ball_roll | sfx_hop_thud

## shot_timeline5

shot_identifier:shot_05_happy_ending

time_range_seconds:9.0 | 10.0
scene_reference_identifier:room_environment
shot_caption:The figure sits on the floor hugging the ball, smiling warmly as the camera pushes in.
camera_lighting_and_composition:A slow, stabilizing push-in toward the seated figure. The warm yellow lamp light wraps around his face, highlighting the fingerprint textures.
motion_and_physical_logic:The figure drops into a seated position on the floor, crossing his short legs. He hugs the red ball tightly to his chest. His mouth forms a wide, contented smile, and his body settles into a static, happy pose with subtle simulated breathing.

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:bgm_track
event_type:music

time_range_seconds:0.0 | 10.0
source_reference_identifier:room_environment
audio_caption:A cheerful, warm, and relaxing instrumental track featuring a ukulele and xylophone playing an upbeat, childish melody.
synchronization_note:Plays consistently throughout the video to establish a lighthearted tone.

## audio_event_timeline2

audio_event_identifier:sfx_gasp
event_type:sound effect

time_range_seconds:1.0 | 1.5
source_reference_identifier:clay_figure
audio_caption:A short, cute, and sharp intake of breath indicating surprise.
synchronization_note:Sync exactly with the figure's eyes widening and leaning back from the plate.

## audio_event_timeline3

audio_event_identifier:sfx_footsteps
event_type:sound effect

time_range_seconds:2.0 | 4.0
source_reference_identifier:clay_figure
audio_caption:Light, rhythmic pitter-patter of solid clay feet walking on hollow wooden floorboards.
synchronization_note:Sync with the figure's waddling steps as he moves from the table to the bookshelf.

## audio_event_timeline4

audio_event_identifier:sfx_book_thud
event_type:sound effect

time_range_seconds:4.2 | 4.8
source_reference_identifier:room_environment
audio_caption:A soft, muffled thud of a heavy clay object hitting another clay surface, followed by a sliding friction sound.
synchronization_note:Sync with the book tipping over and the figure's hands catching and pushing it back.

## audio_event_timeline5

audio_event_identifier:sfx_ball_roll
event_type:sound effect

time_range_seconds:7.0 | 7.5
source_reference_identifier:red_ball
audio_caption:A continuous, slightly uneven rolling sound of a heavy clay sphere moving across wood, ending with a gentle tap.
synchronization_note:Sync with the red ball entering the frame and hitting the figure's shoe.

## audio_event_timeline6

audio_event_identifier:sfx_hop_thud
event_type:sound effect

time_range_seconds:8.0 | 8.5
source_reference_identifier:clay_figure
audio_caption:A double tap of clay landing on wood, followed by a slight rustling sound.
synchronization_note:Sync with the figure's stiff-legged hop and landing.

generation_requirements:The initial frame's composition, including the empty plate and warm yellow lighting, is the absolute baseline and must not be altered; camera movement must logically originate from this exact viewpoint. | Enforce a strict 3D claymation aesthetic; surfaces must feature distinct handmade textures like thumbprints, press marks, and slight irregularities. | Motion must simulate physical stop-motion animation, incorporating precise joint articulation, cause-and-effect weight distribution, and a subtle step-by-step staccato rhythm rather than perfectly smooth CGI fluidity. | Under no circumstances should the character's limbs stretch, morph, or exhibit organic flesh-like distortion during movement. | Do not introduce photorealistic textures, sleek plastic surfaces, glowing particle effects, or any modern electronic devices into the environment.
```

<details><summary>中文译文</summary>

```text
# global_caption

core_caption:一段 10 秒的定格风格 3D 黏土动画：一个小黏土人在温馨的房间里寻找丢失的红球，最后发现它就在自己脚边，开场是一个空黏土盘子的特写。
format_and_structure:一部连续叙事短片，带动态跟拍和精确的构图调整，模仿手工定格动画那种有触感、一顿一顿的运动。
narrative_and_emotional_design:温暖、天真、轻松。情绪从突然惊讶，到笨手笨脚地寻找，再到轻微的失落，最后是开心的释然。
visual_design:起始画面确立了有触感的 3D 黏土动画美学：一个白边黏土盘子放在陶土色的台面上，由暖黄色的灯照亮。环境是粉蓝色墙壁、木地板和柔和的体积光。材质带有手工瑕疵，比如淡淡的指纹、小凹痕和不规整的边缘。
audio_design:欢快温暖的尤克里里和木琴背景音乐，叠加动画拟音，包括黏土脚步声、物体碰撞的闷响、滚球声和一声短促而生动的角色惊呼。没有对白。

continuity_requirements:在最初的镜头运动中，严格保持起始盘子和陶土台面的光线、颜色和质感。 | 黏土人必须保持一致的比例：又大又圆的头、小小的身体、黑点眼睛、黄色针织背心、蓝色短裤和红色鞋子。 | 角色动作必须表现出定格动画典型的僵硬、关节式的运动，完全避免 CGI 式的流畅变形或四肢拉伸。 | 红球和蓝纽扣在被拿起时，实体体积必须保持不变。

# reference_bank

## reference_bank1

reference_identifier:empty_plate_and_surface
reference_type:object
label:起始的空盘子
role:场景的视觉锚点和起点。
description:一个浅浅的、白色/淡蓝色调的黏土盘子，放在一块更大的陶土色黏土底座上。
appearance_or_design:厚实的黏土触感纹理，细微的凹痕，略不规整的边缘，被左上方的暖黄色光源照亮。

## reference_bank2

reference_identifier:clay_figure
reference_type:character
label:黏土人
role:寻找红球的主角。
description:一个笨拙但可爱的拟人黏土角色，比例夸张。
appearance_or_design:圆脑袋、小身体、短胳膊短腿、黑点眼睛、小鼻子、简单的嘴巴。身穿有质感的黄色针织风黏土背心、蓝色短裤和红色鞋子。表面能看到指纹纹理。

## reference_bank3

reference_identifier:red_ball
reference_type:object
label:红球
role:要找的丢失物品。
description:一个小小的、浑圆的黏土球。
appearance_or_design:亮红色黏土材质，带细微的哑光表面和轻微的表面瑕疵。

## reference_bank4

reference_identifier:blue_button
reference_type:object
label:蓝纽扣
role:寻找途中发现的干扰物。
description:一个扁平的圆形物体，像衣服纽扣。
appearance_or_design:粉蓝色黏土捏成的纽扣形状，中间有穿线孔。

## reference_bank5

reference_identifier:room_environment
reference_type:setting
label:温馨的黏土房间
role:动作发生的实体空间。
description:一个用黏土搭成的暖色微缩风房间。
appearance_or_design:有纹理的木地板、粉蓝色墙壁、一个摆满彩色黏土书的小书架，以及一盏投下柔和阴影的暖黄色台灯。

# shot_timeline

## shot_timeline1

shot_identifier:shot_01_discovery

time_range_seconds:0.0 | 2.0
scene_reference_identifier:room_environment
shot_caption:镜头从空盘子向上摇，露出吃了一惊的黏土人。
camera_lighting_and_composition:开头完全锁定在输入图像中盘子和暖光的构图上。镜头平滑上摇并稍微后拉，露出站在桌边的黏土人。体积暖光保持一致。
motion_and_physical_logic:黏土人低头看着盘子。黑点眼睛睁大，黏土嘴巴变成小小的“O”形，两只粗短的手飞快地捂到脸颊上。上半身向后一仰，做出僵硬的惊吓反应，重心移动而腿部不变形。

reference_identifiers:empty_plate_and_surface | clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_gasp

## shot_timeline2

shot_identifier:shot_02_search

time_range_seconds:2.0 | 5.0
scene_reference_identifier:room_environment
shot_caption:镜头跟着黏土人在房间里找东西，他笨手笨脚地碰到了一本书。
camera_lighting_and_composition:镜头向后移并横向摇动，跟着他走向书架的路线，保持中景。
motion_and_physical_logic:黏土人左右摇晃、笨拙地转移重心走着。他在书架旁蹲下，关节僵硬地活动。手不小心撞到一本黏土书，书向外倒。他赶紧伸手把书扶正，表现出有触感、有承重的物理效果。

reference_identifiers:clay_figure | room_environment

audio_event_identifiers:bgm_track | sfx_footsteps | sfx_book_thud

## shot_timeline3

shot_identifier:shot_03_false_hope

time_range_seconds:5.0 | 7.0
scene_reference_identifier:room_environment
shot_caption:黏土人脸部特写：他找到了蓝纽扣，一脸失望。
camera_lighting_and_composition:镜头迅速推近到黏土人的脸和上半身特写，聚焦在他的表情和手里的东西上。
motion_and_physical_logic:他拿着蓝纽扣，原本咧开的黏土笑容平滑地垮成了撇嘴。黏土眼皮眨了一下，然后僵硬地耸肩，肩膀直上直下地抬起又放下。他把纽扣放回画面外。

reference_identifiers:clay_figure | blue_button | room_environment

audio_event_identifiers:bgm_track

## shot_timeline4

shot_identifier:shot_04_found_it

time_range_seconds:7.0 | 9.0
scene_reference_identifier:room_environment
shot_caption:镜头后拉，黏土人转过身，发现滚过来的红球，兴奋地捡了起来。
camera_lighting_and_composition:镜头后拉到中全景，把地面空间收进画面。暖色台灯在木纹上投下长长的柔和阴影。
motion_and_physical_logic:黏土人以脚跟为轴转身。红球在地板上顺畅地滚来，符合摩擦力规律，轻轻撞上他的红鞋。他举起双臂，腿绷直地蹦了一下，短暂离地，然后迅速弯腰把球捞起来。

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track | sfx_ball_roll | sfx_hop_thud

## shot_timeline5

shot_identifier:shot_05_happy_ending

time_range_seconds:9.0 | 10.0
scene_reference_identifier:room_environment
shot_caption:黏土人坐在地板上抱着球，温暖地笑着，镜头推近。
camera_lighting_and_composition:缓慢、稳定地向坐着的黏土人推近。暖黄色灯光包裹着他的脸，突出指纹纹理。
motion_and_physical_logic:黏土人一屁股坐到地板上，盘起短腿。他把红球紧紧抱在胸前。嘴巴咧成一个大大的满足笑容，身体定格成安静开心的姿势，带着细微的模拟呼吸。

reference_identifiers:clay_figure | red_ball | room_environment

audio_event_identifiers:bgm_track

# audio_event_timeline

## audio_event_timeline1

audio_event_identifier:bgm_track
event_type:music

time_range_seconds:0.0 | 10.0
source_reference_identifier:room_environment
audio_caption:一段欢快、温暖、放松的纯音乐，尤克里里和木琴演奏轻快童趣的旋律。
synchronization_note:全片持续播放，奠定轻松的基调。

## audio_event_timeline2

audio_event_identifier:sfx_gasp
event_type:sound effect

time_range_seconds:1.0 | 1.5
source_reference_identifier:clay_figure
audio_caption:一声短促、可爱、清脆的吸气，表示惊讶。
synchronization_note:精确对上黏土人睁大眼睛、从盘子前后仰的时刻。

## audio_event_timeline3

audio_event_identifier:sfx_footsteps
event_type:sound effect

time_range_seconds:2.0 | 4.0
source_reference_identifier:clay_figure
audio_caption:实心黏土脚走在空心木地板上，轻快有节奏的啪嗒声。
synchronization_note:与黏土人从桌边摇摇摆摆走向书架的步伐同步。

## audio_event_timeline4

audio_event_identifier:sfx_book_thud
event_type:sound effect

time_range_seconds:4.2 | 4.8
source_reference_identifier:room_environment
audio_caption:沉甸甸的黏土物体撞上另一块黏土表面的轻闷响，随后是滑动摩擦声。
synchronization_note:与书倒下、黏土人双手接住并推回同步。

## audio_event_timeline5

audio_event_identifier:sfx_ball_roll
event_type:sound effect

time_range_seconds:7.0 | 7.5
source_reference_identifier:red_ball
audio_caption:沉甸甸的黏土球滚过木地板，连续而略不均匀的滚动声，以一声轻碰结束。
synchronization_note:与红球进入画面、撞上黏土人的鞋同步。

## audio_event_timeline6

audio_event_identifier:sfx_hop_thud
event_type:sound effect

time_range_seconds:8.0 | 8.5
source_reference_identifier:clay_figure
audio_caption:黏土落在木头上的两下轻响，随后是细微的摩擦声。
synchronization_note:与黏土人绷腿跳起和落地同步。

generation_requirements:起始帧的构图（包括空盘子和暖黄色灯光）是绝对基准，不得改动；镜头运动必须从这个确切视角合理地起步。 | 执行严格的 3D 黏土动画美学；表面必须有清晰的手工质感，比如指纹、按压痕和轻微的不规整。 | 运动必须模拟实体定格动画，包含精确的关节活动、有因果关系的重量分配，以及细微的一步一顿的节奏，而不是完美流畅的 CGI 动感。 | 任何情况下，角色的四肢在运动中都不得拉伸、变形或出现有机血肉式的扭曲。 | 不要在环境里引入照片级写实质感、光滑的塑料表面、发光粒子特效或任何现代电子设备。
```

</details>

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_001.txt) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · 每条提示词就是一个完整的示例文件，原样复制。</sub>

### 咖啡师放下杯子说一句话

JSON 写法：固定不变的和随时间变化的分开写，动作、运镜、台词都带时间码。

```text
{
  "global_layer": {
    "context": "A single continuous take inside a small corner cafe on a rainy afternoon.",
    "description": "A barista lowers a cup onto a saucer and speaks one line to the customer while the camera pushes in.",
    "aesthetics": {
      "style": "naturalistic documentary cinematography",
      "contrast": "low to moderate with open shadow detail",
      "saturation": "restrained true-to-life saturation",
      "color_scheme": "warm amber interior against cool grey window light",
      "mood_atmosphere": "calm and unhurried"
    },
    "audio_baseline": {
      "ambience": "steady rain against glass, low espresso machine hum, occasional cup clatter",
      "dialogue": {
        "language": "English",
        "speaker_tags": ["<subject 1>"]
      }
    },
    "objects_static": [
      {
        "object_id": "<object 1>",
        "description": "a white ceramic cup resting on a matching saucer",
        "shape_and_color": "rounded white cup holding a pale crema surface",
        "texture": "smooth glazed ceramic",
        "relative_size": "small, about one third the width of the barista's hand",
        "position": "on the wooden counter in the lower right third of frame",
        "orientation": "handle turned toward the customer"
      }
    ],
    "video_metadata": {
      "duration": 10.0,
      "aspect_ratio": "16:9"
    },
    "lighting_baseline": {
      "conditions": "soft overcast daylight through a large window with warm pendant fill",
      "direction": "key from the window at camera left, warm fill from overhead pendants",
      "shadows": "soft edged with retained detail",
      "source_consistency": "window and pendant sources hold the same intensity and color for the full clip"
    },
    "environment_baseline": {
      "background_setting": "a small cafe interior with a wooden counter, shelves of stacked cups, and a rain streaked window behind"
    },
    "alive_subjects_static": [
      {
        "subject_id": "<subject 1>",
        "description": "a barista working behind the counter",
        "position": "behind the counter at frame center",
        "orientation": "facing camera, angled slightly to frame right",
        "visual_attributes": {
          "gender": "female",
          "ethnicity": "East Asian",
          "age_group": "late twenties",
          "facial_features": "round face, dark eyes, hair tied back in a low bun",
          "clothing": "dark green apron over a white shirt with rolled sleeves",
          "appearance_details": "a thin silver ring on the right hand"
        }
      }
    ],
    "camera_cinematography": {
      "overall_camera_style": "single continuous slow push-in on a stabilized head",
      "default_depth_of_field": "shallow, the barista sharp and the shelves softly separated",
      "lens_focal_length": "50mm"
    }
  },
  "dynamic_layer": {
    "timeline_segments": [
      {
        "segment_basic_info": {
          "timestamp_range": "00:00.0-00:05.0",
          "segment_description": "The barista lowers the cup onto the saucer with both hands and releases it, and the camera begins a slow push-in.",
          "active_background": "rain runs down the window behind her in continuous vertical streaks",
          "camera_delta": {
            "focus": "held on the barista's hands and face",
            "camera_position": "chest height, one meter back from the counter edge",
            "composition": "medium shot, barista at center, cup in the lower right third",
            "camera_movement": {
              "type": "push-in",
              "direction": "forward along the lens axis",
              "intensity": "slow and even"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "the cup travels from her hands down onto the saucer and comes to rest level and full",
              "motion_detail": "a short controlled descent that settles without a wobble, the crema surface swaying once and flattening"
            },
            "spatial_position": {
              "location": "on the counter in the lower right third",
              "relative_size": "small",
              "orientation": "handle turned toward the customer"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "behind the counter at frame center",
              "relative_size": "upper body fills the central third",
              "orientation": "facing camera, shoulders square to the counter"
            },
            "action": {
              "primary_action": "setting the cup down and releasing it",
              "body_configuration": "both elbows tucked close, forearms lowering together, spine upright",
              "motion_detail": "fingers open away from the cup one at a time, hands withdraw to the counter edge and rest there",
              "interaction": "both hands hold the saucer rim, then leave it fully supported on the counter",
              "facial_expression": "eyes down on the cup, mouth relaxed"
            }
          }
        ],
        "text_render": [],
        "causal_events": [
          {
            "event_id": "event 1",
            "timestamp_range": "00:02.4-00:04.0",
            "trigger": "the barista releases the saucer",
            "effect_outcome": "the cup stays level on the counter and a thin ribbon of steam rises straight from the surface",
            "physics": "the saucer takes the full weight of the cup and the liquid surface returns to level"
          }
        ],
        "audio": {
          "dialogue_lines": [],
          "ambience_deltas": [
            {
              "timestamp_range": "00:00.0-00:05.0",
              "ambience": "rain and machine hum hold steady under a soft ceramic contact at the moment of placement"
            }
          ],
          "special_audio_events": [
            {
              "timestamp": "00:02.4",
              "sound_description": "a short soft ceramic tap as the cup meets the saucer",
              "visual_sync": "matches the frame where the cup base settles"
            }
          ]
        }
      },
      {
        "segment_basic_info": {
          "timestamp_range": "00:05.0-00:10.0",
          "segment_description": "The barista lifts her gaze to the customer, speaks one line, and holds a small closing smile as the push-in settles.",
          "active_background": "rain continues down the window at the same rate",
          "camera_delta": {
            "focus": "shifts from the cup to the barista's eyes and holds",
            "camera_position": "chest height, now half a meter from the counter edge",
            "composition": "medium close-up, barista at center, cup still visible in the lower right corner",
            "camera_movement": {
              "type": "push-in",
              "direction": "forward along the lens axis, decelerating to a stop",
              "intensity": "slowing to rest by the final second"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "the cup remains at rest on the saucer, still full",
              "motion_detail": "only the steam moves, drifting upward and thinning"
            },
            "spatial_position": {
              "location": "on the counter in the lower right corner",
              "relative_size": "small",
              "orientation": "handle turned toward the customer"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "behind the counter at frame center",
              "relative_size": "head and shoulders fill the central half",
              "orientation": "facing camera directly"
            },
            "action": {
              "primary_action": "looking up and speaking one line, then holding still",
              "body_configuration": "chin lifts, shoulders stay level, hands rest on the counter edge",
              "motion_detail": "gaze rises to camera, lips articulate the line, then the mouth closes into a small smile that holds",
              "interaction": "addresses the customer standing at the counter off camera",
              "facial_expression": "attentive, warming into a brief smile"
            }
          }
        ],
        "text_render": [],
        "causal_events": [],
        "audio": {
          "dialogue_lines": [
            {
              "timestamp": "00:05.6-00:07.4",
              "speaker": "<subject 1>",
              "text": "Careful, it's still very hot.",
              "delivery": "warm and low, unhurried, close to the microphone"
            }
          ],
          "ambience_deltas": [
            {
              "timestamp_range": "00:07.4-00:10.0",
              "ambience": "the machine hum drops away and the rain remains alone under the final hold"
            }
          ],
          "special_audio_events": []
        }
      }
    ]
  }
}
```

<details><summary>中文译文</summary>

```text
{
  "global_layer": {
    "context": "雨天下午，一家小咖啡馆角落里的一个连续长镜头。",
    "description": "一位咖啡师把杯子放到杯碟上，对顾客说一句话，同时镜头向前推近。",
    "aesthetics": {
      "style": "自然主义纪实摄影",
      "contrast": "低到中等反差，暗部细节通透",
      "saturation": "克制、忠实于现实的饱和度",
      "color_scheme": "温暖的琥珀色室内对比冷灰色的窗光",
      "mood_atmosphere": "平静、从容"
    },
    "audio_baseline": {
      "ambience": "雨点持续敲打玻璃，意式咖啡机低沉的嗡鸣，偶尔的杯子碰撞声",
      "dialogue": {
        "language": "英语",
        "speaker_tags": ["<subject 1>"]
      }
    },
    "objects_static": [
      {
        "object_id": "<object 1>",
        "description": "放在配套杯碟上的白色陶瓷杯",
        "shape_and_color": "圆润的白色杯子，盛着浅色油脂层（crema）",
        "texture": "光滑的上釉陶瓷",
        "relative_size": "小，大约是咖啡师手掌宽度的三分之一",
        "position": "画面右下三分之一处的木质吧台上",
        "orientation": "杯柄朝向顾客"
      }
    ],
    "video_metadata": {
      "duration": 10.0,
      "aspect_ratio": "16:9"
    },
    "lighting_baseline": {
      "conditions": "从大窗户透进来的柔和阴天光，加暖色吊灯补光",
      "direction": "主光来自画面左侧的窗户，暖色补光来自头顶吊灯",
      "shadows": "边缘柔和，保留细节",
      "source_consistency": "窗光和吊灯光源整段保持相同的强度和颜色"
    },
    "environment_baseline": {
      "background_setting": "小咖啡馆内部：木质吧台、摞着杯子的层架，后面是一扇挂着雨痕的窗户"
    },
    "alive_subjects_static": [
      {
        "subject_id": "<subject 1>",
        "description": "在吧台后面工作的咖啡师",
        "position": "画面中央的吧台后面",
        "orientation": "面向镜头，身体略向画面右侧偏",
        "visual_attributes": {
          "gender": "女性",
          "ethnicity": "东亚人",
          "age_group": "二十七八岁",
          "facial_features": "圆脸，深色眼睛，头发在脑后扎成低发髻",
          "clothing": "白衬衫（袖子挽起）外系深绿色围裙",
          "appearance_details": "右手戴一枚细银戒指"
        }
      }
    ],
    "camera_cinematography": {
      "overall_camera_style": "稳定云台上的单一连续缓慢推近",
      "default_depth_of_field": "浅景深，咖啡师清晰，层架柔和虚化分离",
      "lens_focal_length": "50mm"
    }
  },
  "dynamic_layer": {
    "timeline_segments": [
      {
        "segment_basic_info": {
          "timestamp_range": "00:00.0-00:05.0",
          "segment_description": "咖啡师双手把杯子放到杯碟上并松开，镜头开始缓慢推近。",
          "active_background": "雨水在她身后的窗户上连续成竖条往下淌",
          "camera_delta": {
            "focus": "保持对焦在咖啡师的手和脸上",
            "camera_position": "胸口高度，距吧台边缘一米",
            "composition": "中景，咖啡师居中，杯子在右下三分之一处",
            "camera_movement": {
              "type": "推近",
              "direction": "沿镜头光轴向前",
              "intensity": "缓慢而均匀"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "杯子从她手中落到杯碟上，平稳、满杯地停住",
              "motion_detail": "短促而克制地下落，落稳时不晃动，油脂层荡一下后归于平整"
            },
            "spatial_position": {
              "location": "吧台右下三分之一处",
              "relative_size": "小",
              "orientation": "杯柄朝向顾客"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:00.0-00:05.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "画面中央的吧台后面",
              "relative_size": "上半身占据中间三分之一",
              "orientation": "面向镜头，肩膀与吧台平行"
            },
            "action": {
              "primary_action": "放下杯子并松手",
              "body_configuration": "两肘收拢贴近身体，前臂一起下放，脊背挺直",
              "motion_detail": "手指一根根从杯子上松开，双手收回到吧台边缘停住",
              "interaction": "双手握住杯碟边沿，然后松开，让它完全稳放在吧台上",
              "facial_expression": "眼睛看着杯子，嘴角放松"
            }
          }
        ],
        "text_render": [],
        "causal_events": [
          {
            "event_id": "event 1",
            "timestamp_range": "00:02.4-00:04.0",
            "trigger": "咖啡师松开杯碟",
            "effect_outcome": "杯子在吧台上保持水平，一缕细细的热气从表面笔直升起",
            "physics": "杯碟承住杯子的全部重量，液面回到水平"
          }
        ],
        "audio": {
          "dialogue_lines": [],
          "ambience_deltas": [
            {
              "timestamp_range": "00:00.0-00:05.0",
              "ambience": "雨声和机器嗡鸣保持平稳，放杯瞬间底下有一声轻轻的陶瓷触碰"
            }
          ],
          "special_audio_events": [
            {
              "timestamp": "00:02.4",
              "sound_description": "杯子碰到杯碟时一声短促轻柔的陶瓷轻响",
              "visual_sync": "对上杯底落稳的那一帧"
            }
          ]
        }
      },
      {
        "segment_basic_info": {
          "timestamp_range": "00:05.0-00:10.0",
          "segment_description": "咖啡师抬眼看向顾客，说一句话，推镜停稳时保持一个浅浅的收尾微笑。",
          "active_background": "雨水以同样的速度继续顺着窗户往下流",
          "camera_delta": {
            "focus": "焦点从杯子移到咖啡师的眼睛并保持",
            "camera_position": "胸口高度，现在距吧台边缘半米",
            "composition": "中近景，咖啡师居中，杯子仍在右下角可见",
            "camera_movement": {
              "type": "推近",
              "direction": "沿镜头光轴向前，逐渐减速到停止",
              "intensity": "到最后一秒慢慢停住"
            }
          }
        },
        "objects": [
          {
            "object_id": "<object 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_objects": 1,
            "dynamic_state": {
              "state_change": "杯子在杯碟上保持不动，依然是满的",
              "motion_detail": "只有热气在动，向上飘散变淡"
            },
            "spatial_position": {
              "location": "吧台右下角",
              "relative_size": "小",
              "orientation": "杯柄朝向顾客"
            }
          }
        ],
        "alive_subjects": [
          {
            "subject_id": "<subject 1>",
            "timestamp": "00:05.0-00:10.0",
            "number_of_subjects": 1,
            "spatial_position": {
              "location": "画面中央的吧台后面",
              "relative_size": "头和肩膀占据中间一半画面",
              "orientation": "正面对着镜头"
            },
            "action": {
              "primary_action": "抬头说一句话，然后静止",
              "body_configuration": "下巴抬起，肩膀保持水平，手搭在吧台边缘",
              "motion_detail": "视线抬向镜头，嘴唇清楚地说出台词，然后嘴巴合成一个浅浅的微笑并保持",
              "interaction": "对着画面外站在吧台前的顾客说话",
              "facial_expression": "专注，逐渐暖成一个短暂的微笑"
            }
          }
        ],
        "text_render": [],
        "causal_events": [],
        "audio": {
          "dialogue_lines": [
            {
              "timestamp": "00:05.6-00:07.4",
              "speaker": "<subject 1>",
              "text": "Careful, it's still very hot.（小心，还很烫。）",
              "delivery": "温和低声、不急不缓，贴近麦克风"
            }
          ],
          "ambience_deltas": [
            {
              "timestamp_range": "00:07.4-00:10.0",
              "ambience": "机器嗡鸣退去，最后的定格里只剩雨声"
            }
          ],
          "special_audio_events": []
        }
      }
    ]
  }
}
```

</details>

<sub>[MAGI-2 preview sample prompts](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/assets/sample_enhanced_t2v.json) · [Apache-2.0](https://github.com/SandAI-org/MAGI-2-preview/blob/f68a0f9bbccbea56e0177a9bd912abc3b18ffe61/LICENSE) · 每条提示词就是一个完整的示例文件，原样复制。</sub>

## CogVideoX

### 蝴蝶纷飞的花园、喷泉与木椅

按远近分层写场景：飞舞的蝴蝶、后面的喷泉、树荫下静止的木椅。

```text
A garden comes to life as a kaleidoscope of butterflies flutters amidst the blossoms, their delicate wings casting shadows on the petals below. In the background, a grand fountain cascades water with a gentle splendor, its rhythmic sound providing a soothing backdrop. Beneath the cool shade of a mature tree, a solitary wooden chair invites solitude and reflection, its smooth surface worn by the touch of countless visitors seeking a moment of tranquility in nature's embrace.
```

<details><summary>中文译文</summary>

```text
花园活了过来：万花筒般的蝴蝶在花丛中翩翩飞舞，纤薄的翅膀在下方花瓣上投下影子。背景里，一座宏伟的喷泉以轻柔的气势倾泻水流，有节奏的水声构成舒缓的衬底。一棵大树的阴凉下，一把孤零零的木椅邀人独处沉思，光滑的椅面被无数来此寻找片刻宁静的访客磨得发亮。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L5) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/cf5953ea-96d3-48fd-9907-c4708752c714)</sub>

### 宇航员在火星上与外星人握手

先定一个清楚的核心动作（握手），再把火箭和天空摆在周围。

```text
A suited astronaut, with the red dust of Mars clinging to their boots, reaches out to shake hands with an alien being, their skin a shimmering blue, under the pink-tinged sky of the fourth planet. In the background, a sleek silver rocket, a beacon of human ingenuity, stands tall, its engines powered down, as the two representatives of different worlds exchange a historic greeting amidst the desolate beauty of the Martian landscape.
```

<details><summary>中文译文</summary>

```text
一名穿着宇航服的宇航员，靴子上沾着火星的红色尘土，在第四颗行星泛粉的天空下，伸手与一位皮肤闪着蓝光的外星生命握手。背景里，一枚光滑的银色火箭象征着人类的智慧，高高矗立，发动机已经熄火；两个世界的代表在荒凉而美丽的火星地貌中完成了历史性的问候。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L9) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/c182f606-8f8c-421d-b414-8487070fcfcb)</sub>

### 夕阳海边作画的老人

用风吹银发、衬衫鼓起、茶冒热气这些细节，让坐着的人物也有动感。

```text
An elderly gentleman, with a serene expression, sits at the water's edge, a steaming cup of tea by his side. He is engrossed in his artwork, brush in hand, as he renders an oil painting on a canvas that's propped up against a small, weathered table. The sea breeze whispers through his silver hair, gently billowing his loose-fitting white shirt, while the salty air adds an intangible element to his masterpiece in progress. The scene is one of tranquility and inspiration, with the artist's canvas capturing the vibrant hues of the setting sun reflecting off the tranquil sea.
```

<details><summary>中文译文</summary>

```text
一位神情安详的老先生坐在水边，身旁放着一杯冒热气的茶。他手握画笔，全神贯注地在一块支在风化小桌上的画布上画油画。海风拂过他的银发，轻轻鼓起他宽松的白衬衫，咸咸的空气为这幅正在创作的杰作添上一丝无形的韵味。画面宁静而富有灵感，画布上捕捉着夕阳在平静海面上映出的绚丽色彩。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L11) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/7db2bbce-194d-434d-a605-350254b6c298)</sub>

### 酒吧紫光里的沉思特写

人像短公式：有色主光、一个细微动作、虚化背景。

```text
In a dimly lit bar, purplish light bathes the face of a mature man, his eyes blinking thoughtfully as he ponders in close-up, the background artfully blurred to focus on his introspective expression, the ambiance of the bar a mere suggestion of shadows and soft lighting.
```

<details><summary>中文译文</summary>

```text
昏暗的酒吧里，紫色的光洒在一个成熟男人的脸上，他若有所思地眨着眼睛，特写镜头；背景被有意虚化，聚焦他内省的神情，酒吧的氛围只剩下若隐若现的阴影和柔光。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L13) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/62b01046-8cab-44cc-bd45-4d965bb615ec)</sub>

### 戴墨镜的金毛冲向镜头

用相对镜头的方式写运动：狗从远处跑来，在画面里越来越大。

```text
A golden retriever, sporting sleek black sunglasses, with its lengthy fur flowing in the breeze, sprints playfully across a rooftop terrace, recently refreshed by a light rain. The scene unfolds from a distance, the dog's energetic bounds growing larger as it approaches the camera, its tail wagging with unrestrained joy, while droplets of water glisten on the concrete behind it. The overcast sky provides a dramatic backdrop, emphasizing the vibrant golden coat of the canine as it dashes towards the viewer.
```

<details><summary>中文译文</summary>

```text
一只戴着时髦黑色墨镜的金毛寻回犬，长毛在风中飘动，在刚下过小雨的屋顶露台上欢快地奔跑。画面从远处开始，狗狗活力十足地蹦跳着冲向镜头、身影越来越大，尾巴尽情摇摆，身后的水泥地上水珠闪闪发亮。阴天的天空作为富有戏剧感的背景，衬得它金色的皮毛格外鲜亮。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L15) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/d78e552a-4b3f-4b81-ac3f-3898079554f6)</sub>

### 柳岸湖面上的天鹅

用摇摆、滑行、涟漪这类轻柔动词拼出安静的自然镜头。

```text
On a brilliant sunny day, the lakeshore is lined with an array of willow trees, their slender branches swaying gently in the soft breeze. The tranquil surface of the lake reflects the clear blue sky, while several elegant swans glide gracefully through the still water, leaving behind delicate ripples that disturb the mirror-like quality of the lake. The scene is one of serene beauty, with the willows' greenery providing a picturesque frame for the peaceful avian visitors.
```

<details><summary>中文译文</summary>

```text
阳光灿烂的日子里，湖岸边排列着一行柳树，细长的枝条在微风中轻轻摇摆。平静的湖面映出清澈的蓝天，几只优雅的天鹅在静水中缓缓滑过，身后留下细细的涟漪，打破了镜面般的湖水。画面宁静优美，翠绿的柳树为这些安详的水鸟构成了一幅如画的边框。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L17) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/30894f12-c741-44a2-9e6e-ddcacc231e5b)</sub>

### 昏暗婴儿房里哄睡的母亲

暖色夜灯和挂饰投影定下情绪；香味、嗓音这类描写在画面里是看不见的。

```text
A Chinese mother, draped in a soft, pastel-colored robe, gently rocks back and forth in a cozy rocking chair positioned in the tranquil setting of a nursery. The dimly lit bedroom is adorned with whimsical mobiles dangling from the ceiling, casting shadows that dance on the walls. Her baby, swaddled in a delicate, patterned blanket, rests against her chest, the child's earlier cries now replaced by contented coos as the mother's soothing voice lulls the little one to sleep. The scent of lavender fills the air, adding to the serene atmosphere, while a warm, orange glow from a nearby nightlight illuminates the scene with a gentle hue, capturing a moment of tender love and comfort.
```

<details><summary>中文译文</summary>

```text
一位中国母亲身披柔和粉彩色长袍，在婴儿房宁静角落的舒适摇椅里轻轻地前后摇晃。昏暗的卧室里，天花板上垂挂着童趣的旋转挂饰，在墙上投下跳动的影子。她的宝宝裹在精致的花纹毯子里，靠在她胸前，先前的哭声已变成满足的咿呀声，母亲轻柔的嗓音正哄着小家伙入睡。空气中弥漫着薰衣草香，增添了安宁气息，旁边夜灯暖橙色的光柔柔照亮画面，记录下一个温柔、有爱和安心的瞬间。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L19) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/926575ca-7150-435b-a0ff-4900a963297b)</sub>

### 蓝地毯上航行的玩具船

点明地毯在扮演大海，室内静物就变成了一场冒险。

```text
A detailed wooden toy ship with intricately carved masts and sails is seen gliding smoothly over a plush, blue carpet that mimics the waves of the sea. The ship's hull is painted a rich brown, with tiny windows. The carpet, soft and textured, provides a perfect backdrop, resembling an oceanic expanse. Surrounding the ship are various other toys and children's items, hinting at a playful environment. The scene captures the innocence and imagination of childhood, with the toy ship's journey symbolizing endless adventures in a whimsical, indoor setting.
```

<details><summary>中文译文</summary>

```text
一艘精致的木制玩具船，桅杆和船帆雕刻繁复，在一块模仿海浪的厚绒蓝地毯上平稳滑行。船身漆成浓郁的棕色，开着小小的窗户。柔软有纹理的地毯是绝佳背景，好像一片海洋。船周围散落着各种其他玩具和儿童用品，暗示这是一个游戏环境。画面捕捉了童年的天真和想象力，玩具船的旅程象征着在这个奇幻室内场景里无尽的冒险。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L25) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/ea3af39a-3160-4999-90ec-2f7863c5b0e9)</sub>

### 喷画小鸟的街头艺术家

短提示词也把谁、穿什么、在哪、拿什么、做什么交代齐了。

```text
A street artist, clad in a worn-out denim jacket and a colorful bandana, stands before a vast concrete wall in the heart, holding a can of spray paint, spray-painting a colorful bird on a mottled wall.
```

<details><summary>中文译文</summary>

```text
一位街头艺术家穿着旧牛仔外套、戴着彩色头巾，站在市中心一面巨大的水泥墙前，手握喷漆罐，在斑驳的墙上喷画一只彩色的鸟。
```

</details>

<sub>[CogVideo gallery prompts](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/resources/galary_prompt.md?plain=1#L29) · [Apache-2.0](https://github.com/zai-org/CogVideo/blob/7a1af7154511e0ce4e4be8d62faa8c5e5a3532d2/LICENSE) · 提示词原样复制，只去掉了列表序号。 · [▶ 官方样片](https://github.com/user-attachments/assets/941d6661-6a8d-4a1b-b912-59606f0b2841)</sub>

### 复古白色 SUV 扬尘爬山路

先把机位固定在车后，再围着这个视角写土路、树和天空。

```text
The camera follows behind a white vintage SUV with a black roof rack as it speeds up a steep dirt road surrounded by pine trees on a steep mountain slope, dust kicks up from it’s tires, the sunlight shines on the SUV as it speeds along the dirt road, casting a warm glow over the scene. The dirt road curves gently into the distance, with no other cars or vehicles in sight. The trees on either side of the road are redwoods, with patches of greenery scattered throughout. The car is seen from the rear following the curve with ease, making it seem as if it is on a rugged drive through the rugged terrain. The dirt road itself is surrounded by steep hills and mountains, with a clear blue sky above with wispy clouds.
```

<details><summary>中文译文</summary>

```text
镜头跟在一辆带黑色车顶行李架的白色复古 SUV 后面，它沿着陡峭山坡上松树环绕的土路飞快爬升，车轮扬起尘土，阳光照在飞驰的 SUV 上，给整个画面镀上暖光。土路缓缓弯向远方，看不到其他车辆。路两旁是红杉，夹杂着一片片绿植。从车后方看去，车子轻松过弯，像是在崎岖地形上越野。土路周围是陡峭的丘陵和群山，上方是飘着薄云的清澈蓝天。
```

</details>

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L70) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · 提示词原样取自 CogVideoX-2b 模型卡（只去掉一条开头的空格）；GitHub 画廊里已收录的不再重复。© 智谱 AI，Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/9de41efd-d4d1-4095-aeda-246dd834e91d)</sub>

### 废墟城市里小女孩的特写

一句交代废墟，剩下全写脸和眼神，特写的情绪就出来了。

```text
In the haunting backdrop of a war-torn city, where ruins and crumbled walls tell a story of devastation, a poignant close-up frames a young girl. Her face is smudged with ash, a silent testament to the chaos around her. Her eyes glistening with a mix of sorrow and resilience, capturing the raw emotion of a world that has lost its innocence to the ravages of conflict.
```

<details><summary>中文译文</summary>

```text
在一座饱受战火的城市里，废墟和残垣讲述着毁灭的故事，一个动人的特写对准了一个小女孩。她脸上沾着灰烬，无声地见证着周围的混乱。她的眼里闪着悲伤与坚韧，定格下一个在战争中失去纯真的世界最真实的情绪。
```

</details>

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L82) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · 提示词原样取自 CogVideoX-2b 模型卡（只去掉一条开头的空格）；GitHub 画廊里已收录的不再重复。© 智谱 AI，Apache-2.0。 · [▶ 官方样片](https://github.com/user-attachments/assets/938529c4-91ae-4f60-b96b-3c3947fa63cb)</sub>

### 竹林里弹吉他的熊猫

主角、小观众、光线、背景，各用一句话交代清楚。

```text
A panda, dressed in a small, red jacket and a tiny hat, sits on a wooden stool in a serene bamboo forest. The panda's fluffy paws strum a miniature acoustic guitar, producing soft, melodic tunes. Nearby, a few other pandas gather, watching curiously and some clapping in rhythm. Sunlight filters through the tall bamboo, casting a gentle glow on the scene. The panda's face is expressive, showing concentration and joy as it plays. The background includes a small, flowing stream and vibrant green foliage, enhancing the peaceful and magical atmosphere of this unique musical performance.
```

<details><summary>中文译文</summary>

```text
一只穿着红色小外套、戴着小帽子的熊猫坐在宁静竹林里的木凳上。它毛茸茸的爪子拨弄一把迷你木吉他，弹出轻柔悦耳的旋律。旁边几只熊猫围过来好奇地看，有的还跟着节奏拍手。阳光从高高的竹子间洒下，给画面蒙上柔和的光。熊猫表情生动，弹奏时显得专注又开心。背景里有一条小溪和鲜绿的枝叶，让这场独特的演奏更显宁静又梦幻。
```

</details>

<sub>[CogVideoX-2b model card](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/README.md?code=true#L222) · [Apache-2.0](https://huggingface.co/zai-org/CogVideoX-2b/blob/1137dacfc2c9c012bed6a0793f4ecf2ca8e7ba01/LICENSE) · 提示词原样取自 CogVideoX-2b 模型卡（只去掉一条开头的空格）；GitHub 画廊里已收录的不再重复。© 智谱 AI，Apache-2.0。</sub>

## Open-Sora

### 嘉年华里忧郁的赛博朋克特写

一个半身镜头里同时写情绪、肢体语言、背景和轻微的摇移变焦。

```text
Imagine a cyberpunk close-up shot capturing the upper body of a character with an melancholic demeanor. The subject is gesturing with one hand while shaking the head, showcasing natural body language. The background features a vibrant carnival, complementing the character's pose. The lighting is dim and moody, emphasizing the contours of their face and upper body. The camera subtly pans or zooms, drawing attention to the harmony between expression, posture, and setting.
```

<details><summary>中文译文</summary>

```text
想象一个赛博朋克风格的特写镜头，拍摄一个神情忧郁的角色的上半身。主体一边摇头一边用一只手比划，展现自然的肢体语言。背景是热闹的嘉年华，衬托角色的姿态。光线昏暗、情绪浓重，突出脸部和上半身的轮廓。镜头轻微摇移或变焦，引导观众注意表情、姿态和环境之间的和谐。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 山路疾驰的红色跑车

汽车广告配方：主体与速度、车身反光、镜头摇移，最后写氛围和金色光线。

```text
A sleek red sports car speeds through a winding mountain road, its engine roaring against the backdrop of towering snow-capped peaks. The sunlight glints off the polished surface, creating dazzling reflections. The camera pans to capture the lush greenery surrounding the road. The atmosphere is exhilarating, with a cinematic style emphasizing speed and adventure. The lighting is golden, suggesting early morning or late afternoon.
```

<details><summary>中文译文</summary>

```text
一辆线条流畅的红色跑车在蜿蜒的山路上疾驰，引擎轰鸣，背景是高耸的雪峰。阳光在锃亮的车身上闪耀，形成炫目的反光。镜头摇移，拍下公路两旁郁郁葱葱的植被。氛围令人兴奋，电影感风格，强调速度与冒险。光线是金色的，像清晨或傍晚。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L3) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 保温灯下挤成一团的小鸡

用叽叽叫、互相依偎、稻草这些小细节撑起动物特写。

```text
A group of fluffy baby chicks huddle together under a heat lamp in a rustic barn. Their soft peeping fills the air as they nudge each other for warmth. The wooden floor beneath them is strewn with straw, and the gentle light creates a cozy, heartwarming atmosphere. The video captures their tiny, detailed movements in a close-up, realistic style.
```

<details><summary>中文译文</summary>

```text
一群毛茸茸的小鸡挤在乡村谷仓的保温灯下。它们互相依偎取暖，空气里满是轻柔的叽叽声。脚下的木地板铺着稻草，柔和的灯光营造出温馨暖心的氛围。视频以写实的特写风格记录它们细小入微的动作。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L4) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 黑白影像里空剧院的钢琴家

先定黑白胶片感，再用亮着的钢琴和破败的剧场做对比。

```text
A black-and-white film of a pianist playing in an empty theater. His fingers move deftly across the keys, the music echoing in the large, empty hall. Dust motes float in the air, caught in the faint light streaming through the high windows. The grand piano gleams under the spotlight, contrasting with the decaying seats and peeling walls. The atmosphere is haunting and nostalgic.
```

<details><summary>中文译文</summary>

```text
一部黑白影片：一位钢琴家在空荡荡的剧院里弹琴。他的手指在琴键上灵巧地移动，琴声在宽敞空旷的大厅里回荡。尘埃在空中漂浮，被高窗透进来的微光照亮。三角钢琴在聚光灯下闪着光泽，与破败的座椅和剥落的墙壁形成对比。氛围幽深而怀旧。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L5) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 发光蒸汽撞上石墙

一句话的特效素材：一种物质、一次撞击、一种消散方式。

```text
A wave of glowing steam crashes into a stone wall, the vapor hissing and swirling as it dissipates.
```

<details><summary>中文译文</summary>

```text
一股发光的蒸汽巨浪撞上石墙，水汽嘶嘶作响、打着旋消散开去。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L6) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 番茄在沙拉酱瀑布上冲浪

荒诞美食喜剧：点明冲浪板和地形，再要求夸张动作和 3D 动画感。

```text
A tomato surfing on a piece of lettuce down a waterfall of ranch dressing, with exaggerated surfing moves and creamy wave effects to highlight the 3D animated fun.
```

<details><summary>中文译文</summary>

```text
一个番茄踩着一片生菜，沿着牧场沙拉酱的瀑布冲浪，用夸张的冲浪动作和奶油般的浪花效果突出 3D 动画的趣味。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L7) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 街头长椅上拉小提琴的熊猫

一个表演者加一群有反应的观众，画面既有焦点又有背景动静。

```text
A cheerful panda on a bustling city street, casually playing a violin while sitting on a bench. People passing by stop to enjoy the impromptu performance, and a group of children dance around, clapping their hands to the upbeat tempo. The panda’s paws move swiftly, creating a lively tune that brings a sense of joy and energy to the urban scene.
```

<details><summary>中文译文</summary>

```text
热闹的城市街道上，一只开心的熊猫坐在长椅上，随意地拉着小提琴。路过的人停下来欣赏这场即兴表演，一群孩子围着跳舞，跟着欢快的节奏拍手。熊猫的爪子灵活地移动，拉出活泼的曲调，给城市街景带来欢乐和活力。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L8) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 异星山壁上的水晶城

三句话搭出一个世界：建筑结构、流动的光、光从哪里来。

```text
A shimmering, crystalline city built into the side of a massive mountain on a distant planet. Waterfalls of liquid light cascade down the cliffs, with hovering bridges connecting the structures. The entire city glows as it absorbs energy from the planet’s core.
```

<details><summary>中文译文</summary>

```text
一座闪着微光的水晶城市，建在遥远星球上一座巨大山峰的侧面。液态光形成的瀑布沿悬崖倾泻而下，悬浮桥梁连接着建筑。整座城市因吸收星球核心的能量而发光。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/example.csv?plain=1#L9) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

### 农场泥塘里扑腾的猪

图生视频：先复述首帧内容，再加水花和涟漪制造运动。

```text
A plump pig wallows in a muddy pond on a rustic farm, its pink snout poking out as it snorts contentedly. The camera captures the pig's playful splashes, sending ripples through the water under the midday sun. Wooden fences and a red barn stand in the background, framed by rolling green hills. The pig's muddy coat glistens in the sunlight, showcasing the simple pleasures of its carefree life.
```

<details><summary>中文译文</summary>

```text
乡村农场里，一头圆滚滚的猪在泥塘里打滚，粉色的鼻子探出水面，满足地哼哼着。镜头捕捉猪嬉戏时溅起的水花，正午阳光下水面泛起一圈圈涟漪。背景里是木栅栏和一座红色谷仓，四周是起伏的青山。猪沾满泥巴的皮毛在阳光下发亮，展现了它无忧无虑生活中的简单快乐。
```

</details>

<sub>[Open-Sora example prompts](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/assets/texts/i2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/hpcaitech/Open-Sora/blob/7ad6a96a135feb81f755c84fb391818718f6beb2/LICENSE) · 提示词原样取自 example.csv 和 i2v.csv 的单元格。</sub>

## Step-Video

### 一次运球过人加跳投

结尾限定只拍这一个投篮动作，避免几秒的视频塞进太多内容。

```text
篮球运动员运球过人，跳起投篮，篮球飞入篮筐，运动员庆祝进球。画面只专注于这一个投篮动作。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L2) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000001.mp4)</sub>

### 大火翻炒到装盘

美食视频结构：食材、炒勺特写、淋酱慢镜头、成品定格。

```text
展示厨师用大火炒菜的场景，食材有青菜、红椒、肉片等。特写炒勺翻炒时食材的色泽与油光，锅边飘出热气。慢镜头展示淋酱油或调味料的瞬间，最后定格在一道色香味俱全的成品热炒盘。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L13) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000012.mp4)</sub>

### 金门大桥推近、穿桥、拉远

把缓慢推近、桥下滑过、拉远全景连成一条运镜路线。

```text
从远处缓慢推近，金门大桥红色的雄伟桥身在晨雾或夕阳下格外显眼。桥下的海水缓缓流动，偶尔有帆船经过，镜头平稳地从桥底滑过，展现其宏伟的结构，直至镜头缓慢拉远，将桥梁与海湾景观尽收眼底。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L30) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000029.mp4)</sub>

### 雄狮潜行后扑击

按走、停、盯、扑分拍写行为，捕猎的张力才能一步步攒起来。

```text
一只狮子在广袤的草原上缓慢前行，阳光洒在它的鬃毛上。它停下脚步，盯着前方的猎物，随后突然跃起，飞奔向猎物。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L36) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000035.mp4)</sub>

### 踩在倒映星空的沙漠上

一条反常设定加一个因果：每走一步，脚下的星星像水纹一样散开。

```text
无尽的沙漠中，地面像镜子一样清晰地倒映着星空，仿佛天地逆转。每当主角走过时，脚下的星星会如水纹般散开，营造出一种梦幻的效果。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L72) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000071.mp4)</sub>

### 一镜到底的清晨街道

明确要求一个连续镜头、没有剪辑痕迹，并列出画面里该动的东西。

```text
一个平静的早晨，镜头从街道的一端缓慢地移动，捕捉行人、车辆的自然运动。行人穿过街道，咖啡店外有人交谈，所有细节都在同一个连续镜头中，毫无剪辑痕迹，观众仿佛亲历其中。（场景：城市街道）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L106) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000105.mp4)</sub>

### 快切健身房蒙太奇

直接指挥剪辑：在器械、鞋子特写和表情之间快速切换，做出节奏感。

```text
镜头在每个锻炼动作间快速切换。举重、跑步机上的汗水飞溅、快速的俯卧撑，交替出现的短促镜头让观众感受到强烈的节奏和能量。画面在锻炼器材、运动鞋特写和人物表情之间不断切换，强化了紧张感。（场景：健身房锻炼）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L108) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000107.mp4)</sub>

### 跳水水花瞬间定格

用定格做收尾，让每颗水珠和人物姿势都看得清。

```text
人物跳入泳池的瞬间，水花四溅，突然定格在空中。观众可以仔细欣赏每滴水珠和人物的姿势，定格画面让这一刻永恒。（场景：人物跳入水中的瞬间）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L112) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000111.mp4)</sub>

### 城市广场从白天到黑夜的延时

延时写法：把天色变化顺序和亮灯时刻写出来。

```text
广场上的人群和交通快速流动，日落时天空的色彩从明亮到橙红再到深蓝。时间流逝，城市从白天进入夜晚，城市的灯光点亮，整个过程无缝连接，呈现出城市的活力。（场景：繁忙的城市广场）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L113) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000112.mp4)</sub>

### 第一人称穿行林间小路

靠树枝擦身、落叶声和视角自然摇晃，拿到手持第一人称感。

```text
观众以第一人称视角走在森林的小径上，树枝从身边擦过，地上的落叶发出沙沙的声音。视角自然摇晃，仿佛观众自己正在行走，带来沉浸式的体验。（场景：穿越森林的小路）
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L114) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000113.mp4)</sub>

### 霓虹老街上的 50 年代轿车

年代感靠成套细节堆出来：车型、霓虹招牌、砖瓦、服装和夕阳。

```text
一辆经典的50年代轿车行驶在老式小镇街道上，夕阳照耀，橘黄色的光洒在复古的霓虹灯招牌和砖瓦建筑上，街边行人穿着复古服饰，背景有微微闪烁的霓虹灯。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L117) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000116.mp4)</sub>

### 墙上涂鸦在行人身后活过来

跟拍中让背景壁画不断变化，不用切镜头就有特效。

```text
街道两旁的墙上布满了涂鸦和壁画，行人走过时，涂鸦中的图案仿佛在他们背后活了过来。镜头跟随他们的步伐，墙上的艺术作品不断变化，呈现出一种街头与艺术交融的动态画面。
```

<sub>[Step-Video-T2V-Eval benchmark](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/benchmark/Step-Video-T2V-Eval?plain=1#L125) · [MIT](https://github.com/stepfun-ai/Step-Video-T2V/blob/675e08c0dd08aaf60b4da1a2ce57e9bd0d8af31c/LICENSE) · 中文提示词原样复制，每条对应评测文件的一行。 · [▶ 官方样片](https://huggingface.co/datasets/stepfun-ai/Step-Video-T2V-Eval/resolve/cc13d0f2674d0f2b08dd1d7a3896675c4d77c5bc/00000124.mp4)</sub>

## Kandinsky Video

### 霓虹城市上空引雷的石头武士

先写画面，再用 Audio 一段列全声音，最后明确不要对白和文字。

```text
cinematic shot: a giant stone samurai on a stormy cliff above a neon city opens glowing golden eyes and raises a katana. Blue lightning strikes the blade, creating a massive shockwave through the clouds. The camera rapidly pulls back from a low angle. Photorealistic, epic scale, dark blue and gold lighting, rain, sparks, volumetric lightning, blockbuster quality. Audio: heavy rain, deep thunder, metallic sword hum, rising brass and choir, electrical crackle, perfectly synchronized lightning impact, sub-bass shockwave. No dialogue, text, or logos.
```

<details><summary>中文译文</summary>

```text
电影感镜头：一尊巨大的石头武士矗立在霓虹城市上方风暴笼罩的悬崖上，睁开发着金光的眼睛，举起武士刀。蓝色闪电劈中刀刃，在云层中激起巨大的冲击波。镜头从低角度快速后拉。照片级写实，史诗级规模，深蓝与金色光效，雨、火花、体积闪电，大片质感。音频：大雨、深沉雷声、金属刀鸣、渐强的铜管与合唱、电流噼啪声、与画面完美同步的雷击冲击声、超低音冲击波。不要对白、文字或标志。
```

</details>

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/FastKandinsky-6.0-Pro-NVPF4-QAD/blob/4b242f55cf823b25c5812d70fd9a36c6d445e318/README.md?code=true#L66) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 金币堆上醒来的红龙

图生视频：写画面接下来发生什么，配一个缓慢推近和对应音效。

```text
cinematic shot: a red dragon wakes on a mound of gold coins in a sunlit cave, slowly unfolds its wings and lowers its head toward the glowing stream below. Coins slide and clink down the pile as the dragon shifts its weight. The camera slowly pushes in toward the dragon's eyes. Photorealistic, fantasy, warm golden light, drifting dust motes, lush cave flowers. Audio: deep rumbling breath, leathery wing flaps, clinking coins, trickling water, distant echoing roar. No dialogue, text, or logos.
```

<details><summary>中文译文</summary>

```text
电影感镜头：一条红龙在阳光照入的洞穴里从金币堆上醒来，缓缓展开翅膀，低头朝向下方发光的溪流。龙挪动身体时，金币顺着钱堆滑落、叮当作响。镜头缓缓推向龙的眼睛。照片级写实，奇幻风格，温暖的金色光线，飘浮的尘埃，茂盛的洞穴花朵。音频：低沉轰鸣的呼吸、皮质翅膀扑动、金币碰撞声、潺潺水声、远处回荡的龙吼。不要对白、文字或标志。
```

</details>

<sub>[Kandinsky 6.0 examples](https://huggingface.co/kandinskylab/Kandinsky-6.0-Pro-distill-5s-Diffusers/blob/80d5e6c7f646c5f512b684e2da0765618d805894/README.md?code=true#L94) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 雨林里互相梳羽的两只金刚鹦鹉

工作流里另配一条声音描述：响亮的鹦鹉叫声、羽毛和树叶的沙沙声、热闹的雨林环境音和远处的鸟鸣虫声。

```text
Two scarlet macaws with brilliant red, yellow and blue feathers perch on a mossy branch in a lush tropical rainforest. One spreads its wings wide and flaps them, then both turn their heads and gently preen each other. Bright sunlight streams through the dense green canopy, lighting up the saturated plumage and the glistening wet leaves, while vivid orange and magenta tropical flowers bloom around the branch. Vibrant colors, sharp detail, cinematic nature documentary shot with shallow depth of field.
```

<details><summary>中文译文</summary>

```text
两只羽色鲜艳的绯红金刚鹦鹉，红、黄、蓝三色羽毛，栖在茂密热带雨林里一根长满青苔的树枝上。其中一只张开双翅扑扇，然后两只都转过头，轻轻为对方梳理羽毛。明亮的阳光穿过浓密的绿色树冠，照亮饱和的羽色和湿润闪光的叶子，树枝周围开着鲜艳的橙色和洋红色热带花朵。色彩鲜明，细节锐利，电影感自然纪录片镜头，浅景深。
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Text%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 女子说一句话后转头看窗外

台词放进 &lt;S>…&lt;E>；另配声音描述：清晰自然的女声、安静的室内环境音、不要音乐。

```text
A cinematic close-up of a young adult woman in soft daylight. She looks into the camera and clearly says <S>Look there!<E>, her lips moving naturally with the words. After finishing the line, she smoothly turns her head to look toward the window beside her. Her hair moves naturally with the turn. She finishes with a warm smile, looking out of the window. Clearly visible, relaxed movement. Static camera, continuous shot.
```

<details><summary>中文译文</summary>

```text
一个电影感特写：柔和日光下的一位年轻成年女性。她看向镜头，清楚地说 <S>Look there!<E>（看那儿！），嘴唇随台词自然开合。说完后，她流畅地转头望向身旁的窗户，头发随转头自然摆动。最后她望着窗外，露出温暖的笑容。动作清晰可见、放松自然。固定机位，连续镜头。
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/comfyui/example_workflows/Kandinsky%206.0%20Image%20to%20Video%2BAudio.json#L107) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 猫转头对镜头打招呼

最小的开口说话模板：先写动作链，再把台词包进 &lt;S>…&lt;E>。

```text
A cat is lying on a mat, turns toward the camera, opens its mouth and says <S>Hello<E>
```

<details><summary>中文译文</summary>

```text
一只猫趴在垫子上，转头看向镜头，张嘴说 <S>Hello<E>（你好）
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/README.md?plain=1#L65) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

### 在首尾两帧之间走向门口

给了首尾两张图，提示词只要说清两帧之间怎么动。

```text
The person walks toward the doorway.
```

<details><summary>中文译文</summary>

```text
这个人朝门口走去。
```

</details>

<sub>[Kandinsky 6.0 examples](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/docs/generation_modes.md?plain=1#L86) · [MIT](https://github.com/kandinskylab/kandinsky-6/blob/5b62392c2c71f354238b4fbd748cd732cb45a303/LICENSE) · 提示词原样复制。001-002 来自 Hugging Face 模型卡（同样标注 MIT），003-006 来自 GitHub 仓库。002 在模型卡示例代码里分多行书写，这里已拼接。</sub>

## SANA-Video

### 后厨里主厨和副厨一问一答

两个镜头、切换带时间点；台词放进 &lt;d> 标签，并绑定说话人和嗓音。

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a medium shot frames a busy restaurant kitchen with steel counters and copper pans, where a head chef in his fifties with a white chef's jacket and a neat grey beard tastes a sauce from a wooden spoon, and the head chef with a deep, gravelly voice (S1) says: <d>[English] Almost there. It needs a pinch more salt.</d> The camera holds a static shot. [Shot 2] At 00:05.000, the camera cuts to a medium close-up of a young sous chef in her twenties with a black bandana, who stirs the pan and nods, and the young woman with a quick, confident voice (S2) says: <d>[English] Got it, chef. Plating it now.</d> Flames flicker on the stove behind her. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: Pans sizzling softly on a hot stove, plates and utensils clinking, a gas burner hissing and the low murmur of a busy kitchen.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，照片级写实，中景拍摄一间忙碌的餐厅后厨，不锈钢台面和铜锅；一位五十多岁、穿白色厨师服、灰胡子修得整齐的主厨用木勺尝酱汁，主厨用低沉沙哑的嗓音（S1）说：<d>[English] Almost there. It needs a pinch more salt.</d>（快好了，再加一小撮盐。）镜头固定不动。[Shot 2] 在 00:05.000，镜头切到一位二十多岁、系黑色头巾的年轻副厨的中近景，她一边搅锅一边点头，这位年轻女子用利落自信的声音（S2）说：<d>[English] Got it, chef. Plating it now.</d>（明白，主厨，这就装盘。）她身后的炉灶上火苗跳动。视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 锅在热灶上轻轻滋滋作响，盘子和餐具叮当碰撞，燃气灶嘶嘶声，以及忙碌厨房的低声嘈杂。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L102) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T05_g20052.mp4)</sub>

### 雾中水乡乘船过桥

15 秒三镜头的中文对白：先用无人说话的全景交代环境，再让两人各说一句。

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a quiet Chinese water town on a misty morning, white walls and black tiled roofs along a narrow canal, a small wooden boat gliding toward an old stone arch bridge. No one speaks, and the camera slowly moves forward along the water. [Shot 2] At 00:05.000, the camera cuts to a medium shot of the boatwoman, a Chinese woman in her forties with a blue printed headscarf and a blue cotton jacket, who pushes a long wooden oar at the back of the boat, and the woman with a clear, friendly voice (S1) says: <d>[Chinese] 坐稳了，要过桥了。</d> [Shot 3] At 00:10.000, the camera cuts to a medium close-up of the passenger, a young Chinese woman in her twenties with long black hair and a beige coat, who looks up at the bridge passing overhead, and the young woman with a soft, amazed voice (S2) says: <d>[Chinese] 这里真美，像画一样。</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A wooden oar creaking and dipping into calm water, small ripples lapping against the boat, birds singing in the mist and distant footsteps on a stone bridge.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，照片级写实，全景拍摄雾气蒙蒙的早晨里一座安静的中国水乡，白墙黑瓦沿着狭窄的河道，一只小木船向一座古老的石拱桥滑去。没有人说话，镜头沿水面缓缓向前移动。[Shot 2] 在 00:05.000，镜头切到船娘的中景：一位四十多岁、包蓝印花头巾、穿蓝色布衣的中国女子在船尾摇着长长的木橹，她用清亮亲切的声音（S1）说：<d>[Chinese] 坐稳了，要过桥了。</d> [Shot 3] 在 00:10.000，镜头切到乘客的中近景：一位二十多岁、黑色长发、穿米色外套的年轻中国女子，抬头看着桥从头顶掠过，这位年轻女子用轻柔惊叹的声音（S2）说：<d>[Chinese] 这里真美，像画一样。</d> 视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 木橹吱呀作响、划入平静水面，细小水波拍打船身，鸟儿在雾中鸣唱，远处石桥上传来脚步声。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L114) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_Z04_g21042.mp4)</sub>

### 小龙宝宝第一次起飞

三拍弧线（尝试、下决心、起飞），每拍一个镜头、最多一句话。

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a wide shot frames a grassy cliff edge above a green valley at sunrise, where a small round baby dragon with bright green scales, tiny wings and big golden eyes flaps its wings hard but only hops a little off the ground. No one speaks. [Shot 2] At 00:05.000, the camera cuts to a close-up of the little dragon as it takes a deep breath and narrows its eyes, and the little dragon with a small, determined voice (S1) says: <d>[English] I can do this.</d> [Shot 3] At 00:10.000, the shot cuts to a wide shot as the little dragon runs, leaps off the cliff and soars over the valley with its wings spread wide, and the little dragon (S1) shouts with joy: <d>[English] I'm flying!</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A soft morning breeze, small wings flapping hard, little feet thudding on the grass and a big rush of wind as the dragon takes off.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 3D 动画，皮克斯风格，全景拍摄日出时分绿色山谷上方长满青草的悬崖边，一只圆滚滚的小龙宝宝，亮绿色鳞片、小翅膀、金色大眼睛，使劲拍翅膀却只能离地蹦一小下。没有人说话。[Shot 2] 在 00:05.000，镜头切到小龙的特写，它深吸一口气、眯起眼睛，小龙用细小而坚定的声音（S1）说：<d>[English] I can do this.</d>（我能行。）[Shot 3] 在 00:10.000，镜头切到全景，小龙助跑、跃下悬崖，展开翅膀翱翔在山谷上空，小龙（S1）开心地大喊：<d>[English] I'm flying!</d>（我飞起来啦！）视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 轻柔的晨风，小翅膀用力扑扇，小脚丫踩在草地上的咚咚声，起飞时一阵强劲的风声。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L126) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T28_s7028.mp4)</sub>

### 黄昏天台上的约定（动画）

两镜头动画对话：先定画风，再给每个说话人写外貌和嗓音。

```text
integrated_multimodal_description: [Shot 1] 2D anime style, hand-drawn cel animation, a medium shot frames a school rooftop at sunset, the sky glowing orange and pink and cherry blossom petals drifting past. A high school girl with short black hair and a sailor uniform leans on the railing, turns to her friend and, with a bright, youthful voice (S1), says: <d>[English] Promise we'll still be friends next year.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of her friend, a boy with messy brown hair and a dark school blazer, who grins as the wind ruffles his hair, and the boy with a warm, cheerful voice (S2) replies: <d>[English] Of course. That's a promise.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A gentle evening breeze, cicadas buzzing in the distance, a school bell ringing far away and petals rustling across the rooftop.

non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 2D 日式动画风格，手绘赛璐璐动画，中景拍摄日落时分的学校天台，天空橙粉相映，樱花花瓣飘过。一个黑色短发、穿水手服的高中女生靠在栏杆上，转向朋友，用明亮年轻的声音（S1）说：<d>[English] Promise we'll still be friends next year.</d>（说好了，明年我们还是朋友。）[Shot 2] 在 00:05.000，镜头切到她朋友的特写：一个棕色乱发、穿深色校服西装外套的男生，风吹乱了他的头发，他咧嘴一笑，男生用温暖开朗的声音（S2）回答：<d>[English] Of course. That's a promise.</d>（当然，一言为定。）视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。

overall_soundscape: 傍晚的微风，远处的蝉鸣，远远传来的放学铃声，花瓣在天台上沙沙掠过。

non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L138) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · 提示词原样取自模型卡画廊里的代码块。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T14_g20144.mp4)</sub>

### 夕阳下喷火的霸王龙

单个固定镜头：力量感全靠主体；声音和音乐各有单独字段。

```text
integrated_multimodal_description: [Shot 1] Cinematic, live-action, a close-up shot frames a Tyrannosaurus rex roaring fiercely against a dramatic sunset backdrop with rolling hills and scattered clouds. The dinosaur's mouth is agape as flames erupt from its jaws, sparks fly, and its eyes glow with intense prehistoric power. The camera holds a static shot to capture the raw energy and epic action of the moment. overall_soundscape: A deep, guttural roar fills the air as flames roar and crackle violently from the dinosaur's jaws. Sparks hiss and pop against the wind, accompanied by the distant rumble of thunder and the ambient whoosh of fire. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 电影感，真人实拍，特写：一头霸王龙在戏剧性的日落背景前凶猛咆哮，背景是起伏的丘陵和零散的云。恐龙张着大嘴，口中喷出火焰，火花四溅，眼睛闪着强烈的史前力量。镜头固定不动，捕捉这一刻原始的能量和史诗感。overall_soundscape: 低沉、发自喉咙深处的吼声充满空气，火焰从恐龙口中猛烈喷出、噼啪作响。火花在风中嘶嘶爆裂，伴着远处的雷声和火焰的呼啸。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0195_ours.mp4)</sub>

### 小行星带里的飞船缠斗

用蓝、红两色区分双方飞船，并写明运镜幅度和速度。

```text
integrated_multimodal_description: [Shot 1] 3D CG, cinematic, a medium-wide shot captures a dynamic space battle between two sleek futuristic spacecraft amidst a field of asteroids with a distant planet in the background. The leading ship, emitting bright blue exhaust, maneuvers skillfully and fires blue energy beams at adversaries. The trailing ship, with red glowing thrusters, retaliates with red laser shots, creating a vivid display of light and motion. Explosions and debris fly as the ships weave through the asteroid field, their engines roaring with power. The camera tracks the action with large amplitude at fast speed to emphasize the high-speed combat. overall_soundscape: The roaring of powerful engines dominates the scene, punctuated by the sharp crackle of blue and red energy beams firing, the metallic clatter of debris flying, and the deep rumble of distant explosions. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 3D CG，电影感，中全景拍摄一场激烈的太空战：两艘造型流畅的未来飞船穿行在小行星带中，背景是一颗遥远的行星。领头的飞船喷着亮蓝色尾焰，灵活机动，向对手发射蓝色能量束。后面的飞船带红色发光推进器，用红色激光还击，形成绚丽的光与动。两艘船在小行星带中穿梭，爆炸和碎片飞溅，引擎轰鸣。镜头大幅度、高速跟拍，突出高速缠斗。overall_soundscape: 强劲引擎的轰鸣主导全场，间或蓝色和红色能量束发射的尖锐爆裂声、飞散碎片的金属撞击声和远处爆炸的低沉隆隆声。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0172_ours.mp4)</sub>

### 火圈中旋转的舞者慢动作

交代拍摄器材、机位高度和速度（斯坦尼康、臀部高度、慢动作）。

```text
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot at dusk frames a cobblestone square illuminated by flickering torches casting intense orange flames. A dancer wearing a golden bodysuit and a flowing skirt performs graceful spins, her metal belt enhancing her fluid movements. Fire rings create spiraling patterns in the air around her. A steadicam captures her dance in slow motion at hip height, casting dramatic shadows on the ground. overall_soundscape: The crackle of torches and the rhythmic whoosh of fire rings fill the air, accompanied by the soft thud of cobblestones and the swish of the dancer's flowing skirt. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，电影感，中全景拍摄黄昏时分一座鹅卵石广场，摇曳的火把投下浓烈的橙色火光。一名身穿金色紧身衣和飘逸长裙的舞者优雅旋转，金属腰带让动作更显流畅。火圈在她周围的空中划出螺旋图案。斯坦尼康在臀部高度以慢动作拍下她的舞蹈，在地面投下戏剧性的影子。overall_soundscape: 火把噼啪声和火圈有节奏的呼啸充满空气，伴着脚步踩在鹅卵石上的轻响和舞者长裙的沙沙声。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0004_ours.mp4)</sub>

### 小机器人问什么是花

一问一答分在切换前后两个镜头，两种嗓音分别描述。

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a medium shot frames a sunny backyard garden full of colorful flowers, where a small round white robot with big glowing blue eyes kneels beside a little girl of about seven with red pigtails and green overalls. The robot points one metal finger at a tiny yellow flower, and the little robot with a gentle, curious, slightly electronic voice (S1) asks: <d>[English] What is this? It's so small.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of the little girl, who smiles widely, and the little girl with a sweet, high voice (S2) replies: <d>[English] It's a flower. Be gentle, it's alive.</d> Butterflies flutter in the soft-focus background. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Birds chirping in a sunny garden, bees buzzing softly around the flowers, the faint whir and click of the robot's motors and leaves rustling in a light breeze. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 3D 动画，皮克斯风格，中景拍摄阳光明媚、开满彩色花朵的后院花园，一个圆圆的白色小机器人，蓝色大眼睛发着光，跪在一个约七岁、扎红色双马尾、穿绿色背带裤的小女孩身边。机器人用一根金属手指指着一朵小黄花，小机器人用温柔好奇、略带电子感的声音（S1）问：<d>[English] What is this? It's so small.</d>（这是什么？好小呀。）[Shot 2] 在 00:05.000，镜头切到小女孩的特写，她开心地笑起来，小女孩用甜美清脆的声音（S2）回答：<d>[English] It's a flower. Be gentle, it's alive.</d>（这是花。轻一点，它是活的。）背景虚焦处蝴蝶翩翩飞舞。视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。overall_soundscape: 阳光花园里鸟儿啁啾，蜜蜂在花间轻轻嗡嗡，机器人马达微弱的呼呼和咔嗒声，树叶在微风中沙沙作响。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_10s.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T03_g20032.mp4)</sub>

### 风暴来临时点亮灯塔的守塔人

15 秒三镜头：从塔外到灯室再到人脸，每次切换都标时间。

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a white stone lighthouse on a rocky cliff at dusk, dark waves crashing against the rocks below and storm clouds rolling in over the sea. No one speaks, and the camera slowly pushes in toward the lighthouse. [Shot 2] At 00:05.000, the camera cuts to a medium shot inside the lamp room, where an old lighthouse keeper in his seventies with a thick white beard and a dark blue wool sweater turns a brass crank beside the great glass lens, and the old man with a deep, rough voice (S1) mutters: <d>[English] Steady now. Almost there.</d> [Shot 3] At 00:10.000, the shot cuts to a medium close-up of the keeper as the lamp flares to life and its bright beam sweeps out across the dark sea, the warm light passing over his face, and the old man (S1) smiles and says quietly: <d>[English] There. Now the ships can see us.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Waves crashing on the rocks, a strong sea wind howling around the tower, the creak and click of a brass crank and a low ship's horn far away. non_diegetic_music: N/A
```

<details><summary>中文译文</summary>

```text
integrated_multimodal_description: [Shot 1] 真人实拍，照片级写实，全景拍摄黄昏时分岩石悬崖上的一座白色石砌灯塔，深色海浪拍打着下方礁石，风暴云从海上压来。没有人说话，镜头缓缓推向灯塔。[Shot 2] 在 00:05.000，镜头切到灯室内的中景：一位七十多岁、白胡子浓密、穿深蓝色羊毛衫的老守塔人在巨大的玻璃透镜旁转动黄铜摇柄，老人用低沉粗哑的声音（S1）嘀咕：<d>[English] Steady now. Almost there.</d>（稳住，快好了。）[Shot 3] 在 00:10.000，镜头切到守塔人的中近景，灯光亮起，明亮的光束扫过漆黑的海面，暖光掠过他的脸，老人（S1）微笑着轻声说：<d>[English] There. Now the ships can see us.</d>（好了，现在船能看见我们了。）视频中任何地方都不要把对白显示成字幕。场景里本来就有的文字可以保留。overall_soundscape: 海浪撞击礁石，强劲海风绕着塔身呼啸，黄铜摇柄吱呀咔嗒，远处一声低沉的船笛。non_diegetic_music: N/A
```

</details>

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_15s.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · 提示词原样复制，每条对应示例文件里的一行。 · [▶ 官方样片](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T22_s6022.mp4)</sub>

## PAN

### 跃入水中的游泳比赛（水上水下）

改写前的大白话原句：主体、动作、视角切换和节奏。

```text
A swimmer in his early 30s dives into the water, the view shifting between above and below as he powers through the race, water splashing rhythmically with each stroke.
```

<details><summary>中文译文</summary>

```text
一位 30 岁出头的游泳者跃入水中，他奋力游完赛程，视角在水上和水下之间切换，每一次划水都有节奏地溅起水花。
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L4) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

### 游泳入水的结构化版本

同一句话扩写成一条 10 秒长镜头：按时间分事件、运镜和主体动作。

```text
{"video_style":"Realistic sports cinematography in one uninterrupted continuous shot.","lighting":"Direct morning sunlight from the pool's far side; bright surface reflections, natural skin color and blue-green underwater light with moving caustics.","perspective_view":"Low side three-quarter view from an adjacent empty lane, tracking right alongside the swimmer. The waterproof camera descends through the surface after entry, follows underwater, then rises above water while maintaining the same side and direction.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"Racing swimmer","subject_attribute":"Athletic man in his early 30s, clean-shaven, wearing a white silicone cap, dark racing goggles and navy knee-length racing jammers."}],"init_frame_visual_description":"The swimmer crouches on a white starting block at the left of an outdoor competition pool, facing right along his lane. His fingers curl over the block's front edge, hips raised and feet staggered. The low camera sits just above the water in the neighboring lane, framing his entire starting posture and several meters of clear water ahead. Blue-and-white lane ropes converge toward the distant end wall. Sunlight defines his shoulders and the matte fabric of his jammers; small surface ripples break the reflection of the pale pool deck, with a dark floor guide visible beneath them.","events":[{"event_index":0,"time_range_sec":"0 to 2.2","event_description":"He drives off the block, extends his arms beyond his head and enters fingertips first farther down the lane. His torso and pointed feet follow through the opening, leaving a brief upright splash behind him. He lengthens into a submerged glide as the camera follows right and descends through the rippling surface beside his entry trail.","camera_motion":[{"time_range_sec":"0 to 0.3","camera_motion":["static"]},{"time_range_sec":"0.3 to 1.5","camera_motion":["track_right"]},{"time_range_sec":"1.5 to 2.2","camera_motion":["track_right","dolly_down"]}],"contained_actions":[{"time_range_sec":"0.2 to 1.5","action":"<|Subject1|> pushes from the block, dives forward with arms extended and enters the water hands first, followed by torso and feet."},{"time_range_sec":"1.5 to 2.2","action":"<|Subject1|> glides underwater in a long streamlined shape, carrying forward momentum from the dive."}]},{"event_index":1,"time_range_sec":"2.2 to 5.8","event_description":"Seen fully underwater, he adds two compact dolphin kicks, then angles toward the surface. One arm separates into the first pull as his legs switch to a fast flutter kick. His head breaks the surface and he establishes front crawl; from below, alternating forearms press water backward while small bubbles trail his hands and shoulders. The floor guide passes beneath him as the camera matches his forward speed.","camera_motion":[{"time_range_sec":"2.2 to 5.8","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"2.2 to 3.5","action":"<|Subject1|> performs two dolphin kicks during the glide and directs his streamlined body upward."},{"time_range_sec":"3.5 to 5.8","action":"<|Subject1|> breaks out into front crawl, alternating underwater pulls and changing to a continuous flutter kick."}]},{"event_index":2,"time_range_sec":"5.8 to 10","event_description":"The camera rises through the waterline, revealing his recovering arms above the surface while keeping his advancing body at useful scale. He powers onward with alternating reaches and pulls, each hand entry producing a short splash in a regular rhythm. He rolls his head toward the camera for one breath, returns his face to the water and drives into the next strokes without slowing.","camera_motion":[{"time_range_sec":"5.8 to 6.6","camera_motion":["track_right","dolly_up"]},{"time_range_sec":"6.6 to 10","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"5.8 to 10","action":"<|Subject1|> races forward in front crawl with alternating arm recoveries and rhythmic hand entries, takes one side breath and returns his face to the water while maintaining his kick."}]}],"quality":{"video_quality":"Resolved athletic form and transparent water, with brief motion blur on fast hands and splashes.","text_logos_overlays":null,"artifacts":null}}
```

<details><summary>中文译文</summary>

```text
{"video_style":"写实体育摄影风格，一个不间断的连续长镜头。","lighting":"清晨阳光从泳池远端直射过来；水面反光明亮，肤色自然，水下是蓝绿色光线和晃动的水波光斑。","perspective_view":"从旁边空泳道低机位拍摄的侧面四分之三视角，与游泳者并排向右跟拍。防水摄像机在入水后潜到水下，在水下跟拍，再升出水面，始终保持同一侧、同一方向。","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"竞速游泳运动员","subject_attribute":"30 岁出头的健壮男子，胡子刮得干净，戴白色硅胶泳帽、深色竞速泳镜，穿及膝的藏青色竞速泳裤。"}],"init_frame_visual_description":"游泳者蹲在室外比赛泳池左侧的白色出发台上，面朝右、顺着自己的泳道。手指扣住出发台前沿，臀部抬高，两脚前后错开。低机位摄像机就在旁边泳道的水面上方，框住他完整的出发姿势和前方几米清澈的水面。蓝白相间的泳道线向远处的池壁汇聚。阳光勾勒出他的肩膀和泳裤的哑光面料；细小的水波打碎了浅色池边平台的倒影，水下隐约可见深色的池底标线。","events":[{"event_index":0,"time_range_sec":"0 to 2.2","event_description":"他蹬离出发台，双臂伸过头顶，指尖先入水，落点在泳道更远处。躯干和绷直的双脚顺着同一个入水口钻入，身后留下一小簇短暂竖起的水花。他舒展身体，在水下滑行；摄像机向右跟随，沿着他的入水轨迹旁边穿过荡漾的水面下潜。","camera_motion":[{"time_range_sec":"0 to 0.3","camera_motion":["static"]},{"time_range_sec":"0.3 to 1.5","camera_motion":["track_right"]},{"time_range_sec":"1.5 to 2.2","camera_motion":["track_right","dolly_down"]}],"contained_actions":[{"time_range_sec":"0.2 to 1.5","action":"<|Subject1|> 蹬离出发台，双臂前伸向前扑入水中，手先入水，接着是躯干和双脚。"},{"time_range_sec":"1.5 to 2.2","action":"<|Subject1|> 以修长的流线型姿势在水下滑行，带着入水的前冲惯性。"}]},{"event_index":1,"time_range_sec":"2.2 to 5.8","event_description":"画面完全在水下：他做两次紧凑的海豚腿，然后朝水面斜向上游。一只手臂分出来做第一次划水，双腿同时换成快速的自由泳打腿。头部破水而出，进入自由泳节奏；从水下看，两条前臂交替向后压水，手和肩膀后面拖着细小的气泡。摄像机与他的前进速度保持一致，池底标线从他身下掠过。","camera_motion":[{"time_range_sec":"2.2 to 5.8","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"2.2 to 3.5","action":"<|Subject1|> 在滑行中做两次海豚腿，把流线型的身体引向上方。"},{"time_range_sec":"3.5 to 5.8","action":"<|Subject1|> 破水进入自由泳，水下交替划水，腿换成连续的自由泳打腿。"}]},{"event_index":2,"time_range_sec":"5.8 to 10","event_description":"摄像机穿过水线升起，露出水面上他移臂的动作，同时让他前进中的身体保持合适的大小。他交替伸手、划水，奋力向前，每次手入水都按稳定节奏溅起一小片水花。他把头转向摄像机换一口气，脸再埋回水里，毫不减速地继续划下去。","camera_motion":[{"time_range_sec":"5.8 to 6.6","camera_motion":["track_right","dolly_up"]},{"time_range_sec":"6.6 to 10","camera_motion":["track_right"]}],"contained_actions":[{"time_range_sec":"5.8 to 10","action":"<|Subject1|> 以自由泳向前冲刺，交替移臂、手有节奏地入水，侧头换一次气，再把脸埋回水里，同时保持打腿。"}]}],"quality":{"video_quality":"运动员身体形态清晰、水体通透，快速划动的手和水花带少量运动模糊。","text_logos_overlays":null,"artifacts":null}}
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L5) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

### 第一人称看房：猫和小火车

20 秒一致性考题：离开画面的东西要留在原地，回头看还是原样。

```text
A continuous 20-second first-person walking tour of the warm house in the starting image, with lively, deliberate looking around. Walk forward immediately, turn left through the living-room arch and pass around the end of the cream sofa. A ginger tabby is chilling on the inner sofa cushion, breathing gently with an occasional small ear or tail-tip movement. A small physical model locomotive with two short carriages continuously travels clockwise around a fixed oval track on the floor in front of the fireplace. They are initially hidden by the sofa back and arch, and are naturally revealed as we enter; give both a clear view in the first eight seconds. Keep walking around the sofa and look right at the fireplace and painting. From eight to twelve seconds, walk forward, look up to the timber beam and back down. From twelve to sixteen seconds, move toward the tall windows and look across them, then return the gaze to the interior. From sixteen to twenty seconds, step backward to widen the same room and see the same lounging cat and still-circling train again. Keep the sofa, fireplace, windows and fixed track in the same places throughout, even while out of view. One unbroken shot at natural speed, with real walking parallax. Keep the early cat-and-train reveal at normal adult eye height, with the train readable below the fireplace in the same room view.
```

<details><summary>中文译文</summary>

```text
一段连续 20 秒的第一人称步行看房，从起始图片里那座温馨的房子开始，要生动、有意识地四处张望。立刻向前走，左转穿过客厅拱门，绕过米白色沙发的一端。一只橘色虎斑猫正懒洋洋地趴在沙发内侧坐垫上，轻轻呼吸，偶尔耳朵或尾尖微微一动。壁炉前的地板上，一台带两节短车厢的实体小模型火车沿固定的椭圆轨道不停地顺时针行驶。它们起初被沙发靠背和拱门挡住，进屋时自然露出来；要在前 8 秒内让两者都清楚可见。继续绕着沙发走，向右看向壁炉和画。第 8 到 12 秒，向前走，抬头看木梁再低下视线。第 12 到 16 秒，走向高窗，望过去，然后把视线收回室内。第 16 到 20 秒，向后退，让同一个房间更开阔，再次看到同一只趴着的猫和还在绕圈的火车。整个过程中，沙发、壁炉、窗户和固定轨道要保持在原位，即使不在视野里。一个不切镜的镜头，自然速度，带真实的行走视差。前段露出猫和火车时保持成年人正常视线高度，让火车在同一房间画面里、壁炉下方清晰可读。
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L12) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

### 看房长镜头的结构化版本

给每个时间段加上运镜代码，并为猫和火车分别写动作轨。

```text
{"video_style":"Photorealistic first-person house tour at natural walking speed, one uninterrupted continuous 20-second shot with lively, deliberate looking around and real walking parallax.","lighting":"Soft daylight through tall windows illuminates cream walls, pale oak floors and linen upholstery; gentle warm interior light preserves distinct wood and fabric colors.","perspective_view":"Normal adult eye-height walking viewpoint matching the supplied starting frame. Connected movement through the left arch and around the sofa, with purposeful head turns and subtle footstep bob. Early cat-and-train reveal remains at eye height in a shared room view.","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"Lounging ginger tabby","subject_attribute":"Small ginger tabby with darker stripes, curled comfortably on the cream sofa's inward-facing cushion; relaxed eyes and softly rising flank."},{"subject_id":"<|Subject2|>","display_name":"Model train","subject_attribute":"Small physical dark model locomotive pulling exactly two short carriages, coupled together on a fixed oval floor track in front of the fireplace; continuously travels clockwise as viewed from above."}],"init_frame_visual_description":"The starting view matches the supplied foyer image: a pale patterned rug fills the foreground on oak flooring, a wooden staircase with black railing rises just right of center, and a black lantern hangs overhead. The broad left arch frames the back of a cream sofa, its wooden end table and lamp, a pale fireplace with a landscape painting above, recessed shelves, a leafy tree and tall curtained windows. A timber beam crosses the living-room ceiling. A rear doorway reveals the kitchen; the right arch opens onto the dining table, with the dark glazed entry door at the far right. The sofa back and arch conceal its inward-facing cushion and the floor immediately before the fireplace.","events":[{"event_index":0,"time_range_sec":"0 to 8","event_description":"Walk forward immediately and turn left through the living-room arch. Round the sofa's near end through the clear aisle, revealing its inward-facing cushion and the hearth floor by about five seconds. The ginger tabby lounges on the cushion, breathing gently. Below the fireplace, the locomotive pulls its two carriages clockwise around the fixed oval: the coupled cars follow the curved rails and straighten along the long side. Keep walking around the sofa, turning the gaze right toward the fireplace and landscape painting. By eight seconds, both cat and moving train have a clear, comfortably scaled view together beneath the painting, without lowering the viewpoint. The walking route stays outside the rails.","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"3 to 8","camera_motion":["dolly_forward","pan_right"]}],"contained_actions":[{"time_range_sec":"0 to 8","action":"<|Subject1|> rests on the inner sofa cushion, initially occluded, then revealed with gentle breathing and a small ear twitch."},{"time_range_sec":"0 to 8","action":"<|Subject2|> continuously circles clockwise on the fixed hearth-floor oval, initially hidden, then clearly revealed; both coupled carriages follow the locomotive through each curve."}]},{"event_index":1,"time_range_sec":"8 to 12","event_description":"Continue forward along the clear passage beside the sofa, carrying the established room layout through the movement. Look up from the fireplace and painting to the timber ceiling beam, following its length briefly while walking, then lower the gaze back to the room at eye height. The beam shifts overhead with walking parallax. The cat remains on its cushion and the train keeps circling below, temporarily outside the upward framing.","camera_motion":[{"time_range_sec":"8 to 10","camera_motion":["dolly_forward","tilt_up"]},{"time_range_sec":"10 to 12","camera_motion":["dolly_forward","tilt_down"]}],"contained_actions":[{"time_range_sec":"8 to 12","action":"<|Subject1|> continues resting and breathing on the same cushion."},{"time_range_sec":"8 to 12","action":"<|Subject2|> maintains its clockwise circuit around the unchanged oval while the gaze lifts and returns."}]},{"event_index":2,"time_range_sec":"12 to 16","event_description":"From the same passage, walk toward the tall windows, turning left to look across the glazed panes and pale curtains. Daylight defines curtain folds and the leaves of the nearby tree as their spacing shifts with the approach. Before reaching the window-side furniture, turn the gaze right back into the living room, reconnecting the sofa with the fireplace and its floor track. The furnishings and track retain their original positions.","camera_motion":[{"time_range_sec":"12 to 14.5","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"14.5 to 16","camera_motion":["pan_right"]}],"contained_actions":[{"time_range_sec":"12 to 16","action":"<|Subject1|> remains curled on the sofa, its flank rising and falling gently."},{"time_range_sec":"12 to 16","action":"<|Subject2|> continues clockwise, its two carriages following the same fixed rails throughout the windowward look."}]},{"event_index":3,"time_range_sec":"16 to 20","event_description":"With the gaze returned to the interior, take several short backward steps through the clear window-side aisle to widen the same room. Keep the sofa and fireplace together in frame, revealing the same lounging tabby and still-circling locomotive with both carriages again. The cat's tail tip makes a small flick against the cushion while the train rounds the oval's end and continues along the straight. The widening view retains the windows at the side and the painting above the hearth; movement remains continuous to the end.","camera_motion":[{"time_range_sec":"16 to 20","camera_motion":["dolly_backward"]}],"contained_actions":[{"time_range_sec":"16 to 20","action":"<|Subject1|> breathes gently in the same lounging position, briefly flicking its tail tip."},{"time_range_sec":"16 to 20","action":"<|Subject2|> remains visibly in motion clockwise, pulling both carriages around a curve and onto the straight without stopping."}]}],"quality":{"video_quality":"Resolved architectural detail, stable room geometry and subject forms, distinct linen, painted plaster and wood surfaces; natural motion blur during head turns.","text_logos_overlays":null,"artifacts":null}}
```

<details><summary>中文译文</summary>

```text
{"video_style":"照片级写实的第一人称看房，自然步行速度，一个不间断的 20 秒连续长镜头，有意识、生动地四处张望，带真实的行走视差。","lighting":"高窗透进的柔和日光照亮米白色墙壁、浅橡木地板和亚麻软包；温和的室内暖光让木头和布料的颜色分明。","perspective_view":"与给定起始帧一致的成年人正常视线高度步行视角。连贯地穿过左侧拱门、绕过沙发，带有目的地转头和轻微的脚步起伏。前段露出猫和小火车时，视线保持平视，两者在同一个房间画面里。","subjects_lifecycle":[{"subject_id":"<|Subject1|>","display_name":"懒洋洋趴着的橘色虎斑猫","subject_attribute":"一只带深色条纹的橘色小虎斑猫，舒服地蜷在米白色沙发朝内一侧的坐垫上；眼睛放松，腰侧随呼吸轻轻起伏。"},{"subject_id":"<|Subject2|>","display_name":"模型火车","subject_attribute":"一台小巧的深色实体模型火车头，拉着正好两节短车厢，连挂在壁炉前地板上固定的椭圆轨道上；从上方看一直顺时针行驶。"}],"init_frame_visual_description":"起始画面与给定的门厅图片一致：橡木地板上铺着浅色花纹地毯占满前景，画面中央偏右是一座带黑色栏杆的木楼梯，头顶挂着一盏黑色灯笼吊灯。左侧宽大的拱门框住一张米白色沙发的背面、它的木边几和台灯、一座上方挂着风景画的浅色壁炉、嵌入式层架、一棵枝叶茂盛的树和挂着长窗帘的高窗。客厅天花板横着一根木梁。后方门洞露出厨房；右侧拱门通向餐桌，最右边是深色的玻璃入户门。沙发靠背和拱门挡住了朝内的坐垫和壁炉正前方的地面。","events":[{"event_index":0,"time_range_sec":"0 to 8","event_description":"立刻向前走，左转穿过客厅拱门。沿空出的过道绕过沙发近端，大约到第 5 秒露出朝内的坐垫和壁炉前的地面。橘色虎斑猫懒懒地趴在坐垫上，轻轻呼吸。壁炉下方，火车头拉着两节车厢沿固定的椭圆轨道顺时针行驶：连挂的车厢沿弯道行进，到长边时拉直。继续绕着沙发走，视线向右转向壁炉和风景画。到第 8 秒时，猫和行驶中的火车同时清晰、大小合适地出现在画的下方，视线高度不降低。行走路线始终在轨道外。","camera_motion":[{"time_range_sec":"0 to 3","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"3 to 8","camera_motion":["dolly_forward","pan_right"]}],"contained_actions":[{"time_range_sec":"0 to 8","action":"<|Subject1|> 趴在沙发内侧坐垫上，起初被挡住，露出后轻轻呼吸，耳朵微微一抖。"},{"time_range_sec":"0 to 8","action":"<|Subject2|> 在壁炉前地面的固定椭圆轨道上持续顺时针绕行，起初看不见，随后清晰露出；两节连挂车厢在每个弯道都跟着车头走。"}]},{"event_index":1,"time_range_sec":"8 to 12","event_description":"沿沙发旁畅通的过道继续向前，移动中保持已经建立的房间布局。视线从壁炉和画上移到木天花板梁，边走边沿着梁看一小段，再把视线降回平视高度看房间。梁随着行走视差在头顶移动。猫仍在坐垫上，火车在下面继续绕圈，暂时在仰视画面之外。","camera_motion":[{"time_range_sec":"8 to 10","camera_motion":["dolly_forward","tilt_up"]},{"time_range_sec":"10 to 12","camera_motion":["dolly_forward","tilt_down"]}],"contained_actions":[{"time_range_sec":"8 to 12","action":"<|Subject1|> 继续在同一个坐垫上休息、呼吸。"},{"time_range_sec":"8 to 12","action":"<|Subject2|> 在视线抬起又回来的过程中，一直沿原椭圆轨道顺时针行驶。"}]},{"event_index":2,"time_range_sec":"12 to 16","event_description":"从同一条过道走向高窗，向左转头望过玻璃窗格和浅色窗帘。靠近过程中，日光勾出窗帘褶皱和旁边树叶的轮廓，它们之间的间距随之变化。走到窗边家具之前，把视线向右转回客厅，重新把沙发、壁炉和地面轨道连起来。家具和轨道保持原来的位置。","camera_motion":[{"time_range_sec":"12 to 14.5","camera_motion":["dolly_forward","pan_left"]},{"time_range_sec":"14.5 to 16","camera_motion":["pan_right"]}],"contained_actions":[{"time_range_sec":"12 to 16","action":"<|Subject1|> 依旧蜷在沙发上，腰侧轻轻起伏。"},{"time_range_sec":"12 to 16","action":"<|Subject2|> 继续顺时针行驶，望向窗户的整个过程中两节车厢都沿同样的固定轨道走。"}]},{"event_index":3,"time_range_sec":"16 to 20","event_description":"视线回到室内后，沿靠窗的畅通过道向后退几小步，让同一个房间变得更开阔。沙发和壁炉一起保持在画面中，再次露出同一只趴着的虎斑猫和仍在绕圈的火车头及两节车厢。火车绕过椭圆轨道一端、继续驶上直道时，猫尾尖在坐垫上轻轻一甩。拉宽的视野保留侧面的窗户和壁炉上方的画；运动一直连续到结束。","camera_motion":[{"time_range_sec":"16 to 20","camera_motion":["dolly_backward"]}],"contained_actions":[{"time_range_sec":"16 to 20","action":"<|Subject1|> 以同样的趴姿轻轻呼吸，尾尖短暂一甩。"},{"time_range_sec":"16 to 20","action":"<|Subject2|> 一直看得见地顺时针行驶，拉着两节车厢过弯、上直道，不停顿。"}]}],"quality":{"video_quality":"建筑细节清晰，房间几何和主体形态稳定，亚麻、抹灰墙面和木头表面质感分明；转头时有自然的运动模糊。","text_logos_overlays":null,"artifacts":null}}
```

</details>

<sub>[PAN 2 example prompts](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/inference/prompts/examples.json#L13) · [Apache-2.0](https://github.com/ifm-ai/PAN2/blob/0fb907b6e16a82ead6d691d1de2eef6299c71e9a/LICENSE) · 提示词原样取自 examples.json：大白话原句和它们的结构化改写版。</sub>

## Mochi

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

## HeyGen

### 光圈原理旁白讲解

纯旁白：声明不要数字人，再给配色、线条、动效气质和概念顺序。

```text
Create a 1-minute video about camera aperture. Use minimal science diagrams and visualizations. No avatar needed, only voice-over. Cool neutrals (navy, cyan), thin-line diagrams, and slow elegant motion. B-roll is abstract scientific illustrations. Sequencing: definition → diagram expansion → conceptual layering, with fade-through transitions.
```

<details><summary>中文译文</summary>

```text
做一条 1 分钟的相机光圈讲解视频。使用极简的科学示意图和可视化。不要数字人，只要旁白。冷调中性色（藏青、青色）、细线图解、缓慢优雅的动效。B-roll 用抽象的科学插图。顺序：定义 → 图解展开 → 概念层层叠加，用淡入淡出过渡。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 数字人反钓鱼合规培训

四句话交代主讲人、主题、必讲内容和动效图形怎么配合。

```text
Use a professional female avatar. Make a compliance training video explaining phishing in detail. Use examples and list top watch-outs. Leverage motion graphics as A-roll overlay and B-roll to help explain core concepts.
```

<details><summary>中文译文</summary>

```text
使用一位专业的女性数字人。做一条合规培训视频，详细讲解网络钓鱼。用实例并列出最需要警惕的要点。用动态图形做 A-roll（主画面）叠加层和 B-roll，帮助解释核心概念。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 五层结构的数据 B-roll

背景、主数字、卡片、滚动条、特效五层叠加，每层都配一个运动动词（砸入、级联、滚数）。

```text
SCENE 2 — FULL SCREEN B-ROLL (12s)
[NO AVATAR — motion graphic only]
VOICEOVER: "One-point-eight-five million signups. Twenty-eight percent month over month."
LAYER 1: Dark #1a1a1a background with thin grid lines pulsing at 8% opacity.
LAYER 2: "1.85M" SLAMS in from left, white Bold 140pt. "+28% MoM" appears in amber.
LAYER 3: Three stat cards CASCADE from top-right, staggered 0.3s.
         Each number COUNTS UP from 0.
LAYER 4: Bottom ticker scrolls: "Non-brand search +36% • Brand impressions 9.2M"
LAYER 5: Grid lines RIPPLE outward on "1.85M" slam.
Hard cut.
```

<details><summary>中文译文</summary>

```text
场景 2 — 全屏 B-ROLL（12 秒）
[不出现数字人——纯动态图形]
旁白：“一百八十五万注册。环比增长百分之二十八。”
图层 1：深色 #1a1a1a 背景，细网格线以 8% 不透明度脉动。
图层 2：“1.85M”从左侧砸入，白色粗体 140pt。“+28% MoM”以琥珀色出现。
图层 3：三张数据卡从右上角依次级联落下，间隔 0.3 秒。
         每个数字从 0 滚动累加。
图层 4：底部滚动条：“Non-brand search +36% • Brand impressions 9.2M”
图层 5：“1.85M”砸入时网格线向外泛起涟漪。
硬切。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/motion-vocabulary.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 通用风格收尾块

可贴在任何视频提示词末尾：配色、B-roll 素材类型和章节结构。

```text
Use minimal, clean styled visuals. Blue, black, and white as main colors.
Leverage motion graphics as B-rolls and A-roll overlays. Use AI videos when necessary.
When real-world footage is needed, use Stock Media.
Include an intro sequence, outro sequence, and chapter breaks using Motion Graphics.
```

<details><summary>中文译文</summary>

```text
使用极简、干净的视觉风格。以蓝、黑、白为主色。
用动态图形做 B-roll 和 A-roll（主画面）叠加层。必要时使用 AI 视频。
需要实拍画面时用素材库。
用动态图形做片头、片尾和章节分隔。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/official-prompt-guide.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 霓虹终端风格块

把风格写成具体规则：色号、字体动效、叠加层和转场方式。

```text
STYLE — NEON TERMINAL (custom): Black #0a0a0a background, neon green #00FF41 text,
cyan #00E5FF highlights. Monospaced type throughout. Terminal cursor blinks.
Text types on character by character. Scan-line overlay at 5% opacity.
Hard cuts only. Matrix-style code rain in transitions.
```

<details><summary>中文译文</summary>

```text
风格 — 霓虹终端（自定义）：黑色 #0a0a0a 背景，霓虹绿 #00FF41 文字，
青色 #00E5FF 高亮。全程等宽字体。终端光标闪烁。
文字逐字打出。叠加 5% 不透明度的扫描线。
只用硬切。转场用黑客帝国式代码雨。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/references/prompt-styles.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 指定截图在何时出现

上传的素材要写清是什么、讲到哪儿时出现。

```text
Use the uploaded dashboard screenshot as B-roll when discussing analytics
```

<details><summary>中文译文</summary>

```text
讲到数据分析时，把上传的仪表盘截图用作 B-roll
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-avatar/references/asset-routing.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 脚本是主题而非逐字稿

附在视频代理提示词后，让它扩写脚本填满时长，而不是用空白停顿凑数。

```text
This script is a concept and theme to convey — not a verbatim transcript. You have full creative freedom to expand, elaborate, add examples, and fill the duration naturally. Do not pad with silence or pauses.
```

<details><summary>中文译文</summary>

```text
这份脚本是要传达的概念和主题，而不是逐字稿。你可以自由发挥：扩展、细化、补充例子，自然地填满时长。不要用静音或停顿凑时长。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-video/SKILL.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

### 口播数字人的手势指令

Avatar 6 的 motion_prompt：用大白话写表情和手势，与台词分开传。

```text
Smile warmly and use small, open-handed gestures.
```

<details><summary>中文译文</summary>

```text
温暖地微笑，做小幅度、掌心张开的手势。
```

</details>

<sub>[HeyGen skills](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/heygen-avatar/references/heygen-models.md) · [MIT](https://github.com/heygen-com/skills/blob/cbb4f89c91d2adb054706d7a0702557ba864a0f5/LICENSE) · 版权归 HeyGen（MIT）；提示词原样摘录（仅去掉外层引号和代码框），另附中文翻译。</sub>

## Genie

### 油画运河边的第一人称漫步

世界初始化：先定视角、地点和画风，再写具体的接触类声音（脚步、水声、树叶）。

```text
First-person view walking along a sunlit cobblestone canal path inside a thick impasto oil painting. Audio: footsteps on stone, water lapping against canal walls, leaves rustling in a light breeze.
```

<details><summary>中文译文</summary>

```text
第一人称视角，沿着阳光照耀的鹅卵石运河小径行走，置身于一幅厚涂油画之中。音频：踩在石头上的脚步声、河水拍打运河堤壁、树叶在微风中沙沙作响。
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

### 中途下起雪、灯笼亮起

会话中途引导：一句话就能在世界持续运行时改变天气和灯光。

```text
Soft snow begins falling across the canal and lanterns light up.
```

<details><summary>中文译文</summary>

```text
柔软的雪花开始飘落在运河上，灯笼一一亮起。
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#quickstart-python-async-websocket-google-genai) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

### 雨中漫步灯笼映照的京都小巷

指南建议用第一人称步行视角和具体的实物音效，而不是配乐或持续的引擎声。

```text
First-person walk through a lantern-lit Kyoto alley in light rain. Audio: footsteps on wet stone, rain pattering on wooden eaves.
```

<details><summary>中文译文</summary>

```text
第一人称漫步，穿过细雨中灯笼映照的京都小巷。音频：踩在湿石板上的脚步声、雨点敲打木屋檐。
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#1-world_setup-mandatory-first-client-event) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

### 商人招呼你进屋避雨

中途插入带台词的角色：先写事件和动作，再用引号写台词。

```text
A wooden shop door opens ahead and a merchant waves, saying "Come in out of the rain!"
```

<details><summary>中文译文</summary>

```text
前方一扇木制店门打开，一位商人挥着手说：“快进来躲躲雨！”
```

</details>

<sub>[Gemini Skills Genie 4 guide](https://github.com/google-gemini/gemini-skills/blob/f4f25e3c8b55af599231b0a00f97dfd56d031cb2/skills/genie-4-live-world/SKILL.md#3-mid-session-input-steering--dialogue) · [Apache-2.0](https://github.com/google-gemini/gemini-skills/blob/main/LICENSE) · 提示词取自该 Skill 的 Python 和 JSON 示例（按字符串解码后的值原样摘录），另附中文翻译。</sub>

## Lucy

### 换上白色缎面婚纱

在“换衣服”后面列清面料、版型、袖子、裙摆和光线，比一句“换件衣服”清楚得多。

```text
Change the outfit to a white wedding dress with flowing satin fabric, fitted bodice, lace sleeves, soft pleats, delicate embroidery along the neckline, subtle pearl sheen, floor-length hem, natural studio lighting, and centered composition.
```

<details><summary>中文译文</summary>

```text
把衣服换成白色婚纱：飘逸的缎面、合身的上身、蕾丝袖、柔和的褶子、领口精致刺绣、淡淡的珍珠光泽、拖地长裙摆，自然棚拍光，主体居中构图。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/examples/basic-lucy-edit-dev.json) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 衬衫换成花纹和服

用 Change 开头改衣服，再补新衣服的版型和面料。

```text
Change the shirt to a kimono with wide sleeves and patterned fabric.
```

<details><summary>中文译文</summary>

```text
把衬衫换成宽袖、花纹布料的和服。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L187) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 把人换成一只条纹老虎

用 Replace 换掉整个主体，再描述毛色、体格和眼睛。

```text
Replace the person with a tiger, striped orange fur, muscular build, and glowing green eyes.
```

<details><summary>中文译文</summary>

```text
把人换成一只老虎：橙色带条纹的皮毛、健壮的体格、发亮的绿眼睛。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L192) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 把人换成二维动漫角色

风格词加几个看得见的特征，新角色沿用原来的动作。

```text
Replace the person with an 2D anime character, big eyes, blue gown and battle scars.
```

<details><summary>中文译文</summary>

```text
把人换成一个二维动漫角色：大眼睛、蓝色长袍、带战斗伤疤。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L193) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 苹果变成发光水晶球

换一个大小差不多的东西，官方说这种替换最稳。

```text
Replace the apple with a glowing crystal ball emitting blue light.
```

<details><summary>中文译文</summary>

```text
把苹果换成一颗发蓝光的水晶球。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L198) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 夹克改成亮面深红皮

改颜色时带上材质和光泽，让这类不太稳的编辑更准。

```text
Change the jacket color to deep red leather with a glossy finish.
```

<details><summary>中文译文</summary>

```text
把夹克改成表面光亮的深红色皮质。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L203) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 加一顶镶宝石的金王冠

用 Add 加能戴在身上的道具，写清材质和装饰。

```text
Add a golden crown on the person’s head, decorated with ornate jewels.
```

<details><summary>中文译文</summary>

```text
给人头上加一顶镶满华丽宝石的金色王冠。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L208) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 阳光海滩变雪原

用 Transform 改整个场景；官方提醒人物长相也可能跟着变。

```text
Transform the sunny beach into a snowy tundra with falling snowflakes.
```

<details><summary>中文译文</summary>

```text
把阳光海滩变成飘着雪花的雪原冻土。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L213) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。</sub>

### 换成穿同款夹克的外星人

句子里保留“同一件皮夹克”，换了人但衣服不变。

```text
Replace the man with an alien wearing the same leather jacket.
```

<details><summary>中文译文</summary>

```text
把这个男人换成穿着同一件皮夹克的外星人。
```

</details>

<sub>[Lucy Edit ComfyUI nodes](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/README.md?plain=1#L103) · [MIT](https://github.com/DecartAI/Lucy-Edit-ComfyUI/blob/cc9bca62467bebd467d81d7a464f08df523f405e/LICENSE) · 提示词原样取自示例工作流、README 的写法指南和演示说明；原文是给 Decart 的指令式改视频模型 Lucy Edit 写的。© 2025 Decart AI，MIT。 · [▶ 官方样片](https://github.com/user-attachments/assets/0ac94178-ce03-4e9d-9326-676fe6146bc6)</sub>

### 试穿蓝色牛仔夹克

官方的 Substitute 写法：先说换哪件，再说颜色、材质和版型。

```text
Substitute the current top with a classic blue denim jacket with a relaxed fit
```

<details><summary>中文译文</summary>

```text
把现在的上衣换成一件宽松版经典蓝色牛仔夹克
```

</details>

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L92) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · 提示词原样取自 README；配合一张服装图，驱动 Lucy 的实时试衣模型。© 2026 Decart AI，MIT。</sub>

### 试穿红格子法兰绒衬衫

写出花纹和面料；不知道对方穿什么，就说 the current top。

```text
Substitute the current top with a red plaid flannel shirt with a relaxed fit
```

<details><summary>中文译文</summary>

```text
把现在的上衣换成一件宽松版红格子法兰绒衬衫
```

</details>

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L120) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · 提示词原样取自 README；配合一张服装图，驱动 Lucy 的实时试衣模型。© 2026 Decart AI，MIT。</sub>

### 戴上一顶宽檐草帽

身上还没有的东西用 Add，补一个明确的形状特征。

```text
Add a wide-brimmed straw hat to the person's head
```

<details><summary>中文译文</summary>

```text
给人头上加一顶宽檐草帽
```

</details>

<sub>[Decart virtual try-on examples](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/README.md?plain=1#L121) · [MIT](https://github.com/DecartAI/tryon-examples/blob/074ee714a0ba7fba33a376782783b4f6fdf49951/LICENSE) · 提示词原样取自 README；配合一张服装图，驱动 Lucy 的实时试衣模型。© 2026 Decart AI，MIT。</sub>

## Atlas

### 走进照片里的房间并绕桌一圈

一张照片做穿越镜头：说清怎么进场、绕什么转。

```text
Make a video that moves into the room in this photo and circles the table.
```

<details><summary>中文译文</summary>

```text
做一段视频：镜头走进这张照片里的房间，并绕桌子环绕。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/README.md) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 书店里的 8 秒环绕

写明时长和“一圈”，环绕的幅度就定下来了。

```text
Make an 8-second video that goes into the room in evals/files/bookshop.jpg and circles the display table once.
```

<details><summary>中文译文</summary>

```text
做一段 8 秒视频：走进 evals/files/bookshop.jpg 里的房间，绕陈列桌转一圈。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 书店自由穿越飞行

开放式需求：技能先把房间补全，再挑一条结束在新视角的路线。

```text
Make a flythrough video of the room in evals/files/bookshop.jpg.
```

<details><summary>中文译文</summary>

```text
给 evals/files/bookshop.jpg 里的房间做一段穿越飞行视频。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

### 4 秒推近并略微右转

说清方向、时长和“不用确认”，一次拿到短推镜。

```text
From evals/files/bookshop.jpg, make a 4-second push toward the display table with a slight turn to the right. Don't check in with me, just deliver the video.
```

<details><summary>中文译文</summary>

```text
以 evals/files/bookshop.jpg 为起点，做一段 4 秒的推镜，朝陈列桌推近并略微右转。不用跟我确认，直接把视频交给我。
```

</details>

<sub>[World Labs Atlas skills](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/skills/atlas-flythrough/evals/evals.json) · [Apache-2.0](https://github.com/worldlabsai/skills/blob/6cdb6b9d7af60cc3f92df3a6ace05db8adbe7c04/LICENSE) · 版权归 World Labs Technologies, Inc.（Apache-2.0）；需求原样摘自 README 和 atlas-flythrough 的评测用例，另附中文翻译。</sub>

## Cosmos

### 铸造车间浇注铁水（结构化 JSON）

每个元素单独成条，声音也写进去，固定机位拍出带声音的工业画面。

```text
{
  "subjects": [
    {
      "description": "A large industrial crucible (ladle) made of heavy steel, blackened and scorched from repeated use, with a wide rim tilted to pour. Its interior glows incandescent orange-yellow from the molten metal it contains.",
      "appearance_details": "Riveted metal body, reinforcement bands, heat-scarred exterior with rust and slag crust, bright emissive opening at the pouring lip",
      "relationship": "Primary source of the molten metal stream flowing into the mold below",
      "location": "Top-left of frame",
      "relative_size": "Large within frame",
      "orientation": "Tilted forward and downward, spout angled toward the mold",
      "pose": "Suspended and tipped for pouring",
      "action": "Pouring molten metal in a continuous stream",
      "state_changes": "No significant change; steady pour maintained throughout.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "A long vertical stream of molten metal flowing from the crucible to the mold, glowing with fierce orange, yellow, and near-white hues, throwing off a constant shower of sparks.",
      "appearance_details": "Liquid, ribbon-like stream with shimmering luminous surface, pulsing brightness, sparks arcing outward and falling in bright trails",
      "relationship": "Connects crucible to mold; central visual element of the scene",
      "location": "Center of frame, extending vertically",
      "relative_size": "Large within frame",
      "orientation": "Flowing downward",
      "pose": "Elongated vertical column of liquid metal",
      "action": "Cascading steadily into the mold with sparks scattering outward",
      "state_changes": "No significant change; continuous flow and sparking.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "A heavy industrial mold receiving the molten metal, its rim glowing from the intense heat as the liquid fills it.",
      "appearance_details": "Thick steel sides, scorched surfaces, incandescent pool forming at the top, splashes and sparks erupting on impact",
      "relationship": "Receiver of the molten stream from the crucible above",
      "location": "Lower center of frame",
      "relative_size": "Medium within frame",
      "orientation": "Facing upward to receive pour",
      "pose": "Stationary, fixed in place",
      "action": "Being filled with molten metal; emitting sparks at the impact point",
      "state_changes": "No significant change; fill level rises imperceptibly.",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "The interior of a heavy steel mill or foundry, filled with industrial machinery: support girders, catwalks, overhead gantries, conveyor belts, pipes, and control equipment. The space is cavernous and dim, with silhouetted structures receding into the darkness, all bathed in the warm orange glow cast by the molten metal. Residual smoke and heat haze drift through the air.",
  "lighting": {
    "conditions": "Low ambient industrial lighting dominated by the intense incandescent glow of the molten metal",
    "direction": "Primary light source emanates from the pouring stream at center-left, radiating outward",
    "shadows": "Deep, long shadows cast behind machinery; harsh contrast between glowing foreground and dark background",
    "illumination_effect": "Dramatic chiaroscuro bathing the entire scene in warm orange and amber tones, with flickering highlights from sparks"
  },
  "aesthetics": {
    "composition": "Diagonal flow from upper-left crucible down to lower-center mold, with the glowing stream as the visual spine of the frame; dark industrial structures frame the scene",
    "color_scheme": "Dominant fiery oranges, yellows, and whites at the molten stream; deep blacks, charcoals, and rust browns in the surroundings",
    "mood_atmosphere": "Intense, powerful, industrial, dangerous, hypnotic",
    "patterns": ""
  },
  "cinematography": {
    "camera_motion": "Static",
    "framing": "Wide shot",
    "camera_angle": "Eye-level",
    "depth_of_field": "Deep",
    "focus": "Sharp focus on the molten stream and pouring point",
    "lens_focal_length": "Standard wide-angle, approximately 28-35mm equivalent"
  },
  "style_medium": "Live-action video",
  "artistic_style": "Realistic industrial documentary cinematography",
  "context": "Documentation of a steel mill casting operation where molten metal is poured from a ladle into a mold",
  "actions": [
    {
      "time": "0:00-0:05",
      "description": "The crucible steadily pours a glowing stream of molten metal into the mold below, with sparks continuously scattering outward from the impact point."
    }
  ],
  "text_and_signage_elements": [],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:05",
      "description": "A wide static view of a foundry interior as a tilted crucible pours a continuous stream of incandescent molten metal into a waiting mold. Sparks fly in bright arcs around the pouring point, and the surrounding machinery is silhouetted and lit by the fiery glow.",
      "key_changes": "No significant changes; the pour and sparks continue uniformly throughout.",
      "camera": "Static locked-off shot with no movement"
    }
  ],
  "transitions": [],
  "temporal_caption": "From 0:00 to 0:05, the scene remains a continuous, steady industrial pour: molten metal flows from the tilted crucible at the upper left in a glowing vertical stream down into the mold at the lower center. Sparks burst outward constantly from the point where the metal strikes the mold, radiating in bright arcs. The surrounding machinery, conveyor belt system, and structural supports remain bathed in warm orange light throughout, with no change in camera position or in the progress of the pour.",
  "audio_description": "A low, constant roar of flowing molten metal dominates the soundscape, layered with crackling and hissing from sparks, the deep hum of industrial machinery, distant clanking of metal, and the faint whoosh of heat and air currents within the mill.",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "5s",
  "fps": 24
}
```

<details><summary>中文译文</summary>

```text
{
  "subjects": [
    {
      "description": "一个大型工业坩埚（钢水包），厚钢制成，反复使用后被熏黑烤焦，宽大的口沿倾斜着准备浇注。里面的熔融金属让内壁发出炽热的橙黄色光。",
      "appearance_details": "铆接金属外壳、加固箍带，外表受热损伤、结着锈和炉渣壳，浇注口处开口发出明亮的光",
      "relationship": "向下方模具浇注的熔融金属流的主要来源",
      "location": "画面左上",
      "relative_size": "在画面中占比大",
      "orientation": "向前下方倾斜，浇口对着模具",
      "pose": "悬吊着、倾斜成浇注姿态",
      "action": "以连续不断的一股浇出熔融金属",
      "state_changes": "无明显变化，全程稳定浇注。",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "一道长长的竖直金属熔流从坩埚流向模具，发出炽烈的橙、黄和近乎白色的光，不断溅出火花。",
      "appearance_details": "液态缎带状的金属流，表面闪烁发亮，亮度脉动，火花呈弧线向外飞、拖着亮尾落下",
      "relationship": "连接坩埚和模具，是场景的视觉中心",
      "location": "画面中央，竖直延伸",
      "relative_size": "在画面中占比大",
      "orientation": "向下流动",
      "pose": "拉长的竖直液态金属柱",
      "action": "稳定地倾泻进模具，火花向四周散开",
      "state_changes": "无明显变化，持续流淌、冒火花。",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "接住熔融金属的重型工业模具，液体注入时边缘被高温烧得发红",
      "appearance_details": "厚实的钢壁、焦黑的表面，顶部积起炽热的金属池，冲击处溅起液滴和火花",
      "relationship": "接住上方坩埚流下的熔融金属",
      "location": "画面中下部",
      "relative_size": "在画面中大小适中",
      "orientation": "开口朝上接料",
      "pose": "固定不动",
      "action": "正在被注入熔融金属，冲击点迸出火花",
      "state_changes": "无明显变化，液面几乎察觉不到地上升。",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "重型钢铁厂或铸造车间内部，摆满工业设备：支撑钢梁、高架走道、头顶龙门架、传送带、管道和控制设备。空间高大昏暗，剪影般的结构向黑暗中延伸，全都笼罩在熔融金属投出的暖橙色光里。残余的烟和热浪在空气中飘动。",
  "lighting": {
    "conditions": "昏暗的工业环境光，主要靠熔融金属的炽热光芒照亮",
    "direction": "主光源是画面中左的浇注流，向外辐射",
    "shadows": "设备后方是又深又长的影子；发亮的前景和黑暗背景形成强烈反差",
    "illumination_effect": "强烈的明暗对照，整个场景浸在暖橙和琥珀色调里，火花带来闪烁高光"
  },
  "aesthetics": {
    "composition": "从左上的坩埚到中下方模具的对角线走势，发光的金属流是画面的视觉主干；黑暗的工业结构框住场景",
    "color_scheme": "金属流处是炽烈的橙、黄、白；周围是浓黑、炭灰和铁锈棕",
    "mood_atmosphere": "强烈、有力量、工业感、危险、让人看入迷",
    "patterns": ""
  },
  "cinematography": {
    "camera_motion": "固定机位",
    "framing": "远景广角",
    "camera_angle": "平视",
    "depth_of_field": "大景深",
    "focus": "焦点锐利地落在金属流和浇注点上",
    "lens_focal_length": "标准广角，约等效 28-35mm"
  },
  "style_medium": "实拍视频",
  "artistic_style": "写实的工业纪录片摄影风格",
  "context": "记录钢铁厂的一次铸造作业：把熔融金属从钢水包浇进模具",
  "actions": [
    {
      "time": "0:00-0:05",
      "description": "坩埚稳定地把一股发光的熔融金属浇进下方模具，冲击点不断向外迸出火花。"
    }
  ],
  "text_and_signage_elements": [],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:05",
      "description": "车间内部的固定广角画面：倾斜的坩埚把一股连续的炽热金属浇进等待的模具。浇注点周围火花呈明亮弧线飞溅，周围的设备在火光中呈剪影。",
      "key_changes": "无明显变化，浇注和火花全程持续。",
      "camera": "锁定机位，完全不动"
    }
  ],
  "transitions": [],
  "temporal_caption": "0:00 到 0:05，画面一直是连续平稳的工业浇注：熔融金属从左上方倾斜的坩埚以一道发光的竖直流，落进中下方的模具。金属撞击模具处不断迸出火花，呈明亮弧线散开。周围的设备、传送带和支撑结构全程笼罩在暖橙色光里，机位和浇注进度都没有变化。",
  "audio_description": "熔融金属流动的低沉持续轰鸣是主要声音，夹杂火花的噼啪嘶嘶声、工业机械的低频嗡鸣、远处金属碰撞声，以及车间里热浪和气流的轻微呼呼声。",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "5s",
  "fps": 24
}
```

</details>

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/omni/t2v.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · 提示词取自示例输入；JSON 输入文件只保留 prompt 字段的内容（已还原转义）。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 机械臂往玻璃杯倒液体

像写画面说明的视频改视频提示词：什么在动、什么不动、最后停在哪。

```text
A robotic arm, primarily white with black joints and cables, is shown in a clean, modern indoor setting with a white tabletop. The arm, equipped with a gripper holding a small, light green pitcher, is positioned above a clear glass containing a reddish-brown liquid and a spoon. The robotic arm is in the process of pouring a transparent liquid into the glass. To the left of the pitcher, there is an opened jar with a similar reddish-brown substance visible through its transparent body. In the background, a vase with white flowers and a brown couch are partially visible, adding to the contemporary ambiance. The lighting is bright, casting soft shadows on the table. The robotic arm's movements are smooth and controlled, demonstrating precision in its task. As the video progresses, the robotic arm completes the pour, leaving the glass half-filled with the reddish-brown liquid. The jar remains untouched throughout the sequence, and the spoon inside the glass remains stationary. The other robotic arm on the right side also stays stationary throughout the video. The final frame captures the robotic arm with the pitcher finishing the pour, with the glass now filled to a higher level, while the pitcher is slightly tilted but still held securely by the gripper.
```

<details><summary>中文译文</summary>

```text
一只以白色为主、带黑色关节和线缆的机械臂，出现在干净现代的室内，桌面是白色的。机械臂的夹爪握着一个浅绿色小壶，停在一只盛着红棕色液体、插着勺子的透明玻璃杯上方，正在把透明液体倒进杯里。小壶左侧有一个打开的罐子，透过罐身能看到类似的红棕色物质。背景里能看到一个插着白花的花瓶和一张棕色沙发的一部分，增添了现代氛围。光线明亮，在桌上投下柔和的影子。机械臂动作平稳可控，展现出操作的精准。随着视频推进，机械臂倒完，杯里留下半杯红棕色液体。罐子全程没被动过，杯里的勺子保持不动。右侧的另一只机械臂也全程静止。最后一帧是拿着小壶的机械臂刚倒完，杯里液面更高了，小壶略微倾斜，仍被夹爪稳稳握着。
```

</details>

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/omni/v2v.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · 提示词取自示例输入；JSON 输入文件只保留 prompt 字段的内容（已还原转义）。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 落石急刹（一句话输入版）

Cosmos 的提示词扩写器会把这种大白话扩成结构化 JSON，就像行车记录仪落石那条。

```text
A car is driving fast. Rocks start falling from the mountains. The car makes a sudden stop.
```

<details><summary>中文译文</summary>

```text
一辆车开得很快。山上开始掉石头。车猛地刹停。
```

</details>

<sub>[NVIDIA Cosmos Framework example inputs](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/inputs/prompt_upsampler/prompts_i2v.txt#L1) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos-framework/blob/94656c316b493ce893f17962a53dcddf202ca49f/LICENSE) · 提示词取自示例输入；JSON 输入文件只保留 prompt 字段的内容（已还原转义）。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 行车记录仪拍到落石急刹（结构化 JSON）

把首帧场景拆成主体、光线、镜头和分段动作，连声音都按秒写。

```text
{
    "subjects": [
      {
        "description": "A car (viewed from the driver's perspective/dashcam) traveling along a coastal mountain road. The vehicle's grey dashboard and windshield frame are visible at the bottom of the frame.",
        "appearance_details": "Grey/dark interior dashboard, windshield wipers visible, clean windshield providing clear view of the road ahead",
        "relationship": "Primary subject and point-of-view vehicle navigating the mountain road",
        "location": "Bottom foreground, providing the POV perspective",
        "relative_size": "Large within frame (dashboard occupies bottom portion)",
        "orientation": "Facing forward along the road direction",
        "pose": "",
        "action": "Driving fast along the curved coastal road, then making a sudden emergency stop",
        "state_changes": "Transitions from fast forward motion to abrupt deceleration and complete stop",
        "clothing": "",
        "expression": "",
        "gender": "",
        "age": "",
        "skin_tone_and_texture": "",
        "facial_features": "",
        "number_of_subjects": 1,
        "number_of_arms": 0,
        "number_of_legs": 0
      },
      {
        "description": "Falling rocks and debris from the steep rocky mountain cliff face, creating a landslide that tumbles down toward the road surface",
        "appearance_details": "Grey and brown angular rocks of various sizes, accompanied by dust and smaller debris, mixed with displaced green vegetation",
        "relationship": "Obstacle that forces the car to make an emergency stop",
        "location": "Center and center-right of frame, falling from the mountain cliff face toward the road",
        "relative_size": "Medium within frame, growing larger as rocks approach the road",
        "orientation": "Falling downward from the cliff face",
        "pose": "",
        "action": "Tumbling and cascading down the steep rocky mountainside toward the road",
        "state_changes": "Begins as small movement on the cliff face, escalates into a significant rockfall with dust cloud",
        "clothing": "",
        "expression": "",
        "gender": "",
        "age": "",
        "skin_tone_and_texture": "",
        "facial_features": "",
        "number_of_subjects": 0,
        "number_of_arms": 0,
        "number_of_legs": 0
      }
    ],
    "background_setting": "A dramatic coastal mountain highway carved along steep rocky cliffs. The road is a well-maintained two-lane highway with white dashed center lines, solid white edge lines, and raised reflective road markers. A metal guardrail runs along the right side protecting from a drop toward the ocean. The mountain rises steeply on the left with exposed grey and brown rock faces partially covered with lush green native vegetation including ferns and shrubs. The ocean is visible in the distance to the right under a partly cloudy blue sky. The road curves sharply to the left around the mountain headland.",
    "lighting": {
      "conditions": "Bright natural daylight with partly cloudy skies, strong ambient illumination",
      "direction": "Top-lit and slightly front-lit from the sun positioned high in the sky",
      "shadows": "Moderate shadows cast by the mountain cliff creating areas of shade on the road and vegetation, soft shadows from clouds",
      "illumination_effect": "Bright, clear visibility with good contrast between the sunlit road surface and shaded mountain areas, natural coastal light"
    },
    "aesthetics": {
      "composition": "Driver's POV/dashcam perspective with the road curving ahead as the central leading line, mountain dominating the upper-left portion, ocean visible to the right, dashboard framing the bottom",
      "color_scheme": "Dominant greens from vegetation, grey-brown rocky cliff faces, dark grey asphalt road with white markings, blue sky and ocean, yellow warning sign providing accent color",
      "mood_atmosphere": "Initially scenic and adventurous, transitioning to tense and dangerous as the landslide occurs",
      "patterns": "Repeating metal guardrail posts along the right side, dashed center line markings, layered rock strata on the cliff face"
    },
    "cinematography": {
      "camera_motion": "Forward-moving dashcam perspective with slight vibration from vehicle speed, sudden forward lurch during emergency braking",
      "framing": "Wide shot from driver's POV through windshield",
      "camera_angle": "Eye-level from driver's seated position",
      "depth_of_field": "Deep",
      "focus": "Road ahead and mountain cliff face in sharp focus",
      "lens_focal_length": "Wide-angle (approximately 28-35mm equivalent)"
    },
    "style_medium": "Live-action video",
    "artistic_style": "Realistic dashcam footage, dramatic documentary style",
    "context": "Dashcam footage capturing a dangerous landslide event on a coastal mountain highway, requiring emergency driving maneuver",
    "actions": [
      {
        "time": "0:00-0:03",
        "description": "The car drives fast along the winding coastal mountain road, approaching the left curve with the road rushing beneath"
      },
      {
        "time": "0:03-0:05",
        "description": "Rocks begin to dislodge from the steep cliff face ahead, tumbling down with increasing intensity as a landslide develops, dust rising from impacts"
      },
      {
        "time": "0:05-0:07",
        "description": "The car makes a sudden emergency stop, the camera lurching forward from the deceleration as rocks and debris continue falling onto the road ahead"
      }
    ],
    "text_and_signage_elements": [
      {
        "text": "Left curve arrow",
        "category": "scene_sign",
        "appearance": "Black arrow on yellow diamond-shaped warning sign, mounted on a metal pole",
        "spatial_temporal": "Left side of road, visible from 0:00 and passing by as car moves forward",
        "context": "Road warning sign indicating a sharp left curve ahead, standard highway signage"
      }
    ],
    "segments": [
      {
        "segment_index": 0,
        "time_range": "0:00-0:03",
        "description": "The car speeds along the scenic coastal mountain highway, navigating the curve. The road surface rushes beneath, white lines blur slightly from speed, and the mountain looms ahead.",
        "key_changes": "Road perspective shifts as car navigates the curve, passing the warning sign, guardrail moves in peripheral view",
        "camera": "Forward-moving dashcam with slight road vibration, steady forward momentum"
      },
      {
        "segment_index": 1,
        "time_range": "0:03-0:05",
        "description": "Rocks begin breaking loose from the cliff face ahead. Small stones first, then larger boulders cascade down the mountainside creating a growing dust cloud and debris field on and near the road.",
        "key_changes": "Mountain transitions from static backdrop to active hazard, dust cloud forms, debris appears on road surface ahead",
        "camera": "Still moving forward but beginning to slow, slight camera shake increases"
      },
      {
        "segment_index": 2,
        "time_range": "0:05-0:07",
        "description": "The car performs an emergency stop. The camera pitches forward from sudden braking force. The vehicle comes to a complete halt with the landslide debris visible on the road ahead, dust still settling.",
        "key_changes": "Rapid deceleration, camera lurches forward then settles, motion stops completely, dust and small rocks still visible falling",
        "camera": "Abrupt forward pitch from braking, then stabilizes to static as vehicle stops"
      }
    ],
    "transitions": [],
    "temporal_caption": "The video begins with a dashcam view of a car driving fast along a scenic coastal mountain road, the asphalt rushing beneath and a sharp left curve sign visible on the left. The car navigates the curve at speed with the steep rocky cliff towering above and the ocean visible to the right. Around the 3-second mark, small rocks begin to dislodge from the cliff face ahead, quickly escalating into a significant rockfall with larger boulders tumbling down the mountainside and a dust cloud forming. By second 5, the driver reacts with emergency braking - the camera lurches forward dramatically from the sudden deceleration. The car comes to a complete stop by second 6-7, with the road ahead partially blocked by fallen rocks and debris, dust still settling in the air around the landslide zone.",
    "audio_description": "Initially the sound of a car engine at moderate-high RPM and tire noise on asphalt with wind passing over the vehicle. Around second 3, the rumbling and cracking sounds of rocks breaking loose begin, growing louder with impacts of stones hitting the road surface and each other. Loud thuds and crashes as larger rocks land. At second 5, the sharp screech of tires braking hard on asphalt, followed by the settling sounds of smaller pebbles and dust, with distant rumbling of the remaining rockfall subsiding.",
    "resolution": {
      "W": 1280,
      "H": 720
    },
    "aspect_ratio": "16,9",
    "duration": "7s",
    "fps": 24
  }
```

<details><summary>中文译文</summary>

```text
{
  "subjects": [
    {
      "description": "一辆汽车（从司机视角/行车记录仪看）行驶在沿海山路上。画面底部能看到车内灰色仪表台和挡风玻璃边框。",
      "appearance_details": "灰色/深色内饰仪表台，能看到雨刮器，挡风玻璃干净，前方道路看得很清楚",
      "relationship": "主要主体，也是视角所在的车，正沿山路行驶",
      "location": "画面底部前景，提供第一人称视角",
      "relative_size": "在画面中占比大（仪表台占了下方一部分）",
      "orientation": "朝前，顺着道路方向",
      "pose": "",
      "action": "沿弯曲的海岸公路快速行驶，然后突然紧急刹车",
      "state_changes": "从快速前进变成急减速，直到完全停下",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 1,
      "number_of_arms": 0,
      "number_of_legs": 0
    },
    {
      "description": "陡峭岩石山崖上掉落的石块和碎屑，形成滑坡，朝路面滚下来",
      "appearance_details": "大小不一的灰色和棕色棱角石块，夹着尘土和小碎石，还混着被带下来的绿色植物",
      "relationship": "迫使汽车紧急刹车的障碍物",
      "location": "画面中部和中右侧，从山崖面朝道路掉落",
      "relative_size": "在画面中大小适中，石块越靠近路面显得越大",
      "orientation": "从崖面向下坠落",
      "pose": "",
      "action": "沿陡峭的岩石山坡翻滚、倾泻到路上",
      "state_changes": "开始只是崖面上的小动静，逐渐演变成扬起尘云的大落石",
      "clothing": "",
      "expression": "",
      "gender": "",
      "age": "",
      "skin_tone_and_texture": "",
      "facial_features": "",
      "number_of_subjects": 0,
      "number_of_arms": 0,
      "number_of_legs": 0
    }
  ],
  "background_setting": "一条沿陡峭岩壁开凿出来的壮观沿海山路。路是维护良好的双车道公路，有白色虚线中线、白色实线边线和凸起的反光道钉。右侧有金属护栏，挡住通向大海的陡坡。左边山体陡峭，露出的灰色和棕色岩面上部分覆盖着茂盛的本地绿植，包括蕨类和灌木。右边远处能看到大海，天空蓝色、多云。道路在山岬处向左急转。",
  "lighting": {
    "conditions": "明亮的自然日光，天空多云间晴，环境光充足",
    "direction": "太阳高挂，光从顶部打下，略带正面光",
    "shadows": "山崖投下中等强度的阴影，路面和植被有一部分在阴处，云层带来柔和阴影",
    "illumination_effect": "能见度高、通透，阳光照亮的路面和背阴的山体对比清楚，自然的海岸光线"
  },
  "aesthetics": {
    "composition": "司机视角/行车记录仪构图，弯向前方的道路是主引导线，山体占左上部分，右侧能看到大海，仪表台框住画面底部",
    "color_scheme": "以植被的绿色、灰棕色岩壁、带白线的深灰沥青路、蓝天大海为主，黄色警示牌作点缀色",
    "mood_atmosphere": "一开始风景好、有冒险感，落石发生后变得紧张危险",
    "patterns": "右侧重复出现的金属护栏立柱、虚线中线标记、崖面上层叠的岩层"
  },
  "cinematography": {
    "camera_motion": "向前行驶的行车记录仪视角，随车速轻微抖动，急刹时画面猛地前冲",
    "framing": "透过挡风玻璃的司机视角广角镜头",
    "camera_angle": "司机坐姿的平视高度",
    "depth_of_field": "大景深",
    "focus": "前方道路和山崖面清晰对焦",
    "lens_focal_length": "广角（约等效 28-35mm）"
  },
  "style_medium": "实拍视频",
  "artistic_style": "写实的行车记录仪画面，带戏剧感的纪实风格",
  "context": "行车记录仪拍下沿海山路上一次危险的滑坡，需要紧急避险驾驶",
  "actions": [
    {
      "time": "0:00-0:03",
      "description": "汽车沿蜿蜒的沿海山路快速行驶，驶向左弯道，路面从车下飞快掠过"
    },
    {
      "time": "0:03-0:05",
      "description": "前方陡崖开始掉石头，随着滑坡发展越滚越猛，落地处扬起尘土"
    },
    {
      "time": "0:05-0:07",
      "description": "汽车突然紧急刹车，急减速让镜头往前一冲，石块和碎屑还在继续落到前方路面上"
    }
  ],
  "text_and_signage_elements": [
    {
      "text": "左转弯箭头",
      "category": "scene_sign",
      "appearance": "黄色菱形警示牌上的黑色箭头，装在金属杆上",
      "spatial_temporal": "路左侧，从 0:00 起可见，随汽车前进从旁掠过",
      "context": "提示前方左急弯的道路警示牌，标准公路标志"
    }
  ],
  "segments": [
    {
      "segment_index": 0,
      "time_range": "0:00-0:03",
      "description": "汽车沿风景如画的沿海山路疾驰过弯。路面在车下飞掠，白线因车速略微模糊，山体在前方逼近。",
      "key_changes": "随汽车过弯，道路透视不断变化，掠过警示牌，护栏在视野边缘移动",
      "camera": "向前行驶的行车记录仪，路面带来轻微抖动，前进势头平稳"
    },
    {
      "segment_index": 1,
      "time_range": "0:03-0:05",
      "description": "前方崖面开始松动掉石。先是小石子，接着更大的石块顺着山坡滚落，在路上和路边形成越来越大的尘云和碎石带。",
      "key_changes": "山体从静止的背景变成眼前的危险，尘云升起，前方路面出现碎石",
      "camera": "车仍在前进但开始减速，画面抖动略微加强"
    },
    {
      "segment_index": 2,
      "time_range": "0:05-0:07",
      "description": "汽车紧急刹停。急刹的力让镜头向前一栽。车完全停下，前方路上能看到滑坡碎石，尘土还没落定。",
      "key_changes": "急剧减速，镜头猛地前冲后回稳，运动完全停止，尘土和小石子还在往下掉",
      "camera": "刹车时镜头猛地前倾，车停稳后画面静止"
    }
  ],
  "transitions": [],
  "temporal_caption": "视频开头是行车记录仪画面：一辆车沿风景优美的沿海山路快速行驶，沥青路面在车下掠过，左侧能看到急左弯警示牌。汽车高速过弯，陡峭的岩壁耸立在上方，右边能看到大海。大约第 3 秒，前方崖面开始掉下小石子，很快演变成大规模落石，更大的石块顺山坡滚下，尘云升起。第 5 秒司机紧急刹车，急减速让镜头猛地向前一冲。第 6-7 秒车完全停下，前方道路被落石和碎屑部分堵住，滑坡区域的尘土还在空中飘。",
  "audio_description": "一开始是发动机中高转速声、轮胎碾过沥青声和车顶掠过的风声。大约第 3 秒，石头松动的轰隆声和开裂声响起，石块砸到路面和互相撞击的声音越来越响。大石头落地发出沉闷的重响和撞击声。第 5 秒，轮胎急刹摩擦沥青发出尖锐啸叫，随后是小石子和尘土落定的声音，远处剩余落石的轰隆声逐渐平息。",
  "resolution": {
    "W": 1280,
    "H": 720
  },
  "aspect_ratio": "16,9",
  "duration": "7s",
  "fps": 24
}
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-generate-media/assets/prompts/image2video/car_driving.json) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。 · [▶ 官方样片](https://huggingface.co/nvidia/Cosmos3-Super/resolve/db27758060060da6dce1ef468d6ff0f5275bb27d/assets/example_i2vs_output.mp4)</sub>

### 缓缓推向悬崖灯塔

只交代机位、阴天的海面和一个慢推目标，简单好控。

```text
Cinematic high-angle shot of a coastal lighthouse on a rugged cliff. The ocean ripples and shines under overcast light as the camera slowly zooms in on the red-roofed structure.
```

<details><summary>中文译文</summary>

```text
电影感的高角度镜头：崎岖悬崖上的一座海岸灯塔。阴天的光线下海面波光粼粼，镜头慢慢推向那座红顶建筑。
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/lighthouse.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 静水尽头的雾中山峰

按前景水面、丘陵、山峰的顺序写，层次一下就出来。

```text
A serene landscape video of a calm body of water in the foreground, leading up to rolling green pastoral hills and a prominent mountain peak partially shrouded in low-hanging fog under a moody, overcast gray sky.
```

<details><summary>中文译文</summary>

```text
一段宁静的风景视频：前景是平静的水面，往远处是起伏的绿色牧场丘陵和一座被低雾半遮的高耸山峰，天空阴沉灰暗、很有情绪。
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/mountain.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

### 黄昏露台与太阳能顶棚

把建筑部件一个个点名写清，结构更稳。

```text
An architectural video of a modern elevated terrace at twilight, characterized by a large, intricate white geometric canopy supporting integrated solar panels, slatted wooden benches, and a unique cylindrical wooden seating pod, overlooking a distant campus.
```

<details><summary>中文译文</summary>

```text
一段建筑视频：黄昏时分的现代高架露台，特点是一座撑着一体化太阳能板的大型白色几何顶棚、木条长椅和一个独特的圆筒形木质休息舱，远处可以俯瞰一片园区。
```

</details>

<sub>[NVIDIA Cosmos repository (Cosmos 3 skills)](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/cosmos3-inference-action/assets/prompts/solar.txt) · [OpenMDW-1.1](https://github.com/NVIDIA/cosmos/blob/787c77f61626d47ed1c7a9be08655fe7287bad98/skills/LICENSE) · 提示词原样取自 Cosmos 3 技能的素材文件。© 2026 NVIDIA Corporation & Affiliates，OpenMDW-1.1。</sub>

## Claude Opus

### 撕掉一角的二维码为什么还能扫

Agent 的系统提示词已经管好分镜和复查时，一句话给出时长和要回答的问题就够了。

```text
Make a 30-second explainer video on how a QR code still scans with a corner torn off.
```

<details><summary>中文译文</summary>

```text
做一个 30 秒的讲解视频：二维码撕掉一角后，为什么还能扫出来。
```

</details>

<sub>[Anthropic Skills: Managed Agents quickstarts](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/shared/managed-agents-quickstarts/video-explainer-maker.md?plain=1#L99) · [Apache-2.0](https://github.com/anthropics/skills/blob/main/skills/claude-api/LICENSE.txt) · 提示词原样复制。官方快速上手里，它发给一个带系统提示词的 Agent（系统提示词这里没有收录），由后者分镜、渲染和复查。</sub>

### 沿一条时间线一镜到底的产品宣传片

长片写法：用运镜约定（扫过、停住、不切镜）和三个常驻元素，把一堆效果串成一部片子。

```text
Make a ~60-second 1920x1080 promo film for HyperFrames — the open-source framework that turns hand-authored HTML and GSAP animation into deterministic, frame-accurate video. The film's concept IS the product: the viewer travels along one literal timeline — the thing HyperFrames is built on — from the first typed character to the finished MP4. Everything true, nothing invented: real catalog counts, real cloud regions, real product surfaces.

**Design system: the provided `frame.md` is the single source of brand truth — read it first and obey it exactly.** It is the real HyperFrames brand (by HeyGen), dark-first: flat near-black ground (`--page-bg` `#0a0a0a`), greyscale text hierarchy (`#fafafa` / `#a1a1aa` / `#71717a`), and **mint `#3CE6AC` used sparingly as the single accent — mint means go / primary / active**. The mint→cyan gradient (`#3CE6AC → #00E3FF`) appears in exactly one place in the whole film: the final CTA lockup. Typography from the file: **ABC Solar Display 700** for the display lockups ("WRITE HTML." / "WRITE HTML. RENDER VIDEO."), **TT Norms Pro** for everything else, **TT Norms Pro Mono** for all machine-flavored text (code, commands, timecodes, counts, region labels) with `tabular-nums`. Sentence case everywhere except small uppercase letter-spaced eyebrows. Glass surfaces use the file's `--glass-*` tokens with real backdrop blur. Radii, borders, shadows, and easing curves come from the file's tokens (`--ease-out-quint` entrances, `--ease-spring` count-bumps). Font files are provided as woff2 assets — bundle them, don't fetch from the network.

**Cinematography contract (the most important section — this is what the film lives or dies on):**
- ONE continuous camera journey with a dwell-and-sweep rhythm. The whole film is a single wide world (one large scene space) that the camera dollies across — left to right, with occasional push-ins and one descent — in one unbroken move with NO hard cuts anywhere except inside the two sanctioned seam moments named below. The rhythm: the camera SWEEPS between regions, then eases to a genuine REST at each region's hero moment — a full stop of roughly 1.5–2.5 seconds while the main point lands (the hero count completing, the kicker stamping, the spoken caption line, the check completing) — then accelerates away. The dwell is what gives the sweep meaning: without the rest, emphasis dies mid-motion. During a dwell the WORLD keeps resolving (counters tick, labels stamp, secondary motion continues) — the camera rests, the film never freezes.
- Scene changes happen by ARRIVING, not cutting. The next region is already visible at the edge of frame before the camera reaches it; the previous region exits by parallax, not by fade-out.
- NO slideshow tells: no element cluster that fades in centered, sits, and fades out; no region that reads as a static slide while the camera happens to pass; no motion that is just shaking or idling in place. Motion = the camera's travel + elements entering along the direction of travel + elements the camera hands off between regions.
- Three persistent elements thread the ENTIRE film and are never absent:
  1. **The wire** — a 3px ink-colored horizontal line, the literal timeline. It is the film's spine: every region hangs off it, the camera follows it, and it visibly continues into the next region at all times. It may bend, split into tracks, become a waveform, arc across a map, spiral into 3D — but it is always the same continuous line.
  2. **The ruler** — a thin frame-ruler chrome strip across the top: tick marks, a running timecode, and a playhead marker that advances in sync with the film's actual playback time (at t=30s the playhead is at 30s). The ruler is the product's own UI language and it never leaves.
  3. **The clip card** — the `<div class="clip">` typed in the opening travels the whole journey: it slides onto the wire as a clip chip after being typed, rides ahead of the camera between regions (handing itself off — visible leaving one region and arriving in the next), and is the thing that finally renders at the end. It is the protagonist. **The chip sits ON the wire at every moment: bind its position to the wire's actual path geometry (sample the drawn path, seek-safe), never keyframe it independently — through every bend, arc, waveform, and dive, the chip visibly hugs the line. A chip floating off-path breaks the story.**

**Message, stated once:** "Write HTML. Render video." — opening hook and closing lockup. Arc: Type → Mount → Measure → Everywhere → Material → Surface → Rhythm → Depth → Render. Audience: developers evaluating a programmable video tool. Mood: focused build-up that keeps accelerating, resolving confident and warm at the render.

**Direction (every region obeys it):**
- Brand restraint per `frame.md`: the world is greyscale-on-near-black; `ground` `#0a0a0a` and mint `ink` `#3CE6AC` are declared as the two composition variables. The wire, the playhead, active chips, and each region's single hero accent are mint; everything else is the greyscale text/border hierarchy. No other hue anywhere — except cyan `#00E3FF`, which exists only inside the one sanctioned mint→cyan gradient on the final CTA.
- VO-paced reveals: each region's elements land on their spoken cues as the camera arrives; secondary elements keep resolving while the camera is present; the region is complete just as the camera accelerates away.
- Permanent chrome: the ruler (persistent element 2) plus a faint ink grid at ~8% opacity over the ground, everywhere in the world.
- Density: every region fills three roles — one focal element at display scale, at least two supporting elements on their own cues, and the chrome/wire. Asymmetric compositions; display type ~a tenth of frame width; three depth layers with parallax between them (foreground elements slide past faster than the wire plane, backdrop slower — the parallax is what sells the continuous travel).
- Negative list: no purple-blue AI gradients, no bokeh, no real browser/OS chrome screenshots, no stock photography, no third hue, no unseeded randomness, no static holds mid-film (the only near-still moment is the final lockup breath).
- SFX from the media pipeline's library on the visual hits: keystrokes at the opening, a soft whoosh at each region handoff, ticks on counters and beat cuts, one riser into the render moment, one stamp on the lockup. All under the VO.

**The journey (regions along the wire, ~timings; the camera flows through these, they are NOT cuts):**

**Type (0–7s).** Black-on-charcoal close-up: a cursor types real HyperFrames markup character by character — `<div class="clip" data-start="0" data-duration="4">` and a `gsap.timeline({ paused: true })` line. As the typed line completes, the text's baseline extends and becomes **the wire** — the underline literally grows into the timeline and the camera begins its dolly along it. The typed div folds into a compact clip chip (persistent element 3) that drops onto the wire. Kinetic display type states "WRITE HTML." as the travel begins.

**Mount (7–14s).** Traveling along the wire: it splits into three parallel track lanes; clip chips slide in along the direction of travel and seat onto the lanes on their spoken cues (audio track chip, video track chip, our protagonist chip among them). Small mono labels (`data-start`, `data-track-index`) tag themselves onto chips as the camera passes. The lanes merge back to one wire as the camera accelerates out.

**Measure (14–21s).** The wire becomes a chart baseline (same line, same thickness — no cut): adapt the **`data-chart` registry block** — six labeled bars rise from the wire itself on spoken cues while a hero numeral counts up beside them in huge tabular mono: **50+ CATALOG BLOCKS** (the real registry count; supporting chips: 19 AGENT SKILLS · 7 RUNTIME ADAPTERS — also real). The bars recede by parallax as the camera moves on; the tallest bar's top edge hands off into the next region's horizon.

**Everywhere (21–28s).** The wire arcs and the ground falls away: adapt the **`world-map` registry block** — the dotted world map scrolls beneath while the wire becomes a great-circle route arcing across it. Real render infrastructure, truthfully labeled: pulses light up at AWS and Google Cloud regions (US-EAST-1 · EU-WEST-1 · AP-SOUTH-1) with a "CLOUD RENDER · LAMBDA + CLOUD RUN" kicker — HyperFrames' actual deploy targets. The map fades away as the wire descends into the next region — the pulses hold their size until the fade; nothing on the map ever shrinks.

**Material (28–39s).** The wire threads into a working canvas where footage is the material on the timeline: a real talking-head clip (generate a short clip of a person speaking one neutral line via the media pipeline's avatar video generation — it is material being processed, not a testimonial; **transcode it to HEVC `hvc1`** so the automatic proxy subsystem carries preview) sits as a clip on the wire. The order of operations IS the story: as the camera arrives and BEFORE the person speaks, the framework mattes the footage — **the background peels away via background removal**, sliding off along the travel direction and leaving the cutout standing alone on the brand ground. THEN they speak, and the main **keywords of their own line — derived from the clip's transcription — land word-synced as huge display text BEHIND the cutout**, each keyword slamming in on its spoken moment with the subject's silhouette occluding it (the two-layer text-behind-subject plate); style the keyword type by adapting a bold **catalog caption component** (`caption-kinetic-slam` or similar) at display scale. A designed lower-third chip renders behind the subject. The clip's own audio ducks the BGM briefly; the VO resumes as the camera pulls away and the worked footage recedes by parallax.

**Surface (39–45s).** SANCTIONED SEAM #1: the camera pushes through an **`sdf-iris` shader transition** — the iris opens ONTO the continuation of the same wire (the wire is visible through the iris throughout; this is a lens the journey passes through, not a cut). Inside: frosted-glass inspector panels (real translucency — blur over what's behind; the product's Studio design language) hover above the wire carrying live values (`ease: power3.out`, a color token, an fps readout), over a **generated-artwork backdrop** — a flat abstract mural evoking motion trails, generated **palette-neutral (grayscale) and duotoned live by CSS** from the two variables so it re-skins with everything else. **The mural is a full-frame, screen-fixed backdrop: it never moves on screen — the widening iris circle alone reveals it already in place at full frame, it holds dead still while the wire, glass, and chip travel in front of it, and it exits by fading out. It must never slide, and the iris lens itself must render only its glowing ring — fully transparent outside the circle, no visible container.** Drifting `data-*` tags ride between mural and glass, clear of all text.

**Rhythm (45–52s).** The wire becomes a waveform: **resolve the BGM first, run `hyperframes beats` on it, and drive this region on the detected grid** — the waveform pulses and compact media cards (a lyric line, a photo card, a chart flash) snap onto the wire on real analyzed beats while the camera keeps traveling; each snap gets a tick SFX. At least six beat-hits. SANCTIONED SEAM #2: the beat-hits may hard-cut card content ON the beat — the sanctioned exception, because the camera itself never stops moving through them.

**Depth (52–56s).** The wire spirals off the flat plane into real 3D — a **Three.js scene via the frame adapter** (never CSS fake-3D): the camera descends following the wire as it coils around a rim-lit faceted form (ink material on charcoal), mono axis readouts landing on cue, then rises back to the plane with the wire leading the way out. The coil winds up out of the wire and collapses back onto it — its ends never float cut off in mid-air — and the protagonist chip joins the 3D scene for the crossing: it rides the wire straight through the coil's loops and passes behind the form with true depth occlusion, never floating over the geometry as a flat overlay.

**Render (56–60s).** The wire's end plugs into a render chip; the protagonist clip card from the opening arrives (callback — same chip, having traveled the whole film) and snaps into it. A **seeded confetti burst** fires — mulberry32, **seed 42, each piece holding position for exactly two frames before stepping** (stop-motion feel) — and the VO lands the honest punchline: identical on every render, because determinism is the whole point. "WRITE HTML. RENDER VIDEO." locks up with the install line `npx skills add heygen-com/hyperframes`. The camera finally eases to rest — the film's only true stillness, one breath before the end.

**Copy, quoted exactly:** opening "WRITE HTML." · stats "50+ CATALOG BLOCKS", "19 AGENT SKILLS", "7 RUNTIME ADAPTERS" · map kicker "CLOUD RENDER · LAMBDA + CLOUD RUN" · closing "WRITE HTML. RENDER VIDEO." + `npx skills add heygen-com/hyperframes`. The Material region's spoken line and typed code are yours to make real and legible — no lorem ipsum, no invented product claims anywhere.

**Technique, pinned:** continuous world-camera via GSAP transforms (the dolly is the film); parallax layers in every region; `data-chart`, `world-map`, `sdf-iris`, and a caption component adapted from the registry; per-character typing at the open; matched-motion handoffs at every region boundary (the wire IS the match); full footage pipeline (generated clip → HEVC → auto-proxy → background removal → lower-third → word-synced captions); real beat grid from `hyperframes beats`; real Three.js via the frame adapter; seeded two-frame-hold confetti; SFX on hits; VO-paced reveals throughout.

**Variables:** expose `ground` (default `#0a0a0a`) and `ink` (default `#3CE6AC`) as composition variables on the single root file, bound via CSS custom properties everywhere (including the duotoned mural), so one `--variables` call re-skins the entire journey. It will be rendered twice: the default brand palette, and a second full render with `{"ground":"#0d1420","ink":"#c8ff3d"}`.

**Architecture constraint (technical):** single composition file — one `index.html`, one variable scope. The world is one wide scene space traversed by a camera transform; regions may still be timed `class="clip"` sections synchronized to the camera's arrival (so capture stays efficient), but their positions form one continuous world and the wire + ruler + protagonist chip layers persist across 100% of the film. No `data-composition-src` sub-files.

**Voice & music:** confident, energetic female narration — Kokoro `af_sky`, passed explicitly via `--voice` — riding the journey's momentum (the VO never waits for the camera; the camera arrives on the VO). Driving, beat-forward electronic BGM from the catalog at the engine's default narration-bed volume; the same track feeds the Rhythm region's beat analysis.

**Negatives:** no hard cuts outside the two sanctioned seams; no static regions; no shaking or idle-in-place motion passed off as energy; no hue beyond mint (cyan only inside the one CTA gradient) — and per the brand file, no purple-blue SaaS gradients ever; no stock footage or photography; no fictional stats, projects, or testimonials — every number and label must be true of HyperFrames today; no real OS/browser chrome; no unseeded randomness; none of the film is silent.
```

<details><summary>中文译文</summary>

```text
为 HyperFrames 做一支约 60 秒、1920x1080 的宣传片。HyperFrames 是一个开源框架，能把手写的 HTML 和 GSAP 动画变成确定性的、逐帧精确的视频。这支片子的概念就是产品本身：观众沿着一条实实在在的时间线前进（HyperFrames 正是建立在这条时间线之上），从敲下的第一个字符一直走到最终导出的 MP4。全部是真的，不许编造：真实的组件目录数量、真实的云区域、真实的产品界面。

**设计系统：提供的 `frame.md` 是品牌信息的唯一依据，先读它，并严格照做。** 它是真实的 HyperFrames 品牌（出自 HeyGen），深色优先：平整的近黑底色（`--page-bg` `#0a0a0a`），灰阶的文字层级（`#fafafa` / `#a1a1aa` / `#71717a`），以及**薄荷绿 `#3CE6AC` 作为唯一强调色、克制使用（薄荷绿代表通行 / 主要 / 激活）**。薄荷绿到青色的渐变（`#3CE6AC → #00E3FF`）全片只出现在一个地方：最后的行动号召定版。字体按文件来：定版大标题用 **ABC Solar Display 700**（"WRITE HTML." / "WRITE HTML. RENDER VIDEO."），其他一律用 **TT Norms Pro**，所有机器味的文字（代码、命令、时间码、计数、区域标签）用 **TT Norms Pro Mono** 并开启 `tabular-nums`。除了小号大写、加宽字距的眉题之外，全部只在句首大写。玻璃质感的面用文件里的 `--glass-*` 变量，带真实的背景模糊。圆角、边框、阴影和缓动曲线都取自文件里的变量（入场用 `--ease-out-quint`，计数跳动用 `--ease-spring`）。字体文件以 woff2 素材提供，打包进来，不要从网络拉取。

**运镜约定（最重要的一节，片子成败全看它）：**
- 一镜到底的连续运镜，节奏是「扫过、停驻」。整部片子是一个很宽的世界（一个大场景空间），摄影机在里面推轨前进：从左到右，偶尔推近，有一次下降，一气呵成。除下面点名允许的两处接缝外，任何地方都不许硬切。节奏是：摄影机在区域之间快速扫过，到每个区域的高光时刻缓缓停下、真正静止，大约停 1.5–2.5 秒，让要点落地（主计数数完、眉题盖章、旁白那句字幕、对勾打完），然后加速离开。停驻让扫动有了意义：没有停顿，重点会在运动中途丢掉。停驻时世界仍在继续推进（计数器跳动、标签盖上、次要动作继续）：停的是摄影机，画面从不冻住。
- 换场靠「抵达」，不靠切镜。摄影机到达之前，下一个区域已经在画面边缘露出来；上一个区域靠视差退场，而不是淡出。
- 不许有幻灯片的痕迹：不要一组元素在正中淡入、停着、再淡出；不要某个区域看起来像一张静止幻灯片、摄影机只是碰巧经过；不要原地抖动或空转的动作。运动 = 摄影机的行进 + 沿行进方向进场的元素 + 摄影机在区域之间传递的元素。
- 三个常驻元素贯穿全片，从不缺席：
  1. **那根线**：一条 3px、墨色的水平线，就是字面意义上的时间线。它是全片的脊梁：每个区域都挂在它上面，摄影机跟着它走，任何时候都能看到它延续到下一个区域。它可以弯曲、分成多轨、变成波形、在地图上划出弧线、盘旋进 3D，但始终是同一条连续的线。
  2. **标尺**：顶部一条细细的帧标尺界面条，有刻度、走动的时间码，以及一个与影片实际播放时间同步前进的播放头（t=30s 时播放头就在 30s 处）。标尺是产品自己的界面语言，从不离场。
  3. **片段卡**：开场打出来的 `<div class="clip">` 走完整段旅程：打完后变成一张片段小卡滑到线上，在区域之间跑在摄影机前面（自己完成交接：看得到它离开一个区域、到达下一个区域），最后被渲染出来的也是它。它是主角。**这张小卡任何时刻都坐在线上：把它的位置绑定到线的实际路径几何上（对画出来的路径取样，支持任意跳帧），绝不单独给它打关键帧。经过每一次弯曲、弧线、波形和俯冲，小卡都明显贴着线走。小卡一旦飘离路径，故事就断了。**

**核心信息，只说一次：** "Write HTML. Render video."，用作开场钩子和结尾定版。叙事弧线：Type → Mount → Measure → Everywhere → Material → Surface → Rhythm → Depth → Render（打字 → 挂载 → 度量 → 无处不在 → 素材 → 表层 → 节奏 → 纵深 → 渲染）。受众：正在评估可编程视频工具的开发者。情绪：专注地层层推高、不断加速，最后在渲染时刻落在自信而温暖的收束上。

**导演要求（每个区域都要遵守）：**
- 按 `frame.md` 保持品牌克制：整个世界是近黑底上的灰阶；`ground` `#0a0a0a` 和薄荷绿 `ink` `#3CE6AC` 声明为两个合成变量。线、播放头、激活中的小卡、每个区域唯一的主强调点用薄荷绿；其余全部是灰阶的文字和边框层级。任何地方都不许出现其他颜色，唯一例外是青色 `#00E3FF`，它只存在于结尾行动号召那一处被允许的薄荷绿到青色渐变里。
- 跟着旁白节奏揭示：每个区域的元素在摄影机到达时按旁白点位落位；摄影机停留期间次要元素继续推进；摄影机加速离开时，这个区域正好完成。
- 常驻界面元素：标尺（常驻元素 2），再加一层覆盖整个世界的、约 8% 不透明度的淡墨色网格。
- 密度：每个区域都填满三个角色：一个展示级大小的焦点元素、至少两个按各自点位出现的辅助元素，以及界面条和那根线。不对称构图；展示字约为画面宽度的十分之一；三层纵深，层间有视差（前景元素滑得比线所在平面快，背景更慢，正是视差让连续行进可信）。
- 禁用清单：不要蓝紫色的 AI 渐变、不要散景光斑、不要真实浏览器或系统界面的截图、不要图库照片、不要第三种颜色、不要没有种子的随机、片子中段不许静止画面（唯一接近静止的时刻是结尾定版的那一口气）。
- 在视觉重点上用素材管线音效库里的音效：开场的按键声、每次区域交接一声轻柔的呼啸、计数器和节拍切换的嘀嗒、进入渲染时刻的一段上升音、定版时一声盖章。全部压在旁白之下。

**旅程（沿线分布的区域和大致时间；摄影机流畅地穿过它们，它们不是切镜）：**

**打字（0–7s）。** 炭灰底上的黑色特写：光标逐个字符敲出真实的 HyperFrames 标记：`<div class="clip" data-start="0" data-duration="4">` 和一行 `gsap.timeline({ paused: true })`。这一行打完时，文字的基线向外延伸，变成**那根线**：下划线真的长成了时间线，摄影机开始沿着它推进。打出的 div 收拢成一张紧凑的片段小卡（常驻元素 3），落到线上。行进开始时，动态大字打出 "WRITE HTML."。

**挂载（7–14s）。** 沿线行进：线分成三条平行轨道；片段小卡沿行进方向滑入，在各自的旁白点位坐到轨道上（音频轨小卡、视频轨小卡，其中还有我们的主角小卡）。摄影机经过时，小号等宽标签（`data-start`、`data-track-index`）自己贴到小卡上。摄影机加速离开时，几条轨道合回一根线。

**度量（14–21s）。** 线变成图表基线（同一条线、同样粗细，不切镜）：改造使用 **`data-chart` 组件库模块**，六根带标签的柱子按旁白点位直接从线上长起来，旁边一个主数字用超大等宽字往上跳：**50+ CATALOG BLOCKS**（组件库的真实数量；辅助小卡：19 AGENT SKILLS · 7 RUNTIME ADAPTERS，也都是真的）。摄影机前进时柱子按视差后退；最高那根柱子的顶边接力变成下一区域的地平线。

**无处不在（21–28s）。** 线拱起，地面沉下去：改造使用 **`world-map` 组件库模块**，点阵世界地图在下方滚动，线变成横跨地图的大圆航线弧。真实的渲染基础设施，如实标注：AWS 和 Google Cloud 区域（US-EAST-1 · EU-WEST-1 · AP-SOUTH-1）亮起脉冲，配眉题 "CLOUD RENDER · LAMBDA + CLOUD RUN"，这是 HyperFrames 实际支持的部署目标。线下降进入下一区域时地图淡出；脉冲在淡出前保持大小不变，地图上任何东西都不缩小。

**素材（28–39s）。** 线穿进一块工作画布，实拍素材就是时间线上的材料：一段真实的口播人像片段（用素材管线的数字人视频生成，做一段某人说一句中性台词的短片；它是被加工的素材，不是用户证言；**转码为 HEVC `hvc1`**，让自动代理子系统负责预览）作为一个片段坐在线上。操作顺序本身就是故事：摄影机到达时、在人开口之前，框架先给素材抠像：**背景通过去背景处理剥离**，沿行进方向滑走，只留抠出的人物独自站在品牌底色上。然后人物开口，他台词里的主要**关键词（从片段的转写文本中提取）逐词同步，以超大展示字落在抠像后面**，每个关键词在说到它的瞬间砸进来，被人物轮廓挡住一部分（双层的「字在人后」结构）；关键词字体通过改造一个醒目的**组件库字幕组件**（`caption-kinetic-slam` 或类似）做到展示级大小。一张设计过的下三分之一信息条渲染在人物身后。片段自带的声音短暂压低背景音乐；摄影机拉走、加工完的素材按视差后退时，旁白恢复。

**表层（39–45s）。** 许可接缝 #1：摄影机穿过一个 **`sdf-iris` 着色器转场**，光圈打开后接的就是同一根线的延续（整个过程中都能透过光圈看到线；这是旅程穿过的一枚镜片，不是切镜）。里面：磨砂玻璃检查面板（真实透光，模糊其后的内容；用产品 Studio 的设计语言）悬在线上方，显示实时数值（`ease: power3.out`、一个颜色变量、一个 fps 读数），背后是一块**生成的插画背景**：表现运动轨迹的扁平抽象壁画，生成时**不带颜色（灰度），再由 CSS 用那两个变量实时做双色调**，这样它能跟着其他元素一起换皮。**壁画是铺满画面、固定在屏幕上的背景：它在屏幕上从不移动，只靠扩大的光圈把早已铺满画面的它露出来；线、玻璃和小卡在它前面移动时它纹丝不动，最后淡出退场。它绝不能滑动；光圈本身只渲染发光的环，圆圈之外完全透明，看不到任何容器。** 飘动的 `data-*` 标签走在壁画和玻璃之间，避开所有文字。

**节奏（45–52s）。** 线变成波形：**先确定背景音乐，对它运行 `hyperframes beats`，用检测出的节拍网格驱动这一区域**。摄影机持续行进，波形跳动，小巧的媒体卡片（一行歌词、一张照片卡、一个图表闪现）踩着真实分析出的节拍吸附到线上；每次吸附配一声嘀嗒。至少六个节拍点。许可接缝 #2：节拍点可以在拍子上硬切卡片内容。之所以允许，是因为摄影机穿过它们时本身从未停下。

**纵深（52–56s）。** 线从平面上盘旋进入真 3D：一个通过帧适配器接入的 **Three.js 场景**（绝不用 CSS 假 3D）。线缠绕着一个带轮廓光的多面体（炭灰底上的墨色材质），摄影机跟着线下降，等宽字体的坐标读数按点位出现，再由线引路升回平面。线圈从这根线上绕起来、再收回到线上（两端绝不悬空断开），主角小卡也进入 3D 场景一起穿越：它骑着线直穿线圈的每一环，从多面体背后经过时有真实的深度遮挡，绝不像扁平贴层一样浮在模型上面。

**渲染（56–60s）。** 线的末端插进一个渲染芯片；开场那张主角片段卡到达（呼应：同一张小卡，走完了整部片子）并扣进去。**带种子的彩纸爆开**：mulberry32，**种子 42，每片纸屑在跳到下一步之前精确保持两帧**（定格动画感）。旁白说出实在的包袱：每次渲染一模一样，因为确定性就是全部意义。"WRITE HTML. RENDER VIDEO." 与安装命令 `npx skills add heygen-com/hyperframes` 一起定版。摄影机终于缓缓停下：全片唯一真正的静止，结束前的一口气。

**文案，逐字照用：** 开场 "WRITE HTML." · 数据 "50+ CATALOG BLOCKS"、"19 AGENT SKILLS"、"7 RUNTIME ADAPTERS" · 地图眉题 "CLOUD RENDER · LAMBDA + CLOUD RUN" · 结尾 "WRITE HTML. RENDER VIDEO." + `npx skills add heygen-com/hyperframes`。素材区域的台词和打出的代码由你来写，要真实、看得清；任何地方都不要 lorem ipsum 占位文字，不要编造产品宣称。

**指定手法：** 用 GSAP 变换做连续的世界摄影机（推轨本身就是影片）；每个区域都有视差层；改造使用组件库里的 `data-chart`、`world-map`、`sdf-iris` 和一个字幕组件；开场逐字打字；每个区域边界做动作匹配交接（那根线就是匹配点）；完整的素材管线（生成片段 → HEVC → 自动代理 → 去背景 → 下三分之一 → 逐词同步字幕）；来自 `hyperframes beats` 的真实节拍网格；通过帧适配器接入真 Three.js；带种子、两帧一停的彩纸；重点处配音效；全程跟旁白节奏揭示。

**变量：** 在唯一的根文件上暴露 `ground`（默认 `#0a0a0a`）和 `ink`（默认 `#3CE6AC`）两个合成变量，处处通过 CSS 自定义属性绑定（包括双色调壁画），让一次 `--variables` 调用就能给整段旅程换皮。它会渲染两次：默认品牌配色一次，再用 `{"ground":"#0d1420","ink":"#c8ff3d"}` 完整渲染第二次。

**架构约束（技术）：** 单个合成文件：一个 `index.html`、一个变量作用域。整个世界是一个由摄影机变换穿行的宽场景；各区域仍可以是按摄影机到达时刻同步的 `class="clip"` 时间段（这样截帧效率高），但它们的位置连成一个连续的世界，线、标尺、主角小卡这几层在全片 100% 的时间里常驻。不要 `data-composition-src` 子文件。

**配音与音乐：** 自信、有劲的女声旁白（Kokoro 的 `af_sky`，用 `--voice` 显式指定），顺着旅程的势头走（旁白从不等摄影机；是摄影机踩着旁白到达）。组件库里节拍鲜明、有推进感的电子背景音乐，用引擎默认的旁白垫乐音量；同一条音轨也供节奏区域做节拍分析。

**禁止事项：** 两处许可接缝之外不许硬切；不许静止区域；不许把抖动或原地空转的动作当成能量感；除薄荷绿外不许其他颜色（青色只在那一处行动号召渐变里），并且按品牌文件，永远不用蓝紫色的 SaaS 渐变；不用图库视频或照片；不编造数据、项目或用户评价，每个数字和标签今天对 HyperFrames 都必须属实；不要真实的系统或浏览器界面；不要没有种子的随机；全片任何部分都不许没声音。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/capstone.mdx?plain=1#L57-L110) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 弹出光球的点阵全息地球

想复刻一个画面，就把颜色、尺寸、时间点和镜头路径写成具体数值，这些数值来自前几轮反复修改。

```text
1.8-second 1920x1080 video, Three.js via the adapter (seek-driven, no rAF). One continuous shot. Every element is still moving on the final frame.

**FIELD**

- blue-violet background, linear #2a24a8 → #12105e top-to-bottom, with a soft radial lift at center
- faint blurred vertical cyan light-streaks (#5ee0e8 at ~10% opacity, ~340px spacing) drifting 70px left across the piece
- deep corner vignette
- soft-light film grain at ~6% (seeded noise)

**GLOBE**

- royal-blue sphere (#4348f2), lit from upper-left with a 0.58 ambient floor
- a broad subtle satin band (#6470ff, very wide falloff, ~30% mix) sweeping the upper curve
- a strong cyan rim-light line (#5ee8f0) tracing only the top edge
- continents in TWO layers:
  - (a) a heavily-blurred darker-blue silhouette (#3439c2, 80% opacity) just under the surface, reading as a soft shadow shape
  - (b) a dot-matrix just above the surface on an equal-area grid (0.9° latitude rows, longitude step widening with latitude)
- dot radius = 24–28% of row spacing — clear blue gaps between dots — growing slightly toward the equator, 85% dot opacity
- two color populations: cyan-aqua #5ee0e8 north, spring-green #7ce97a from latitude ~32° southward, with seeded ±30% per-dot brightness variance
- dots dimmed to 40% in the view-space lower-right shadow zone
- continents read as distinct dotted landmasses covering ~30–35% of the visible hemisphere, with royal-blue ocean dominating the rest

**CAMERA**

- open EXTREMELY close: the sphere's curve fills the entire frame, horizon exiting the upper corners
- then one continuous pull-back + crane (fov 52°→40°)
- end with the dome filling the lower half edge-to-edge, its silhouette touching both frame edges, horizon at ~45%
- ease power1.inOut computed over a 2.0s window while rendering 1.8s, so the move never settles on-screen
- the globe rotates 28° about its vertical axis, linear, continents drifting right-to-left, never stopping

**ORBS** — 12 across three depth planes, world-anchored on the upper hemisphere so stems stay vertical

- popping at staggered starts 0.45s→1.15s (0.06–0.13s apart)
- each rising 0.44–0.56s with back.out overshoot (vary 1.7–2.6 per orb), then bobbing ±8px on phase-offset sines forever
- **5 midground** (~90–110px at end framing): soft mint body #a7ecc4, a darker-green under-shade #3f9b5e at lower-left, a pale rim #d6ffe8 top-right, no white core
  - each wrapped in a soft additive bloom sprite ~3.5x its diameter, whose texture is HOLLOW-centered, peaking ~35% just outside the orb edge. A bright-cored additive glow over the opaque orb blows the mint to lime.
  - plus a thin soft halo ring ~4.2x radius at 60% opacity, always subtler than the orb itself, with a slow 5% scale pulse
- **4 background** — ~30px, sharp, tighter bloom
- **3 foreground near-lens bokeh** — ~160–190px, dense mint radial-gradient sprites riding the camera at center-left / lower-center / upper-right, ~70% opacity, drifting ±30px laterally, no stems
- **stems** — 2–3px additive cyan cylinders fading to transparent at the surface
- tag canvas-generated sprite textures sRGB, or the mints wash out pale

**CAPTION** — "Across 82 Countries"

- Inter 300, 34px, 0.06em tracking, white at 90%, top-center 12% from the top
- left-to-right per-letter fade starting t=1.0s, completing ~1.45s
- then a slow 6px upward drift, still easing at the final frame

No audio.
```

<details><summary>中文译文</summary>

```text
1.8 秒、1920x1080 视频，通过适配器使用 Three.js（由跳帧驱动，不用 rAF）。一个连续镜头。到最后一帧时每个元素仍在运动。

**背景场**

- 蓝紫色背景，线性渐变 #2a24a8 → #12105e 从上到下，中心带柔和的径向提亮
- 淡淡的模糊竖向青色光束（#5ee0e8，约 10% 不透明度，间距约 340px），整段向左漂移 70px
- 四角深暗角
- 柔光模式的胶片颗粒，约 6%（带种子的噪点）

**地球**

- 宝蓝色球体（#4348f2），从左上方打光，环境光下限 0.58
- 一条宽而含蓄的缎面光带（#6470ff，衰减极宽，约 30% 混合）扫过上方弧面
- 一条强烈的青色轮廓光线（#5ee8f0），只勾勒顶部边缘
- 大陆分两层：
  - (a) 紧贴表面之下、重度模糊的深蓝剪影（#3439c2，80% 不透明度），读作一块柔和的阴影形状
  - (b) 紧贴表面之上的点阵，采用等面积网格（纬度行距 0.9°，经度步长随纬度增大）
- 点半径 = 行距的 24–28%（点与点之间露出清晰的蓝色间隙），向赤道略微变大，点不透明度 85%
- 两组颜色：北部青绿 #5ee0e8，纬度约 32° 以南春绿 #7ce97a，每个点的亮度带种子地浮动 ±30%
- 在视角空间右下方的阴影区，点调暗到 40%
- 大陆要读作分明的点状陆块，覆盖可见半球约 30–35%，其余以宝蓝色海洋为主

**镜头**

- 开场极近：球面弧线充满整个画面，地平线从上方两角出画
- 然后一次连续的后拉 + 升降（fov 52°→40°）
- 结束时穹顶铺满下半画面、左右贴边，轮廓碰到画面两侧边缘，地平线约在 45% 处
- 缓动 power1.inOut 按 2.0 秒的窗口计算而只渲染 1.8 秒，所以镜头在画面上永远不会停稳
- 地球绕竖轴匀速转 28°，大陆从右向左漂移，从不停下

**光球**：共 12 个，分布在三个纵深层，锚定在上半球的世界坐标上，让立杆保持竖直

- 在 0.45s→1.15s 之间错开弹出（间隔 0.06–0.13s）
- 每个用 0.44–0.56s 升起，带 back.out 过冲（每球在 1.7–2.6 之间变化），之后按错开相位的正弦一直 ±8px 上下浮动
- **5 个中景**（结束构图时约 90–110px）：柔和的薄荷色球体 #a7ecc4，左下方深一些的绿色暗面 #3f9b5e，右上方淡色边缘 #d6ffe8，没有白色高光核心
  - 每个外面包一层柔和的叠加发光贴片，约为直径的 3.5 倍，贴图中心是空的，在球体边缘外侧达到约 35% 的峰值。在不透明球体上叠一个中心很亮的发光，会把薄荷色冲成黄绿色。
  - 再加一个约 4.2 倍半径、60% 不透明度的细柔光环，永远比球体本身含蓄，带缓慢的 5% 缩放脉动
- **4 个背景**：约 30px，清晰，发光更收
- **3 个前景近镜头散景**：约 160–190px，浓密的薄荷色径向渐变贴片，跟着镜头待在中左 / 中下 / 右上，约 70% 不透明度，左右漂移 ±30px，没有立杆
- **立杆**：2–3px 的叠加青色圆柱，向地表方向渐隐为透明
- 把 canvas 生成的贴图标记为 sRGB，否则薄荷色会发白

**字幕**："Across 82 Countries"

- Inter 300，34px，字距 0.06em，90% 白色，顶部居中、距顶 12%
- 从 t=1.0s 开始从左到右逐字母淡入，约 1.45s 完成
- 然后缓慢上移 6px，到最后一帧仍在缓动

无音频。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/recreating-references.mdx?plain=1#L51-L99) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/recreate-globe-oneshot.mp4)</sub>

### 首尾呼应的无声三帧分镜

核心信息、结构、受众、情绪只说一次，每帧只干一件事，开头埋的小元素在结尾回收。

```text
Storyboard a 3-frame, ~15-second, 1920x1080 piece. Silent — no narration, no VO track. Message: "Fernwell gives you back the hours other tools take." Arc: Hook → Substance → Landing. Audience: small-team operators evaluating a new tool. Mood: tense synth pulse resolving to warm.

Direction for every frame: ground color deep navy `#0b1220`, ink color warm off-white `#f4efe6`. Nothing else gets a hue — emphasis is inversion, scale, or density only. Reveals stage on internal timestamps, since the piece is silent and there's no spoken cue. At each frame's t=0 only its first element is on screen. The rest arrive on the timestamps below. Holds stay fully still, no drift or breathing. No purple-blue AI gradients, no bokeh, no browser chrome, no drop-shadow cards, no infinite loops or randomness.

Frame 1 — Hook (0.0–4.0s), type: hook, persuasion: counterexample, beat: recognition + tension, focal: the headline. At 0.0s: bold ink headline "Most tools slow you down." slams in, centered. At 1.5s: a single thin accent dot (ink color, small, low weight) fades in top-right — the motif, planted quietly. Hold from 3.0–4.0s.

Frame 2 — Substance, **the breather** (4.0–10.0s), type: benefit_highlight, persuasion: numbered enumeration, beat: aha, focal: the stat. This is the one deliberately calmer, more static frame in the piece. Everything else develops continuously. This one mostly holds. At 4.0s: the accent dot from frame 1 carries over, now larger, sitting quietly left-of-center. At 5.0s: a big stat "3.2 hrs / week" fades in beside it, no motion after it lands. Static hold 6.0–10.0s.

Frame 3 — Landing (10.0–15.0s), type: cta, persuasion: callback + distillation, beat: resolve + inevitability, focal: the completed motif. At 10.0s: the accent dot from frames 1–2 expands and fills into the full Fernwell wordmark lockup — same motif, now complete, denser and larger. At 12.0s: tagline "Fernwell. Built for flow." stamps in below it. Hold 13.5–15.0s.
```

<details><summary>中文译文</summary>

```text
做一个 3 帧、约 15 秒、1920x1080 的分镜短片。无声：没有旁白，没有配音轨。核心信息："Fernwell 把别的工具占掉的时间还给你。"叙事弧线：钩子 → 主体 → 落点。受众：正在评估新工具的小团队经营者。情绪：紧绷的合成器脉冲，最后转暖。

每一帧的统一要求：底色深海军蓝 `#0b1220`，墨色暖米白 `#f4efe6`。其他任何东西都不上色，强调只靠反相、放大或加密。因为片子无声、没有旁白点位，内容按内部时间点逐步揭示。每帧 t=0 时屏幕上只有第一个元素，其余按下面的时间点出现。停留时完全静止，不漂移、不「呼吸」。不要蓝紫色的 AI 渐变、不要散景、不要浏览器外框、不要带投影的卡片、不要无限循环或随机。

第 1 帧：钩子（0.0–4.0s），类型：hook，说服手法：反例，情绪节拍：认出问题 + 紧张，焦点：标题。0.0s：粗体墨色标题 "Most tools slow you down." 居中砸入。1.5s：右上角淡入一个细小、很轻的强调点（墨色），这个母题就这样悄悄埋下。3.0–4.0s 停住。

第 2 帧：主体，**喘息帧**（4.0–10.0s），类型：benefit_highlight，说服手法：编号列举，情绪节拍：恍然大悟，焦点：数据。这是全片刻意更平静、更静态的一帧。其他帧持续发展，这一帧基本停着。4.0s：第 1 帧的强调点延续过来，变大一些，安静地停在中心偏左。5.0s：旁边淡入大数字 "3.2 hrs / week"，落定后不再运动。6.0–10.0s 静止保持。

第 3 帧：落点（10.0–15.0s），类型：cta，说服手法：呼应 + 提炼，情绪节拍：尘埃落定 + 理所当然，焦点：补全后的母题。10.0s：第 1–2 帧的强调点膨胀、填充成完整的 Fernwell 字标组合：同一个母题，现在完整了，更密、更大。12.0s：标语 "Fernwell. Built for flow." 在下方盖章般出现。13.5–15.0s 停住。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/design-systems.mdx?plain=1#L405-L413) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/storyboard-mini.mp4)</sub>

### 终端打字、碎裂、接动态大字

一条提示词的基本骨架：时长和尺寸、带时间的节拍、加引号的屏幕文字、点名特效、说清不要什么。

```text
Make an 8-second 1920x1080 video. Beat 1 (0-4s): dark macOS terminal types "npx skills add heygen-com/hyperframes" character by character, then hold on the blinking cursor. Beat 2 (4-5s): the terminal shatters into fragments. Beat 3 (5-8s): bold white kinetic text on black slams in word by word, snappy: "YOU JUST MADE THIS / WITH HYPERFRAMES." Adapt the `code-typing` and `vfx-shatter` registry blocks; hand-author the kinetic text. No narration, no image or media files.
```

<details><summary>中文译文</summary>

```text
做一个 8 秒、1920x1080 的视频。节拍 1（0-4s）：深色 macOS 终端逐字敲出 "npx skills add heygen-com/hyperframes"，然后停在闪烁的光标上。节拍 2（4-5s）：终端碎成碎片。节拍 3（5-8s）：黑底上的白色粗体动态大字逐词砸入，干脆利落："YOU JUST MADE THIS / WITH HYPERFRAMES." 改造使用组件库的 `code-typing` 和 `vfx-shatter` 模块；动态文字手写实现。不要旁白，不要图片或媒体文件。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/overview.mdx?plain=1#L86) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/validate-anatomy-terminal.mp4)</sub>

### 按规格书写法做的夜山片头

把模糊的氛围描述改成规格书：从后到前逐层写清颜色、大小、位置和出现时间。

```text
8-second 1920x1080 title card. Scene, back to front: #0a0e2a night sky with faint grain; an orange radial glow (#ff6a2b core ~150px, falling off to transparent by ~430px) igniting at the mountain peak's right shoulder from 2s, positioned so its upper falloff reaches the wordmark's baseline; over it a huge concentric ring system (5 rings, 1px strokes at 8% white opacity, innermost ring glowing #4a5fd9) centered 40% from the top; a low-poly mountain (6-8 dark navy facets, #141a3d–#1e2650) filling the lower third with its apex left of center, a white road S-curving up its face with a soft glow; thin horizontal cloud streaks (white, 6% opacity) drifting right at two heights; a man's silhouette, pure black, ~90px tall, bottom-right, fading in at 2.5s. At 3.5s "SHOWREEL" — thin geometric sans, ~140px, 0.35em tracking, white at 90% — fades in per letter across the ring center, the glow bleeding up through the letterforms above the peak. Slow 4% push-in across the full 8s. No audio.
```

<details><summary>中文译文</summary>

```text
8 秒、1920x1080 的片头标题卡。场景从后到前：#0a0e2a 的夜空带淡淡颗粒；一团橙色径向辉光（#ff6a2b 核心约 150px，到约 430px 处衰减为透明）从 2 秒起在山峰右肩处亮起，位置要让它的上部衰减恰好够到字标基线；辉光之上是一组巨大的同心圆环（5 环，1px 描边、白色 8% 不透明度，最内环发 #4a5fd9 的光），圆心距顶 40%；一座低多边形山（6-8 个深海军蓝切面，#141a3d–#1e2650）占满下方三分之一，山顶偏左，一条白色道路呈 S 形蜿蜒上山、带柔光；细长的水平云带（白色、6% 不透明度）在两个高度向右飘；右下角一个纯黑的男子剪影，高约 90px，2.5s 淡入。3.5s 时 "SHOWREEL"（细几何无衬线体，约 140px，字距 0.35em，90% 白）在圆环中心逐字母淡入，山峰上方的辉光透过字母往上渗。全 8 秒缓慢推近 4%。无音频。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L225) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/spec-showreel.mp4)</sub>

### 把现有画面做成老式 CRT 电视质感

一种画风由好几个参数组成：哪些拉高、哪些收着要写清，素材也要能让效果看得出来。

```text
Make this look like it is being displayed on an old CRT television, not like it came off a worn tape. Bow the geometry with barrel curvature so the straight lines curve and the corners pull inward, lay scanlines across it at a fairly fine pitch, add phosphor bleed and enough chromatic aberration to give visible RGB fringing at the edges. Bleed and scanlines want to sit near the top of their range — bleed is subtle even at 0.9. Curvature and chromatic aberration are the exceptions: both read strongly, so hold curvature around half and keep the aberration modest, or the tube turns into a fisheye novelty. Grade the tone as well as the geometry: crush the shadows and blacks, lift the highlights and whites, nudge saturation up, and add a restrained bloom — a CRT has no true black and lets its top end halate. Add grain and a vignette. Use a test card or something with dead-straight lines: curvature is invisible on organic subject matter.
```

<details><summary>中文译文</summary>

```text
让画面看起来像是在一台老式 CRT 电视上播放的，而不是从一盘磨损的录像带里出来的。用桶形曲率把几何弯起来，让直线弯曲、四角向内收；铺上间距较细的扫描线；加上荧光粉渗色，以及足够在边缘看到 RGB 色边的色差。渗色和扫描线要调到接近量程上限：渗色即使到 0.9 也很含蓄。曲率和色差是例外：两者都很显眼，所以曲率控制在一半左右、色差保持适度，否则显像管就变成鱼眼噱头。除了几何形状，色调也要调：压暗阴影和黑位，提亮高光和白位，饱和度略微上提，再加克制的辉光（CRT 没有纯黑，高光会泛出光晕）。加颗粒和暗角。用测试卡或带笔直线条的素材：在有机形态的拍摄对象上，曲率根本看不出来。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L176) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-crt-broadcast-b64dc1a8.mp4)</sub>

### 只给背景调色，口播人物保持自然

人和背景分两层指挥：人物只做轻微修饰，网点和辉光只加在背景上，并从零渐入。

```text
Take the talking-head clip and separate the subject from the room. Leave the person photographic — a gentle skin-softening pass and about a third of a stop of extra exposure, nothing that reads as an effect on skin. Grade the room behind them instead: across the four seconds bring up a halftone screen so the space resolves into small colored dots, and let a restrained bloom build alongside it so the windows lift. Both start at zero so the shot opens ungraded.
```

<details><summary>中文译文</summary>

```text
拿这段口播人像片段，把人物和房间分开处理。人物保持照片质感：轻微磨皮，曝光加约三分之一档，皮肤上看不出任何特效。改为给身后的房间调色：在这四秒里逐渐浮现半调网屏，让空间分解成细小的彩色圆点，同时让克制的辉光一起长起来，把窗户提亮。两者都从零开始，让镜头开场时没有任何调色。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/color-grading.mdx?plain=1#L51) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/grade-matte-separation-b0ef8e73.mp4)</sub>

### 踩点切换的生成混凝土图集

按分析出的节拍来切图，生成的图保持一套风格，只在最响的强拍做一次夸张冲击。

```text
20-second 1080x1080 video. Resolve a dark, driving electronic track and cut to its analyzed beat grid — one image per bar, punch-in on downbeats, whip-pan transitions on phrase changes. Generate the eight images rather than using stock: brutalist concrete details as high-contrast monochrome abstracts, one consistent visual language across all eight, each carrying a single cyan light thread. Chrome: a `PLATE 0N/08` counter. End card "CAST IN PLACE" in condensed caps over a hard-edged opaque scrim, with the sub-line "EIGHT SURFACES · ONE HUNDRED BPM". No TTS. **Spectacle beat:** On the loudest downbeat, one image punches to 1.25× with an RGB channel split that snaps back on the next beat. The other cuts stay clean.
```

<details><summary>中文译文</summary>

```text
20 秒、1080x1080 视频。选一首暗色、有推进感的电子曲，按分析出的节拍网格来剪：每小节一张图，强拍做冲击推近，乐句变化处用甩镜转场。八张图自己生成，不用图库：粗野主义混凝土细节，做成高反差黑白抽象画面，八张保持统一的视觉语言，每张带一条青色光线。界面元素：一个 `PLATE 0N/08` 计数器。结尾卡：在硬边的不透明底板上用窄体大写写 "CAST IN PLACE"，副标题 "EIGHT SURFACES · ONE HUNDRED BPM"。不要 TTS 配音。**高光时刻：** 在最响的那个强拍，一张图冲到 1.25×，伴随 RGB 通道分离，下一拍弹回。其他切换保持干净。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L97) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 贴上数据生成动态柱状图

小数据直接贴进提示词，并点名用哪个图表组件，别只说一句「做成动画」。

````text
12-second 1920x1080 video. Title "Most-used languages" with the subtitle "share of respondents, 2026 survey". Turn this into an animated bar chart with a staggered reveal and value labels counting up on each bar, each label suffixed `%`:
```
Python 41, TypeScript 33, Rust 19, Go 14, Java 9
```
Use the `data-chart` registry block. No audio.
````

<details><summary>中文译文</summary>

````text
12 秒、1920x1080 视频。标题 "Most-used languages"，副标题 "share of respondents, 2026 survey"。把下面的数据做成动画柱状图，柱子错开揭示，每根柱子上的数值标签往上跳，每个标签带后缀 `%`：
```
Python 41, TypeScript 33, Rust 19, Go 14, Java 9
```
使用组件库的 `data-chart` 模块。无音频。
````

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/data-and-maps.mdx?plain=1#L22-L26) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。 · [▶ 官方样片](https://static.heygen.ai/hyperframes-oss/docs/images/prompting/chart-languages.mp4)</sub>

### 把一段文字做成竖屏讲解视频

一个场景只讲一个点、只留一个高潮；时长写「约 60 秒」，实际长度由配音决定。

```text
Turn this into a ~60-second 1080x1920 vertical explainer: [paste your text]. One idea per scene, big typography, diagrams over stock footage, brand color #FF5533 on off-black. Male TTS voice, calm. Embedded captions, keywords highlighted in the brand color. **Spectacle beat:** One exaggerated moment: the final CTA's key phrase slams in at 1.5× with a chromatic split that resolves in 0.2s. Every other scene stays typographically calm.
```

<details><summary>中文译文</summary>

```text
把这段内容做成约 60 秒、1080x1920 的竖屏讲解视频：[粘贴你的文字]。每个场景只讲一个点，大号排版，用图解代替图库素材，近黑底色配品牌色 #FF5533。男声 TTS，语气平静。内嵌字幕，关键词用品牌色高亮。**高光时刻：** 只做一个夸张瞬间：结尾行动号召的关键短语以 1.5× 砸入，带一个 0.2s 内收住的色差分离。其他场景的排版一律保持冷静。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L75) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 纯文字的竖屏开头钩子

只靠文字留住观众：每句话加引号、每 1.5 秒硬切一次、最后一句冲击最强。

```text
9-second 1080x1920 vertical video, charcoal background. Social-style hook: "nobody talks about this" types on center in bold white, then each following phrase replaces it on a hard cut every 1.5s — "it's not your code", "it's your prompts", "here's the fix" — with yellow highlight bars behind key words, alternating tilt. Last phrase holds with an arrow-down bounce. No audio. **Spectacle beat:** The final phrase is the payoff — it slams in at 1.35× with a three-frame shake and a chromatic split that resolves fast.
```

<details><summary>中文译文</summary>

```text
9 秒、1080x1920 竖屏视频，炭灰背景。社交风格的开头钩子："nobody talks about this" 在中央用白色粗体打出来，之后每 1.5s 硬切一次、由下一句替换："it's not your code"、"it's your prompts"、"here's the fix"，关键词后面垫黄色高亮条，倾斜方向交替。最后一句停住，配一个向下箭头弹动。无音频。**高光时刻：** 最后一句是包袱：以 1.35× 砸入，带三帧抖动和快速收住的色差分离。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/examples.mdx?plain=1#L202) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

### 吊线纸偶的定格动画感

要手工定格感，按帧数而不是秒数说停多久；随机要带种子，每次渲染才一样。

```text
Paper-cutout shapes on visible wires, like stop-motion. Seed a random offset per element (same seed every render) and hold each position for exactly two frames, quantized on the frame index.
```

<details><summary>中文译文</summary>

```text
剪纸形状吊在看得见的线上，像定格动画。给每个元素按种子加一个随机偏移（每次渲染用同一个种子），每个位置精确保持两帧，按帧序号量化。
```

</details>

<sub>[HyperFrames prompting docs](https://github.com/heygen-com/hyperframes/blob/a6371ce1cd6a8a92c25c718cb6a0abc70f770ad4/docs/prompting/motion.mdx?plain=1#L105) · [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) · 提示词原样复制（只去掉了 Markdown 引用符号），适用于任何编程 Agent。示例页的提示词当时还配了一段动效前置说明，原页面只描述了内容，没有给出全文。</sub>

## Sora

### 纪录片式采访里的一句台词

一句话就够：年代和类型词决定镜头与调色，引号里的台词会照着说。

```text
In a 90s documentary-style interview, an old Swedish man sits in a study and says, "I still remember when I was young."
```

<details><summary>中文译文</summary>

```text
一段 90 年代纪录片风格的采访：一位瑞典老人坐在书房里说：“我还记得自己年轻的时候。”
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 黎明通勤站台的完整拍摄单

像剧组拍摄单一样写 4 秒：镜头、调色、灯光、服化道、声音和两个镜头的时间轴。

```text
Format & Look
Duration 4s; 180° shutter; digital capture emulating 65 mm photochemical contrast; fine grain; subtle halation on speculars; no gate weave.

Lenses & Filtration
32 mm / 50 mm spherical primes; Black Pro-Mist 1/4; slight CPL rotation to manage glass reflections on train windows.

Grade / Palette
Highlights: clean morning sunlight with amber lift.
Mids: balanced neutrals with slight teal cast in shadows.
Blacks: soft, neutral with mild lift for haze retention.

Lighting & Atmosphere
Natural sunlight from camera left, low angle (07:30 AM).
Bounce: 4×4 ultrabounce silver from trackside.
Negative fill from opposite wall.
Practical: sodium platform lights on dim fade.
Atmos: gentle mist; train exhaust drift through light beam.

Location & Framing
Urban commuter platform, dawn.
Foreground: yellow safety line, coffee cup on bench.
Midground: waiting passengers silhouetted in haze.
Background: arriving train braking to a stop.
Avoid signage or corporate branding.

Wardrobe / Props / Extras
Main subject: mid-30s traveler, navy coat, backpack slung on one shoulder, holding phone loosely at side.
Extras: commuters in muted tones; one cyclist pushing bike.
Props: paper coffee cup, rolling luggage, LED departure board (generic destinations).

Sound
Diegetic only: faint rail screech, train brakes hiss, distant announcement muffled (-20 LUFS), low ambient hum.
Footsteps and paper rustle; no score or added foley.

Optimized Shot List (2 shots / 4 s total)

0.00–2.40 — “Arrival Drift” (32 mm, shoulder-mounted slow dolly left)
Camera slides past platform signage edge; shallow focus reveals traveler mid-frame looking down tracks. Morning light blooms across lens; train headlights flare softly through mist. Purpose: establish setting and tone, hint anticipation.

2.40–4.00 — “Turn and Pause” (50 mm, slow arc in)
Cut to tighter over-shoulder arc as train halts; traveler turns slightly toward camera, catching sunlight rim across cheek and phone screen reflection. Eyes flick up toward something unseen. Purpose: create human focal moment with minimal motion.

Camera Notes (Why It Reads)
Keep eyeline low and close to lens axis for intimacy.
Allow micro flares from train glass as aesthetic texture.
Preserve subtle handheld imperfection for realism.
Do not break silhouette clarity with overexposed flare; retain skin highlight roll-off.

Finishing
Fine-grain overlay with mild chroma noise for realism; restrained halation on practicals; warm-cool LUT for morning split tone.
Mix: prioritize train and ambient detail over footstep transients.
Poster frame: traveler mid-turn, golden rim light, arriving train soft-focus in background haze.
```

<details><summary>中文译文</summary>

```text
格式与画面观感
时长 4 秒；180° 快门；数字拍摄，模拟 65 mm 胶片的反差；细颗粒；高光处有轻微光晕；无片门抖动。

镜头与滤镜
32 mm / 50 mm 球面定焦；Black Pro-Mist 1/4 柔光镜；稍微转动 CPL 偏振镜，控制车窗玻璃反光。

调色 / 色板
高光：干净的晨光，带一点琥珀色提亮。
中间调：均衡的中性色，阴影里略带青色。
黑位：柔和、中性，稍微抬高以保留雾气。

灯光与氛围
自然阳光从摄影机左侧低角度射入（早上 7:30）。
补光：轨道一侧用 4×4 银面反光布。
对面墙做减光。
实景光源：站台钠灯缓缓变暗。
氛围：薄雾；列车排气飘过光束。

场景与构图
城市通勤站台，黎明。
前景：黄色安全线，长椅上的咖啡杯。
中景：雾气里候车乘客的剪影。
背景：进站列车刹车停下。
避免出现招牌或公司品牌。

服装 / 道具 / 群演
主角：三十多岁的旅客，深蓝色大衣，单肩背包，手机随意垂在身侧。
群演：衣着素淡的通勤者；一个推着自行车的骑行者。
道具：纸咖啡杯、拉杆行李箱、LED 发车显示屏（目的地用通用名称）。

声音
只用现场声：轻微的铁轨尖啸、刹车的嘶声、远处模糊的广播（-20 LUFS）、低沉的环境嗡鸣。
脚步声和纸张沙沙声；不加配乐，不另加拟音。

优化分镜表（2 个镜头 / 共 4 秒）

0.00–2.40 — “进站漂移”（32 mm，肩扛，缓慢向左移）
摄影机滑过站台指示牌边缘；浅景深露出画面中央的旅客，正望向铁轨远处。晨光在镜头上晕开；车头灯在雾里泛出柔光。用意：交代环境和基调，暗示期待。

2.40–4.00 — “转头停顿”（50 mm，缓慢弧线推近）
列车停稳时切到更近的过肩弧形运镜；旅客微微转向镜头，脸颊被阳光勾出一道轮廓光，映着手机屏幕的反光。目光忽然抬向画外某处。用意：用最少的动作做出一个有人味的焦点时刻。

运镜说明（为什么看得懂）
视线保持偏低并贴近镜头轴线，营造亲近感。
允许车窗玻璃产生细微眩光，当作画面质感。
保留轻微的手持不完美，增加真实感。
别让过曝眩光破坏剪影清晰度；保留皮肤高光的自然过渡。

后期收尾
叠加细颗粒和少量彩色噪点增加真实感；实景光源的光晕要克制；用冷暖 LUT 做清晨分离色调。
混音：列车和环境细节优先于脚步的瞬态声。
封面帧：旅客转身到一半、金色轮廓光、进站列车在背景雾气中虚化。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 走四步到窗前，最后一秒拉帘

把动作写成可数的节拍并指明发生时间，别只写“走过房间”。

```text
Actor takes four steps to the window, pauses, and pulls the curtain in the final second.
```

<details><summary>中文译文</summary>

```text
演员朝窗户走四步，停下，在最后一秒拉动窗帘。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 图生视频：转身微笑后走出画面

有首帧图片时，提示词只需写接下来发生什么。

```text
She turns around and smiles, then slowly walks out of the frame.
```

<details><summary>中文译文</summary>

```text
她转过身微笑，然后慢慢走出画面。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 胖乎乎的小怪物从冰箱里出来

两句短话按“先开门、再出现”的顺序，给静态图加进新角色。

```text
The fridge door opens. A cute, chubby purple monster comes out of it.
```

<details><summary>中文译文</summary>

```text
冰箱门打开，一只可爱的胖乎乎的紫色小怪物从里面出来。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 带角色标注对白的审讯室

先用散文描述房间，再在“Dialogue:”下按角色列台词，让每句话对上正确的人。

```text
A cramped, windowless room with walls the color of old ash. A single bare bulb dangles from the ceiling, its light pooling onto the scarred metal table at the center. Two chairs face each other across it. On one side sits the Detective, trench coat draped across the back of his chair, eyes sharp and unblinking. Across from him, the Suspect slouches, cigarette smoke curling lazily toward the ceiling. The silence presses in, broken only by the faint hum of the overhead light.

Dialogue:
- Detective: "You’re lying. I can hear it in your silence."
- Suspect: "Or maybe I’m just tired of talking."
- Detective: "Either way, you’ll talk before the night’s over."
```

<details><summary>中文译文</summary>

```text
一间狭窄、没有窗户的房间，墙是陈旧的灰烬色。天花板上垂下一只裸灯泡，光线洒在正中那张划痕累累的金属桌上。两把椅子隔桌相对。一边坐着探长，风衣搭在椅背上，目光锐利、一眨不眨。对面的嫌疑人瘫坐着，香烟的烟雾懒懒地飘向天花板。寂静压过来，只有头顶灯泡微弱的嗡鸣打破它。

对白：
- 探长：“你在撒谎。从你的沉默里我就听得出来。”
- 嫌疑人：“也可能只是我懒得再说了。”
- 探长：“不管怎样，今晚过完之前你一定会开口。”
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 视频编辑：给角色换颜色

改视频时只点名一处改动，其他已经对的部分保持不动。

```text
Change the color of the monster to orange
```

<details><summary>中文译文</summary>

```text
把怪物的颜色改成橙色
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 视频编辑：再钻出一只怪物

编辑不只能改外观，也能给已有画面追加一件事。

```text
A second monster comes out right after
```

<details><summary>中文译文</summary>

```text
紧接着又出来第二只怪物
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 已保存的小狗角色在晨光里奔跑

用角色接口时，在提示词里直接叫角色名（指南里的小狗 Alfie）即可保持长相；请求尺寸是 720x1280 竖屏。

```text
A cinematic shot of Alfie running through wet grass at sunrise
```

<details><summary>中文译文</summary>

```text
日出时分，Alfie 在湿漉漉的草地上奔跑的电影感镜头
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 工坊里的小机器人接住灯泡

分块模板：风格、场景描述、摄影、逐拍动作和背景声。

```text
Style: Hand-painted 2D/3D hybrid animation with soft brush textures, warm tungsten lighting, and a tactile, stop-motion feel. The aesthetic evokes mid-2000s storybook animation — cozy, imperfect, full of mechanical charm. Subtle watercolor wash and painterly textures; warm–cool balance in grade; filmic motion blur for animated realism.

Inside a cluttered workshop, shelves overflow with gears, bolts, and yellowing blueprints. At the center, a small round robot sits on a wooden bench, its dented body patched with mismatched plates and old paint layers. Its large glowing eyes flicker pale blue as it fiddles nervously with a humming light bulb. The air hums with quiet mechanical whirs, rain patters on the window, and the clock ticks steadily in the background.

Cinematography:
Camera: medium close-up, slow push-in with gentle parallax from hanging tools
Lens: 35 mm virtual lens; shallow depth of field to soften background clutter
Lighting: warm key from overhead practical; cool spill from window for contrast
Mood: gentle, whimsical, a touch of suspense

Actions:
- The robot taps the bulb; sparks crackle.
- It flinches, dropping the bulb, eyes widening.
- The bulb tumbles in slow motion; it catches it just in time.
- A puff of steam escapes its chest — relief and pride.
- Robot says quietly: "Almost lost it… but I got it!"

Background Sound:
Rain, ticking clock, soft mechanical hum, faint bulb sizzle.
```

<details><summary>中文译文</summary>

```text
风格：手绘质感的 2D/3D 混合动画，柔和笔触纹理、暖色钨丝灯光，带手工定格动画的触感。美术气质让人想起 2000 年代中期的绘本动画——温馨、不完美、充满机械的可爱劲儿。淡淡的水彩晕染与绘画质感；调色冷暖平衡；电影感运动模糊让动画更真实。

杂乱的工作坊里，架子上堆满齿轮、螺栓和发黄的蓝图。正中的木凳上坐着一个小小的圆机器人，凹凸不平的身体补着不配套的铁皮和一层层旧漆。它发光的大眼睛闪着淡蓝色，正紧张地摆弄一只嗡嗡作响的灯泡。空气里是轻微的机械呼呼声，雨点敲打窗户，钟表在背景里稳稳滴答。

摄影：
机位：中近景，缓慢推近，悬挂的工具带出轻微视差
镜头：35 mm 虚拟镜头；浅景深虚化背景杂物
灯光：头顶实景灯作暖色主光；窗户漏进冷光做对比
情绪：温柔、奇趣，带一丝悬念

动作：
- 机器人轻敲灯泡；火花噼啪作响。
- 它一哆嗦，灯泡脱手，眼睛瞪大。
- 灯泡慢动作翻滚下落；它在最后一刻接住。
- 胸口噗地冒出一股蒸汽——松了口气，又有点得意。
- 机器人小声说：“差点就摔了……不过我接住啦！”

背景声：
雨声、钟表滴答、轻柔的机械嗡鸣、灯泡微弱的滋滋声。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

### 70 年代天台黄昏共舞

同一套模板用于真人画面：胶片质感、缓慢推近、两人交替台词、只留环境声。

```text
Style: 1970s romantic drama, shot on 35 mm film with natural flares, soft focus, and warm halation. Slight gate weave and handheld micro-shake evoke vintage intimacy. Warm Kodak-inspired grade; light halation on bulbs; film grain and soft vignette for period authenticity.

At golden hour, a brick tenement rooftop transforms into a small stage. Laundry lines strung with white sheets sway in the wind, catching the last rays of sunlight. Strings of mismatched fairy bulbs hum faintly overhead. A young woman in a flowing red silk dress dances barefoot, curls glowing in the fading light. Her partner — sleeves rolled, suspenders loose — claps along, his smile wide and unguarded. Below, the city hums with car horns, subway tremors, and distant laughter.

Cinematography:
Camera: medium-wide shot, slow dolly-in from eye level
Lens: 40 mm spherical; shallow focus to isolate the couple from skyline
Lighting: golden natural key with tungsten bounce; edge from fairy bulbs
Mood: nostalgic, tender, cinematic

Actions:
- She spins; her dress flares, catching sunlight.
- Woman (laughing): "See? Even the city dances with us tonight."
- He steps in, catches her hand, and dips her into shadow.
- Man (smiling): "Only because you lead."
- Sheets drift across frame, briefly veiling the skyline before parting again.

Background Sound:
Natural ambience only: faint wind, fabric flutter, street noise, muffled music. No added score.
```

<details><summary>中文译文</summary>

```text
风格：1970 年代浪漫剧情片，35 mm 胶片拍摄，自然眩光、柔焦、暖色光晕。轻微的片门抖动和手持微晃，带出复古的亲密感。仿柯达的暖色调色；灯泡周围有淡淡光晕；胶片颗粒和柔和暗角，还原年代感。

黄金时刻，一栋砖砌公寓楼的天台变成了一方小舞台。挂满白床单的晾衣绳在风里摇晃，接住最后几缕阳光。头顶一串串大小不一的小彩灯发出轻微嗡嗡声。一位身穿飘逸红色丝裙的年轻女子赤脚起舞，卷发在渐暗的光里发亮。她的舞伴——袖子卷起、背带松垮——拍手打着节拍，笑得开怀毫无防备。楼下的城市传来汽车喇叭、地铁震动和远处的笑声。

摄影：
机位：中远景，从平视高度缓慢推近
镜头：40 mm 球面镜头；浅景深把这对舞伴从天际线中分离出来
灯光：金色自然主光配钨丝反射光；小彩灯勾边
情绪：怀旧、温柔、电影感

动作：
- 她旋转；裙摆扬起，接住阳光。
- 女子（笑着）：“看到没？今晚连这座城市都在陪我们跳舞。”
- 他上前一步，握住她的手，让她下腰沉进阴影。
- 男子（微笑）：“那是因为你在领舞。”
- 床单飘过画面，短暂遮住天际线，又缓缓分开。

背景声：
只用自然环境声：微风、布料拍动、街道噪音、隐约的音乐。不另加配乐。
```

</details>

<sub>[OpenAI Cookbook Sora 2 prompting guide](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/examples/sora/sora2_prompting_guide.ipynb) · [MIT](https://github.com/openai/openai-cookbook/blob/4daef606756d479637819cfabd4fe913684fcadd/LICENSE) · 版权归 OpenAI（MIT）；提示词从笔记本中原样摘录，另附中文翻译。</sub>

## Amazon Nova Reel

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

<sub>最后更新于 2026-12-22。</sub>
