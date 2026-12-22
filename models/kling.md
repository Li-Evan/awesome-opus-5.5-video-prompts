# Kling

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/kling.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kling)

> Kuaishou's video model. 4.5 Preview makes 3-45 s clips with sound from text or first/last frames; use 4.0 for references, editing and 4K.

| | |
|---|---|
| **Latest** | 4.5 Preview |
| **Released** | 2026-12-14 |
| **Status** | Preview |
| **By** | Kuaishou (Kling AI) |
| **Where to use** | Kling web, desktop, CLI and API; 4.5 on mobile coming soon |
| **Pricing** | Credits; API $0.066/s for 480p drafts, $0.246/s at 1080p |
| **Clip length** | 3-45 s (4.0: 3-30 s) |
| **Resolution** | 480p draft, then 1080p; 4.0 up to 4K |
| **Sound** | Stereo dialogue, music, SFX |
| **Inputs** | Text only, Image to video, Multiple references, Video editing |

4.5 Preview lacks Omni Reference and middle keyframes; 4.0 has references, editing, 4K and up to 10 keyframes. The linked guide covers 4.0. The API still offers 3.0, 3.0 Omni and 3.0 Turbo (3–15 s); motion control needs 3.0 or 2.6.

## How to prompt Kling

**Formula**

```text
Overall: [who] in [place] at [time], [light and materials], [visual style], [camera tone].
References (4.0 only): @Image1 is [character], keep [face and clothes]. @Video1: use only [motion or camera].
0–[X] s: [what we see], [action], [emotion].
[X]–[Y] s: [camera move, next action, final image].
Audio: [speaker] ([age, tone, pace, mood]) says: "[line]". Ambience: [sounds]. Music: [style, or "no background music"].
```

**Do**

- Open with one sentence: subject, place, action, mood. Then add only details that change the result.
- Ask for specific light, materials and framing, not a 'cinematic' or 'premium' look.
- Split long clips into time ranges: what we see, how the camera moves, where it ends.
- Quote dialogue in the target language and give the speaker's age, tone, pace and mood.
- With references (4.0), give @Image1 and @Video1 a job each: what to keep, what to ignore.
- To edit footage (4.0), write 'Edit @Video1' and 'Keep everything else unchanged'.

**Avoid**

- Long lists of 'no ...'; you usually only need 'no subtitles' and 'no background music'.
- Writing reference or multi-keyframe prompts for 4.5 Preview; it has neither.
- Mixing Omni Reference and Keyframes in 4.0; the two can't be combined.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Timed beats and one quoted line; fits a 12 s 4.5 Preview clip.**

```text
A florist preps the morning orders before dawn, warm desk lamp against a cold blue window, wet stems on a zinc table, realistic live action, close handheld camera.
0–4 s: she trims a bunch of tulips and drops them into a bucket.
4–9 s: the camera drifts to the window as a street sweeper truck passes.
9–12 s: back to her face; she reads a card, smiles a little and says in a low, slow voice: "Happy eightieth, Grandpa."
Audio: scissor snips, water in the bucket, a distant truck. No subtitles, no background music.
```

**Kling 4.0 Omni Reference: each file gets a role first.**

```text
@Image1 是快递员，保留她的脸、黄色头盔和绿色外套。@Image2 是老街场景。
0–3 秒：@Image1 在 @Image2 的单元门口锁好电动车。
3–8 秒：她低头核对包裹，抬头望向三楼亮灯的窗户。
声音：雨打在遮阳棚上，车铃响了一声。不要字幕，不要背景音乐。
```

[Official guide ↗](https://kling.ai/quickstart/kling-4-model-user-guide) · [Kling ↗](https://kling.ai/feature/kling-4-5-preview)

## Community cases (42)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/keshiAIart/status/2134263925999108358"><img src="https://pbs.twimg.com/amplify_video_thumb/2134260352506535936/img/JbhppJi3t-_x2anN.jpg" alt="Watercolor sword training in a sunlit stone village" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=keshiaiart-108358">Watercolor sword training in a sunlit stone village</a></b><br><sub>Kling 4.5 · @keshiAIart · 🔖 572</sub><br>A young sword fighter in a blue cloak trains against an armored partner in a whitewashed stone courtyard, painted like a watercolor picture book. The short, titled A Little Stronger Today, was made with Kling 4.5 Preview.</td><td width="33%" valign="top"><a href="https://x.com/Oyu_Noi/status/2132696028092715264"><img src="https://pbs.twimg.com/amplify_video_thumb/2132694511247839232/img/VlF2tVbCN-61Nu6Z.jpg" alt="Scooter girl rides through clouds of colored smoke" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=oyu_noi-715264">Scooter girl rides through clouds of colored smoke</a></b><br><sub>Kling 4.5 · @Oyu_Noi · 🔖 2.3k</sub><br>A helmeted girl rides her scooter through billowing pink and teal smoke, keeping a painterly Midjourney look in motion. The creator had an AI write a key-visual prompt from the story, used that still as the Kling 4.5 start frame and added Suno music.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1kBZ7BYEtz/"><img src="https://i1.hdslb.com/bfs/archive/ee570906eff6593cec190aa28e40d259bd78085c.jpg@640w.webp" alt="A doctor, a patient, and the fear of forgetting" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1kbz7byetz">A doctor, a patient, and the fear of forgetting</a></b><br><sub>Kling 3.0 · @AI-Talk · 🔖 588</sub><br>A short carried by acting instead of effects: a doctor in glasses goes over a patient&#x27;s file while an older man in white pleads that he does not want to forget someone. Made entirely with Kling 3.0.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1X6WF6EEHH/"><img src="https://i2.hdslb.com/bfs/archive/71612b074e65afd5a2dc9ebdfbff631a2a32b4c0.jpg@640w.webp" alt="Clay-animated office workers in absurd workplace satire" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1x6wf6eehh">Clay-animated office workers in absurd workplace satire</a></b><br><sub>Kling 4.0 · @六颗顽石 · 🔖 482</sub><br>Third episode of a claymation-style series: rows of identical monitors under a hustle slogan, a crowded clay street and an office shootout that bursts into flying debris. Made with an early-access Kling 4.0.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV12NLH6VEHD/"><img src="https://i1.hdslb.com/bfs/archive/2a4f2d641c24432f749b6150bb279d1bea10ac56.jpg@640w.webp" alt="Alien hunter interview with a tiny creature sidekick" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv12nlh6vehd">Alien hunter interview with a tiny creature sidekick</a></b><br><sub>Kling 3.0 · @派饭豚 · 🔖 352</sub><br>A young man in a hoodie tells an interviewer about tracking aliens, including a crystal-skinned one, in a world where witnesses get their memories wiped. Made in a 24-hour hackathon sprint, it took the best work award.</td><td width="33%" valign="top"><a href="https://x.com/studio_oneroom/status/2132072499055837436"><img src="https://pbs.twimg.com/amplify_video_thumb/2132072386019377152/img/ESa6iJwIeQsv5sVH.jpg" alt="Anime-style paella cooked from pepper to pan" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_oneroom-837436">Anime-style paella cooked from pepper to pan</a></b><br><sub>Kling 4.5 · @studio_oneroom · 🔖 287</sub><br>Hands slice red peppers, drop mussels into golden broth and finish on a top-down paella in warm hand-painted anime style. It is an early-access Kling 4.5 Preview text-to-video run that reuses one of the creator&#x27;s older detailed prompts.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/anglina0514/status/2132744290006958400"><img src="https://pbs.twimg.com/amplify_video_thumb/2132743509723770880/img/A1AMO0d4SK3BllHR.jpg" alt="Girl rides a giant goldfish, two prompt lengths" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anglina0514-958400">Girl rides a giant goldfish, two prompt lengths</a></b><br><sub>Kling 4.5 · @anglina0514 · 🔖 216</sub><br>From one image, two 45-second Kling 4.5 films send a girl chasing a red fish until she rides it out to sea. One used an 8,000-character prompt, the other a single sentence, and viewers are asked to guess which is which.</td><td width="33%" valign="top"><a href="https://x.com/techhalla/status/2131699904825184617"><img src="https://pbs.twimg.com/amplify_video_thumb/2131698407005679616/img/Y4I7dqq8hoIKWQ2D.jpg" alt="Boy fishing off a seawall at pink dusk" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-184617">Boy fishing off a seawall at pink dusk</a></b><br><sub>Kling 4.5 · @techhalla · 🔖 113</sub><br>A boy casts from a seawall under a pink sky as gulls swarm the pilings and a big fish comes up, with a grainy film look. It is an early-access test of Kling 4.5 Preview, which the creator says runs up to 45 seconds with 480p drafts and 1080p finals.</td><td width="33%" valign="top"><a href="https://x.com/hiromi_sound/status/2132474192562094302"><img src="https://pbs.twimg.com/amplify_video_thumb/2132474139122503680/img/sBtoYxo7wc4J7rxh.jpg" alt="Girl sprints through warm corridors in exaggerated perspective" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hiromi_sound-094302">Girl sprints through warm corridors in exaggerated perspective</a></b><br><sub>Kling 4.5 · @hiromi_sound · 🔖 97</sub><br>A girl leaps out of bed beside a red alarm clock and tears along a wooden hallway and up a stairwell with streaking motion, with a close shot of red slippers in a shoe cabinet. It grew from one start image; a prompt written for 45 seconds was set to 30 by mistake and Kling 4.5 still fit the story in.</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eattheethos-142508">Woman in red runs through doors between worlds</a></b><br><sub>Kling 4.5 · @eattheethos · 🔖 94</sub><br>A woman in a red coat skids toward a white door in a forest, races down a rainy street to a yellow one and ends up at a train in a station. Kling 4.5 Preview made it from a single text prompt with no starting image, and the prompt is posted below.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/CuriousRefuge/status/1996316130227667443"><img src="https://pbs.twimg.com/amplify_video_thumb/1996311798631579648/img/TByLJ3LLJL0bObmN.jpg" alt="Four Matched Tests of Kling and Veo" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=curiousrefuge-667443">Four Matched Tests of Kling and Veo</a></b><br><sub>Kling 2.6 · @CuriousRefuge · 🔖 237</sub><br>Kling 2.6 and Veo 3.1 get the same reference frames and four shots: riders in a forest, a ramen diner, a sailor&#x27;s line and a dog eyeing a cookie. All prompts are posted, and the tester rates Kling ahead except on the close-up.</td><td width="33%" valign="top"><a href="https://x.com/yzr_koba/status/2132611600582611400"><img src="https://pbs.twimg.com/amplify_video_thumb/2132588204876611584/img/zpwh1c7Vqukm1TEt.jpg" alt="Ginger-haired girl plunges past skyscrapers, anime style" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yzr_koba-611400">Ginger-haired girl plunges past skyscrapers, anime style</a></b><br><sub>Kling 4.5 · @yzr_koba · 🔖 86</sub><br>A ginger-haired girl dives between cars and glass towers, and a warm-lit close-up of a woman&#x27;s face follows. It is a 30-second Kling 4.5 generation with its own music, and the creator finds this model more inventive than strictly faithful.</td>
</tr>
</table>

[All 13 in Stories and Short Films →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kling&c=story)

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1HvmfzgEbs/"><img src="https://i2.hdslb.com/bfs/archive/0c69171ddd24358717239196dad9bfc428e24f12.jpg@640w.webp" alt="Monkey King battles Erlang Shen in painterly fury" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1hvmfzgebs">Monkey King battles Erlang Shen in painterly fury</a></b><br><sub>Kling 4.5 · @SiJiaFilm · 🔖 8.5k</sub><br>A nearly four-minute Kling 4.5 battle between Sun Wukong and Erlang Shen across waterfalls, deep water and storm clouds. The creator reports about 1,500 yuan of video generation, edited Suno music, their own storyboard sketches as references and GPT-polished shot prompts, with all 45 prompt versions linked from the comments.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1sWmRzwEJK/"><img src="https://i0.hdslb.com/bfs/archive/3771af2dbbb68d5f606ff7af368457403d45816d.jpg@640w.webp" alt="Hand-drawn-style Wukong wrestles a living mountain hand" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1swmrzwejk">Hand-drawn-style Wukong wrestles a living mountain hand</a></b><br><sub>Kling 4.5 · @慌Oo · 🔖 5.1k</sub><br>A one-minute Kling 4.5 short in a hand-drawn look, where Wukong bursts out from under Five Finger Mountain and grapples with it. The creator shares the style prompt: limited-animation timing, flat color planes and broken ink lines instead of glossy 3D.</td><td width="33%" valign="top"><a href="https://x.com/neco1751662/status/2131552111158518271"><img src="https://pbs.twimg.com/amplify_video_thumb/2131546107390099456/img/ULJV5UUoLQIAcud3.jpg" alt="Swordswoman duels a water goldfish in the rain" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=neco1751662-518271">Swordswoman duels a water goldfish in the rain</a></b><br><sub>Kling 4.5 · @neco1751662 · 🔖 65</sub><br>On a rain-soaked roof a girl with a sword battles a goldfish made of water, with droplets hanging in bullet-time slow motion. The creator ran it in Kling 4.5 Preview at 1080p and says the results go beyond anything they could have put into words.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/adilinthewild/status/2132317680632009024"><img src="https://pbs.twimg.com/amplify_video_thumb/2132317187860013057/img/76cX8EnMcNP6u9qc.jpg" alt="Bear-trap-headed fighter battles a skull-faced bear" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adilinthewild-009024">Bear-trap-headed fighter battles a skull-faced bear</a></b><br><sub>Kling 4.5 · @adilinthewild · 🔖 14.9k</sub><br>A fighter with a rusty bear-trap head and chains takes on a skull-faced bear, with the source manga panels below the animation. The creator says GPT-6.3 Astra drew the pages and animated them on Higgsfield&#x27;s Kling 4.5 Preview in six minutes without any uploaded assets.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1HpUVz1EDB/"><img src="https://i2.hdslb.com/bfs/archive/0a21713b10c96b1d97f51e17063d14bd0f7a7998.jpg@640w.webp" alt="Stylized ancient battle of cavalry and arrow volleys" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1hpuvz1edb">Stylized ancient battle of cavalry and arrow volleys</a></b><br><sub>Kling 4.5 · @红豆稀饭中 · 🔖 4k</sub><br>A two-minute animated war short made in about six hours with the Kling 4.5 preview, with cavalry charges, volleys and red-armored infantry in a muted painterly look. GPT-6.3 Astra composed the score, and storyboard or collage sheets stood in for the missing multi-reference mode.</td><td width="33%" valign="top"><a href="https://x.com/mdmadeit/status/2132631621824028955"><img src="https://pbs.twimg.com/amplify_video_thumb/2132630573508173824/img/1CGyF8rAyj8uMFM_.jpg" alt="Neon jacket free-fall between towers in green haze" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mdmadeit-028955">Neon jacket free-fall between towers in green haze</a></b><br><sub>Kling 4.5 · @mdmadeit · 🔖 2.3k</sub><br>A figure in a neon-green jacket plunges between weathered towers while the camera chases from behind through green haze. The creator gave Kling 4.5 just a single still and some text.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/nbykos/status/2133124256255107555"><img src="https://pbs.twimg.com/amplify_video_thumb/2133124022623961088/img/Ib2BbBlUkVszvdpI.jpg" alt="Little witch spins rings of pink magic" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nbykos-107555">Little witch spins rings of pink magic</a></b><br><sub>Kling 4.5 · @nbykos · 🔖 1.8k</sub><br>A small blonde witch in a pointed hat swings a long staff and whips up great rings of pink magic on cream paper, framed vertically. The creator names only the model, Kling 4.5 Preview.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/axultan/status/2132538020817711615"><img src="https://pbs.twimg.com/amplify_video_thumb/2132537932045291520/img/LR0jRJjb0T1qEZNq.jpg" alt="Water mage versus light mage in a night city" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axultan-711615">Water mage versus light mage in a night city</a></b><br><sub>Kling 4.5 · @axultan · 🔖 1.2k</sub><br>A white-haired mage and a rival trade water and golden light around a lamplit square with a clock tower, above the manga pages that seeded the clip. The entire instruction to the agent was one line, quoted in the post: manga pages of the duel first, Kling animation second.</td><td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2134814173767053678"><img src="https://pbs.twimg.com/amplify_video_thumb/2134812526705537024/img/asOOaCj0MvJgp5s-.jpg" alt="Red-haired girl sprouts wings against a giant insect" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-053678">Red-haired girl sprouts wings against a giant insect</a></b><br><sub>Kling 4.5 · @aimikoda · 🔖 645</sub><br>A red-haired girl faces a glowing black insect on night streets until white wings burst out. The creator explains how to keep a reference collage from leaking into Kling 4.5 footage, shares the collage and sample panel notes, and reports success in three of four drafts.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/dogukanbuilds/status/2134298961380839746"><img src="https://pbs.twimg.com/amplify_video_thumb/2134234532844875778/img/rAy9Jv7Rx_iDI4xG.jpg" alt="Red-cape duel planned as 72 manga panels" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dogukanbuilds-839746">Red-cape duel planned as 72 manga panels</a></b><br><sub>Kling 4.5 · @dogukanbuilds · 🔖 591</sub><br>A red-caped fighter takes on a black shadow villain with white eyes, from moonlit rooftops to a sunset showdown, with a 72-panel storyboard tracking along below. Astra outlined the beats, GPT Image 2.6 on fal drew them for about 80 cents, and two panel sheets became the start and end images for Kling 4.5.</td><td width="33%" valign="top"><a href="https://x.com/suji_pop/status/2132848965733544116"><img src="https://pbs.twimg.com/amplify_video_thumb/2132848592272621568/img/pILJITwVTosqkOBf.jpg" alt="Fixing warped in-betweens in a fast anime fight" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=suji_pop-544116">Fixing warped in-betweens in a fast anime fight</a></b><br><sub>Kling 4.5 · @suji_pop · 🔖 582</sub><br>A pink-haired girl in neon sneakers crashes through rubble across labelled drafts that show what broke and what changed. The creator had GPT-6.3 Astra review the Higgsfield Kling 4.5 takes and rewrite the direction to cut smeared frames during big moves.</td><td width="33%" valign="top"><a href="https://x.com/muku_sns/status/2133038768693338507"><img src="https://pbs.twimg.com/amplify_video_thumb/2133038704881246208/img/Yc8cUaiFrZsf9ugd.jpg" alt="Hand-drawn basketball duel from twelve storyboard cuts" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=muku_sns-338507">Hand-drawn basketball duel from twelve storyboard cuts</a></b><br><sub>Kling 4.5 · @muku_sns · 🔖 289</sub><br>A black-haired player with glowing eyes takes on a towering defender in richly drawn sports anime. Midjourney made the characters and 12 single-panel storyboard cuts, Nano Banana 3 the character sheet, and one Kling 4.5 run produced all 30 seconds.</td>
</tr>
</table>

[All 18 in Action and VFX →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kling&c=action)

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv16zga65ehk">One short line, acted with many different emotions</a></b><br><sub>Kling 3.0 · @皇家绅士KATE-KING · 🔖 1.7k</sub><br>The same woman delivers one short Chinese line nine times, each take with a new feeling such as impatience, bottled-up anger or cool distance. Every take shows its full prompt, split into timed beats.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 Explainers and Education

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1djz9bwejw">Kling 3.0 and Seedance 2.0 compared with prompts</a></b><br><sub>Kling 3.0 · @赛博聊AI · 🔖 3.7k</sub><br>A vertical stacked comparison that prints each prompt above the Kling 3.0 and Seedance 2.0 results, covering a palace ruler, a blazing monkey deity and a suited gunman.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV15BXHBHEU9/"><img src="https://i2.hdslb.com/bfs/archive/a4f93499cc201441fa58c507f40ba4d31dea59a5.jpg@640w.webp" alt="Pool-float raccoon illustrates six Kling 3.0 tips" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv15bxhbheu9">Pool-float raccoon illustrates six Kling 3.0 tips</a></b><br><sub>Kling 3.0 · @AI导演Henry · 🔖 2k</sub><br>A raccoon in a straw hat and sunglasses, lounging on a swim ring with a drink, is the running demo for six hands-on lessons about making AI video with Kling 3.0.</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/nijokestu/status/2133577962238726408"><img src="https://pbs.twimg.com/amplify_video_thumb/2133577165253849088/img/dIyDTpdtGraFHnXs.jpg" alt="Collage first-frame trick, explained visually" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nijokestu-726408">Collage first-frame trick, explained visually</a></b><br><sub>Kling 4.5 · @nijokestu · 🔖 32</sub><br>A vertical explainer sets shot panels beside character and prop sheets on one landscape board used as the first frame in Kling 4.5 Preview. It then shows which film excerpt each panel produced.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/FellMentKE/status/2133581730405908549"><img src="https://pbs.twimg.com/amplify_video_thumb/2133581697128206336/img/jyzqxbI4mWB7szQ5.jpg" alt="One reference board used as Kling&#x27;s first frame" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fellmentke-908549">One reference board used as Kling&#x27;s first frame</a></b><br><sub>Kling 4.5 · @FellMentKE · 🔖 4</sub><br>A captioned walkthrough with its anime sword-fight result. The left half of one sheet holds the character and expressions, the right half the setting, and Kling 4.5 Preview takes the whole sheet as its opening image.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 Music Videos and Lyrics

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/miilesus/status/2131785424183996543"><img src="https://pbs.twimg.com/amplify_video_thumb/2131785195787358208/img/qyAre_sS_02I7E4-.jpg" alt="Singer in white walks a sunset beach with piano" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=miilesus-996543">Singer in white walks a sunset beach with piano</a></b><br><sub>Kling 4.5 · @miilesus · 🔖 293</sub><br>A music video cuts from a warm close-up of a singing woman to wide shots of her flowing white dress at the water&#x27;s edge, with a piano out near the surf. Midjourney V9 made the images, GPT Astra wrote the prompt and Kling 4.5 Preview generated the lip-synced video.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ozansihay-009126">Ebru marbling paints a promo film for Turkey</a></b><br><sub>Kling 4.5 · @ozansihay · 🔖 2.1k</sub><br>A Turkey promo rendered as ebru marbling: the Maiden&#x27;s Tower floats on swirling blue, a comb drags red drops, and the film settles on a single tulip. One Kling 4.5 prompt made the 30 seconds, with an ElevenLabs voiceover.</td><td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2133494409102831873"><img src="https://pbs.twimg.com/amplify_video_thumb/2133484563410382848/img/qWph5jva3uvDvSGr.jpg" alt="Seamless loop follows a red jet into orbit" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-831873">Seamless loop follows a red jet into orbit</a></b><br><sub>Kling 4.5 · @studio_yebisu · 🔖 397</sub><br>A 78-second seamless loop follows a small red jet through a crystalline passage and a ring of lights into orbit above Earth. The creator says it joins just three long Kling 4.5 Preview generations, packed with scene changes as a stress test, and praises the well-timed ambient sound.</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1PARxBUENH/"><img src="https://i0.hdslb.com/bfs/archive/a60b676ef6b0abdc7ee54338d43e04b669902836.jpg@640w.webp" alt="Rainy car window, storm lighthouse and lightning city" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1parxbuenh">Rainy car window, storm lighthouse and lightning city</a></b><br><sub>Kling · @何止维 · 🔖 2.7k</sub><br>Detailed Kling shots, among them a woman&#x27;s profile beside a rain-covered car window, a wave-battered lighthouse and forked lightning over a skyline, each shown with its prompt in Chinese and English.</td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1u6m2zEENG/"><img src="https://i2.hdslb.com/bfs/archive/94ad19cfb814ea8be3588f34b840d82e32215120.jpg@640w.webp" alt="Library leg cramp explodes into elastic 2D chaos" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1u6m2zeeng">Library leg cramp explodes into elastic 2D chaos</a></b><br><sub>Kling 4.5 · @慌Oo · 🔖 1.3k</sub><br>A one-minute retro-cel comedy where a student&#x27;s calf cramps in a quiet library and his body squashes, stretches and lunges at the lens while he keeps his mouth clamped. The Kling 4.5 prompt is shared, and the creator calls it a first-try 480p sample.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 Editing and Transformation

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1qcoif5/i_made_photorealistic_video_with_veo_then_applied/"><img src="https://external-preview.redd.it/cWt4ank1cGhxYmRnMapXfxSDqBbAOzPPSmuEO1SNF9j8osYo0HA7EPKOJ2yI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ccf6aabf98b9936802508cbc97090b449cf8b62f" alt="Realistic footage restyled into moving comic art" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=buildbacknever-1qcoif5">Realistic footage restyled into moving comic art</a></b><br><sub>Kling · u/BuildBackNever · ♥ 58</sub><br>Tense close-ups of men in an office and at a gas station move like painted comic panels. The creator generated realistic footage in Veo first, then carried an illustrated style over it with Kling motion control.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
