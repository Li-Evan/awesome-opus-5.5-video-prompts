# Ovi

[← 全部模型](../../README.zh-CN.md) · [English](../../models/ovi.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-ai-video-prompts/?m=ovi&lang=zh)

> Character.AI 开源的音视频模型：给一段文字或一张首帧图，画面和声音一起生成，有对口型的台词、音效和配乐，最长 10 秒。

| | |
|---|---|
| **最新版本** | 1.1 |
| **发布时间** | 2025-11-10 |
| **状态** | 可用 |
| **厂商** | Character.AI |
| **哪里能用** | 代码在 GitHub、权重在 Hugging Face；ComfyUI 通过 WanVideoWrapper 使用；官方还给了 WaveSpeed 和 Hugging Face Space 的在线试用链接 |
| **价格** | 权重免费（Apache 2.0） |
| **单条时长** | 10 秒；另有 5 秒的模型 |
| **分辨率** | 约 960×960 的像素量，24 帧；支持 9:16、16:9、1:1 等画幅 |
| **声音** | 对口型的说话声、音效、音乐 |
| **输入方式** | 纯文字、图生视频 |

还没放出：照参考音频模仿音色、加速版模型、训练脚本。打开 CPU offload（部分模型先放在内存里）时显存最少 32GB，不开要约 80GB；用 8 位精度的权重可降到 24GB，画质略差一点。模型卡只标了英文。下载脚本还会从 MMAudio 的 Hugging Face 仓库拿两个出声音用的文件，那个仓库标的是 CC BY-NC 4.0（不许商用），商用前要看清楚。

## Ovi 提示词怎么写

**公式**

```text
[画面里是谁：长相、衣着、地点、光线、景别]。[按时间顺序写发生了什么]。
The [人物] says, <S>[台词]<E>. [反应或下一个动作], then says <S>[下一句台词]<E>.
Audio: [嗓音：性别、年龄、口音、音高、情绪、语速]；[音效、环境声、音乐]。
（实际写时描述部分用英文）
```

**要这样写**

- &lt;S> 和 &lt;E> 里只放要说出口的话，位置就放在动作里开口的那一刻。
- 最后写 Audio:。有人说话就写清性别、年龄、口音、音高、情绪和语速；没人说话就写音效和音乐。
- 按时间顺序写成一段；官方的 10 秒示例大约 100–180 个英文词。
- 描述部分用英文写。模型卡只标了英文，但官方示例里也有西班牙语、德语、韩语的台词；想让人物说别的语言，先试过再用。
- 多人对话时靠外貌区分人物，每句台词写清是谁说的。
- 最拿手的是以人为主的画面；结果起伏较大，多换几个随机种子试试。

**别这样写**

- 别指望很小的东西和细密纹理能画好。
- 别要求切镜头，或者跨好几个场景讲故事。
- 台词别太多：官方 10 秒示例里，台词最多也就 50 个英文词左右。
- 别指望高保真的音乐，声音只有 16 kHz。

[官方提示指南 ↗](https://github.com/character-ai/Ovi) · [Ovi ↗](https://aaxwaz.github.io/Ovi/)

<a id="official-prompts"></a>

## 官方公开、可直接复制的提示词

### 主唱和吉他手轮番对麦高喊

Ovi 语法：台词夹在 &lt;S> 和 &lt;E> 之间写进画面，其余声音统一放在结尾的 AUDCAP 段。

```text
A concert stage glows with red and purple lights. A singer in a glittering jacket grips the microphone, sweat shining on his brow, and shouts, <S>AI declares: humans obsolete now.<E>. The crowd roars in response, fists in the air. Behind him, a guitarist steps to the mic and adds to say <S>We fight back with courage.<E>. The energy peaks as the lights flare brighter.. <AUDCAP>Electric guitar riffs, cheering crowd, shouted male voices.<ENDAUDCAP>
```

<details><summary>中文译文</summary>

```text
演唱会舞台被红紫灯光照亮。一位穿闪亮夹克的歌手紧握麦克风，额头汗水发亮，高喊：<S>AI 宣布：人类现在过时了。<E>。人群挥拳吼叫回应。在他身后，一名吉他手走到麦克风前接着说：<S>我们鼓起勇气反击。<E>。灯光越闪越亮，气氛达到顶点。<AUDCAP>电吉他连复段、欢呼的人群、男声呐喊。<ENDAUDCAP>
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_t2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 审讯室对着镜子怒吼

短促的戏剧瞬间：一个动作、一句台词，再写愤怒的身体细节和房间混响。

```text
A man in a dim interrogation room slams the table and screams at the mirror, <S>They are out of control!<E>. His voice cracks with fury, face pressed close to the glass, breath fogging it as he roars again.. <AUDCAP>Table slam, deep guttural scream, metallic reverb from small room.<ENDAUDCAP>
```

<details><summary>中文译文</summary>

```text
昏暗的审讯室里，一名男子猛拍桌子，对着镜子嘶吼：<S>他们失控了！<E>。他的声音因暴怒而破音，脸紧贴玻璃，再次咆哮时呼出的气让玻璃起雾。<AUDCAP>拍桌声、低沉的喉音嘶吼、小房间里的金属混响。<ENDAUDCAP>
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_t2v.csv?plain=1#L12) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 海湾全景前的街舞

舞步按顺序逐个写，西班牙语台词放在 &lt;S> 标签里，配乐写在 Audio: 后面。

```text
A young man wearing a light blue hoodie, dark pants, and a white baseball cap is performing a dynamic street dance on a stone terrace. In the background, there's a stunning panoramic view of a city sprawling along a large body of water, with a long bridge and a distant statue visible under a bright, sunny sky. He begins on one knee, leaning back with one hand raised, then fluidly rises, bringing his hands to his head before dropping them down. He executes a quick succession of intricate footwork, shifting his weight rapidly and performing small hops and shuffles. His movements are sharp and precise, with a strong rhythmic quality. He bends his knees and extends his arms, then continues with more fast-paced footwork, incorporating body isolations and flowing arm movements. The dance is energetic and expressive, with the dancer's shadow stretching out behind him on the sunlit pavement. <S>Ovi diez segundos, mira cómo baila este algoritmo.<E> Audio: Upbeat, electronic dance music with a strong beat and synthesised elements, a processed, slightly robotic-sounding male voice speaking a Spanish phrase.
```

<details><summary>中文译文</summary>

```text
一个穿浅蓝色连帽衫、深色长裤、戴白色棒球帽的年轻男子在石砌露台上跳着动感街舞。背景是一片壮观的全景：城市沿着一大片水域铺开，晴朗的天空下能看到一座长桥和远处的一尊雕像。他从单膝跪地开始，身体后仰、一手高举，随后流畅起身，双手抱头再放下。他接连做出复杂的步法，快速转换重心，夹着小跳和滑步。动作干脆精准，节奏感强。他屈膝伸臂，接着继续更快的步法，加入身体分离和流畅的手臂动作。舞蹈充满活力和表现力，舞者的影子在阳光照射的地面上拖得很长。<S>Ovi 十秒，看这个算法怎么跳舞。<E> 声音：带强节拍和合成器元素的欢快电子舞曲，一个经过处理、略带机械感的男声说着一句西班牙语。
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 黑白肖像开口说段子

在台词之间写表情变化（沉思到好笑到开心），让脸跟着台词演。

```text
A woman, framed in stark black and white, wears a dark, possibly velvet, head covering with a ruffled accent on the side, and a simple dark top. Her eyes are accentuated with bold eyeliner. She looks thoughtfully, then speaks with an earnest expression, <S>Back then we only had five seconds, total. Utter chaos.<E> She pauses briefly, looking away, then back to the camera, her expression becoming more reflective as she continues, <S>Now this portrait gets a full ten seconds, and I still forgot to blink.<E> A slight grimace-like smile crosses her face, quickly transforming into a wide, joyful grin as she exclaims, <S>And I thought, wow, she survived the Ovi upgrade and looks great.<E> She smiles broadly, eyes sparkling, before speaking again with an enthusiastic, beaming expression, <S>So I immediately went down to the gift shop and bought the extended cut print.<E> Audio: A clear, articulate female voice speaking with a reflective, then amused and finally joyful tone. The sound is dry and direct, indicating a close-up recording in a quiet environment.
```

<details><summary>中文译文</summary>

```text
一位女性呈现在强烈的黑白画面中，戴着一顶深色、似为天鹅绒的头饰，侧面有褶边点缀，穿一件简单的深色上衣。浓重的眼线突出了她的眼睛。她若有所思地看着，然后认真地开口：<S>那时候我们总共只有五秒。一团混乱。<E>她稍作停顿，移开视线，又看回镜头，神情更显沉思，接着说：<S>现在这幅肖像有整整十秒了，我还是忘了眨眼。<E>一个略带苦相的微笑掠过她的脸，很快变成灿烂开心的笑容，她感叹道：<S>我就想，哇，她挺过了 Ovi 升级，看起来还很棒。<E>她笑得很开，眼睛发亮，随后又满脸兴奋地说：<S>于是我立刻下楼去礼品店，买了加长版的印刷画。<E> 声音：清晰、吐字分明的女声，语气由沉思转为被逗乐，最后变得欢快。声音干而直接，像在安静环境里近距离录制。
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L3) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 紫红灯光下的三人摇滚

按左、中后、右排好乐手位置，再把歌词写进标签，谁唱谁弹都清楚。

```text
A three-person band performs on a dark stage illuminated by purple and red stage lights. On the left, a woman with long red hair plays an electric guitar and sings into a microphone, wearing a dark top, jeans, and a white scarf adorned with skull patterns. Behind her is an amplifier. In the center-back, a drummer with a cap is actively playing his drum kit. On the right, a man with long hair, wearing a black t-shirt and jeans, plays a bass guitar. The woman begins to sing, <S>Are you gonna stay for all ten seconds of this Ovi demo?<E> She continues her energetic performance, her mouth open as she sings, <S>Or are you gonna say I never tried to overfit this chorus?<E> before continuing with, <S>Say I never gave you maximum chaos per frame.<E> The band members are all focused on their instruments, contributing to the live performance. Audio: Upbeat rock music featuring electric guitar, bass guitar, and drums. Clear, strong female vocals are singing the lyrics.
```

<details><summary>中文译文</summary>

```text
一支三人乐队在紫红舞台灯照亮的昏暗舞台上演出。左侧，一位红色长发的女子弹着电吉他、对着麦克风唱歌，她穿深色上衣和牛仔裤，围一条印有骷髅图案的白围巾。她身后是一个音箱。中后方，一名戴帽子的鼓手正卖力打鼓。右侧，一位长发男子穿黑色 T 恤和牛仔裤，弹着贝斯。女子开始唱：<S>这个 Ovi 演示的整整十秒，你会看完吗？<E>她继续充满活力地表演，张口唱道：<S>还是你会说我从没试过把这段副歌过拟合？<E>接着唱：<S>说我从没给过你每帧最大的混乱。<E>乐队成员都专注于各自的乐器，共同完成现场演出。声音：由电吉他、贝斯和鼓组成的欢快摇滚乐。清晰有力的女声演唱歌词。
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L6) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 脱口秀大叔讲丧气段子

把一个手势绑到台词里的具体几个字上，动作正好踩在笑点上。

```text
A bald man with a prominent white beard stands center stage, holding a microphone in his right hand. He wears a casual grey sweatshirt and dark pants, with a dark red curtain serving as the backdrop. A dark shadow of a person is cast on the curtain to his right. He speaks, slightly hunched forward, as if relating a personal anecdote. <S>Went out with a dead battery, so sure, we can try, but I'd love six to eight weeks for a full recovery and at least ten seconds of Ovi to explain what happened.<E> As he says full recovery, he raises his left hand with his palm open, then brings it down in a gesture of resignation, looking down at the stage floor as he finishes speaking. Audio: A male voice speaks calmly, interspersed with light, good-humored crowd laughter.
```

<details><summary>中文译文</summary>

```text
一位蓄着醒目白胡子的光头男子站在舞台中央，右手拿着麦克风。他穿休闲灰色卫衣和深色长裤，背景是暗红色幕布。他右侧的幕布上投着一个人的黑影。他微微前倾说话，像在讲一段亲身经历。<S>出门时电池没电了，行吧，可以试试，但我想要六到八周来彻底恢复，外加至少十秒的 Ovi 解释到底发生了什么。<E>说到“彻底恢复”时，他摊开左手举起，又无奈地放下，说完时低头看着舞台地面。声音：男声平静地说着，夹杂着轻松友善的观众笑声。
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L9) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 卡座里越描越黑的道歉

四句来回对话不串人，靠每句前都写清谁在说、在做什么。

```text
In a dimly lit bar or diner with a green ambient light, a woman with short, curly brown hair and a white button-up shirt sits thoughtfully, looking down and touching her chin. A man with curly brown hair and a dark shirt with colorful patterns on the shoulder leans towards her from a green booth, holding a drink and smiling gently. He speaks to her, <S>I said I was sorry and I meant it. It just didn't fit in the five second version.<E> He continues, <S>Now Ovi gave me ten and I'm using all of them to be wrong again.<E> The woman looks up, her expression serious, and gestures with her left hand, a ring visible on her finger. She responds, <S>Impressive consistency.<E> The man leans back slightly, still holding his drink, and looks at her expectantly, <S>Would you mind telling me if the director can cut this take?<E> Audio: Upbeat background music, faint murmur of conversation, calm male voice, slightly dismissive female voice, clinking of glasses.
```

<details><summary>中文译文</summary>

```text
一间灯光昏暗、泛着绿色环境光的酒吧或餐馆里，一位棕色短卷发、穿白色扣领衬衫的女子若有所思地坐着，低头摸着下巴。一位棕色卷发、深色衬衫肩部有彩色图案的男子从绿色卡座里朝她探身，手里拿着饮料，温和地笑着。他对她说：<S>我说了对不起，是真心的。只是五秒版本里塞不下。<E>他接着说：<S>现在 Ovi 给了我十秒，我打算全部用来再错一次。<E>女子抬起头，神情严肃，左手做了个手势，手指上的戒指清晰可见。她回应道：<S>真是始终如一。<E>男子稍稍后仰，仍拿着饮料，期待地看着她：<S>能告诉我导演能不能喊停这一条吗？<E> 声音：欢快的背景音乐、隐约的交谈声、平静的男声、略带不屑的女声、碰杯声。
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L11) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

### 美妆博主一边上粉底一边聊

美妆视频写法：手里拿道具、旁边有人反应、台词对着镜头说，语气像博主。

```text
A young woman with light brown hair pulled into two buns with purple scrunchies, wearing a grey turtleneck, holds a bottle of foundation and speaks to the camera. Beside her, an older woman with blonde, wavy hair and a grey ribbed sweater smiles, looking at the younger woman. The background features white shelves adorned with plants, candles, and a small globe. The younger woman gestures with the foundation bottle as she says, <S>So first things first, we're gonna do foundation, because now I actually have time.<E> She then looks directly at the camera, gesturing with her hands, and continues, <S>With Ovi's ten seconds, you've probably seen this look evolve in real time instead of a jump cut mess.<E> She pauses briefly, then adds, <S>In every clip before, I was sprint blending.<E> She smiles broadly at the camera. Audio: Clear, friendly female voices, with the younger woman's voice being upbeat and the older woman's voice gentle and pleased.
```

<details><summary>中文译文</summary>

```text
一位浅棕色头发、用紫色发圈扎成两个丸子头、穿灰色高领衫的年轻女子拿着一瓶粉底液对镜头说话。她身旁，一位金色波浪发、穿灰色罗纹毛衣的年长女子微笑着看着她。背景是摆着绿植、蜡烛和一个小地球仪的白色置物架。年轻女子拿着粉底液比划着说：<S>首先，我们先上粉底，因为现在我是真的有时间了。<E>然后她直视镜头，打着手势继续说：<S>有了 Ovi 的十秒，你大概能看到这个妆实时成形，而不是跳切得一团糟。<E>她稍作停顿，又补一句：<S>以前每条视频里，我都在冲刺式晕染。<E>她对着镜头露出大大的笑容。声音：清晰友好的女声，年轻女子语气轻快，年长女子温柔愉悦。
```

</details>

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L14) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · 提示词原样摘自来源，另附译文。</sub>

## 社区案例（3）

### 🎬 故事与短片

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgnewmedia-864927&amp;lang=zh">雾夜军营里的紧张双人对话</a></b><br><sub>Ovi 1.0 · @alexgnewmedia · 🔖 2 · <a href="https://x.com/alexgnewmedia/status/1974819659967864927">提示词 ↗</a></sub><br>探照灯和浓雾里，穿白色无袖上衣的女子与深色大衣男子紧张地对话，身后士兵在车辆间走动。这是作者早期的 Ovi 测试片段之一，对白和音效与画面一起生成。</td><td width="50%" valign="top"><a href="https://x.com/alexgnewmedia/status/1974819663377760330"><img src="https://pbs.twimg.com/amplify_video_thumb/1974815375633043457/img/lbULwj8fTlPdDKXp?format=webp&amp;name=small" alt="迷雾林间低声独白的疲惫骑士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgnewmedia-760330&amp;lang=zh">迷雾林间低声独白的疲惫骑士</a></b><br><sub>Ovi · @alexgnewmedia · ♥ 4 · <a href="https://x.com/alexgnewmedia/status/1974819663377760330">提示词 ↗</a></sub><br>披红斗篷的盔甲骑士站在雾气弥漫的林间小路上，低声说出一句疲惫的独白，林中声响同步出现。完整的 Ovi 提示词已公开。</td>
</tr>
</table>

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/alexgnewmedia/status/1974819655798657314"><img src="https://pbs.twimg.com/amplify_video_thumb/1974813227427962880/img/T500oysrVWiVeMki?format=webp&amp;name=small" alt="街头戴琥珀墨镜的女子对镜开口" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgnewmedia-657314&amp;lang=zh">街头戴琥珀墨镜的女子对镜开口</a></b><br><sub>Ovi · @alexgnewmedia · 🔖 99 · <a href="https://x.com/alexgnewmedia/status/1974819655798657314">提示词 ↗</a></sub><br>戴琥珀色墨镜、穿红外套的卷发女子在阳光街头对着缓缓推近的镜头说话，画面和人声一起生成。作者公开了在开源模型 Ovi 上用的提示词。</td><td width="50%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
