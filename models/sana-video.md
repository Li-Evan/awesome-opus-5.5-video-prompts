# SANA-Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/sana-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=sana-video)

> NVIDIA's open model turns text into 5-15 s clips with multiple shots, speech, sound and music. It runs on a single GPU with about 46-80 GB of memory.

| | |
|---|---|
| **Latest** | 2.5 |
| **Released** | 2026-12-07 |
| **Status** | Available |
| **By** | NVIDIA |
| **Where to use** | Open weights (Hugging Face, GitHub) and online demo; 46 GB GPU for 5 s |
| **Pricing** | Free; license differs by component |
| **Clip length** | 5, 10 or 15 s |
| **Resolution** | 1344x768, 24 fps |
| **Sound** | Speech, SFX, music (32 kHz stereo) |
| **Inputs** | Text only |

Base and few-step weights are Apache 2.0, but the audio VAE it downloads is MiniMax H3's, whose license does not cover the US, EU, UK or South Korea.

## How to prompt SANA-Video

**Formula**

```text
integrated_multimodal_description: [Shot 1] [style], [shot size] of [people and place]. [Speaker and voice] (S1) says: <d>[English] [line]</d> [Shot 2] At 00:05.000, the camera cuts to [new view and action].

overall_soundscape: [ambient and action sounds]

non_diegetic_music: [background music, or N/A]
```

**Do**

- Use the three labelled sections in order, separated by blank lines.
- Start later shots with a time, as in 'At 00:05.000, the camera cuts to'.
- Give each speaker a voice and an ID (S1, S2); wrap lines in &lt;d>[English] …&lt;/d> or &lt;d>[Chinese] …&lt;/d>.
- Write the descriptions in English, even when the dialogue is Chinese.
- For a one-line idea, let the built-in LLM rewriter expand it.

**Avoid**

- Don't send a short raw prompt without rewriting it.
- Don't expect stable text or anatomy in crowded scenes.

### Syntax examples

Written for this list to show the syntax; results will vary.

**Two 5-second shots with two speakers, then soundscape and music.**

```text
integrated_multimodal_description: [Shot 1] Realistic live action, a medium shot of a small bicycle repair shop in late afternoon light. A woman mechanic in a grease-stained green apron spins the rear wheel of an upside-down red bike and watches the rim wobble; in a calm, low voice (S1) she says: <d>[English] Still wobbling. Hand me the spoke key.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of a boy's hand holding up a small silver tool, and the boy asks in a high, eager voice (S2): <d>[English] This one?</d> No subtitles or captions appear on screen.

overall_soundscape: A ticking freewheel, tools clinking on the bench, a bus passing outside.

non_diegetic_music: N/A
```

[Official guide ↗](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5#prompt-format) · [SANA-Video ↗](https://nvlabs.github.io/Sana/Video25/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Keyword-prefixed portrait in a backlit forest

Starts with a comma list of light and framing keywords, then describes the person in full sentences.

```text
Evening, backlight, side lighting, soft light, high contrast, mid-shot, centered composition, clean solo shot, warm color. A young Caucasian man stands in a forest, golden light glimmers on his hair as sunlight filters through the leaves. He wears a light shirt, wind gently blowing his hair and collar, light dances across his face with his movements. The background is blurred, with dappled light and soft tree shadows in the distance. The camera focuses on his lifted gaze, clear and emotional.
```

<sub>[Hugging Face Diffusers SANA-Video docs](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/docs/source/en/api/pipelines/sana_video.md?plain=1#L156) · [Apache-2.0](https://github.com/huggingface/diffusers/blob/e4de37173a69081565cd9f93feb7861351122423/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Chef and sous chef trade lines in a busy kitchen

Two shots with a timestamped cut; dialogue sits in &lt;d> tags tied to a described speaker and voice.

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a medium shot frames a busy restaurant kitchen with steel counters and copper pans, where a head chef in his fifties with a white chef's jacket and a neat grey beard tastes a sauce from a wooden spoon, and the head chef with a deep, gravelly voice (S1) says: <d>[English] Almost there. It needs a pinch more salt.</d> The camera holds a static shot. [Shot 2] At 00:05.000, the camera cuts to a medium close-up of a young sous chef in her twenties with a black bandana, who stirs the pan and nods, and the young woman with a quick, confident voice (S2) says: <d>[English] Got it, chef. Plating it now.</d> Flames flicker on the stove behind her. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: Pans sizzling softly on a hot stove, plates and utensils clinking, a gas burner hissing and the low murmur of a busy kitchen.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L102) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T05_g20052.mp4)</sub>

### Boat ride under a bridge in a misty water town

Fifteen seconds of Chinese dialogue in three shots: a silent establishing shot, then one line per character.

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a quiet Chinese water town on a misty morning, white walls and black tiled roofs along a narrow canal, a small wooden boat gliding toward an old stone arch bridge. No one speaks, and the camera slowly moves forward along the water. [Shot 2] At 00:05.000, the camera cuts to a medium shot of the boatwoman, a Chinese woman in her forties with a blue printed headscarf and a blue cotton jacket, who pushes a long wooden oar at the back of the boat, and the woman with a clear, friendly voice (S1) says: <d>[Chinese] 坐稳了，要过桥了。</d> [Shot 3] At 00:10.000, the camera cuts to a medium close-up of the passenger, a young Chinese woman in her twenties with long black hair and a beige coat, who looks up at the bridge passing overhead, and the young woman with a soft, amazed voice (S2) says: <d>[Chinese] 这里真美，像画一样。</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A wooden oar creaking and dipping into calm water, small ripples lapping against the boat, birds singing in the mist and distant footsteps on a stone bridge.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L114) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_Z04_g21042.mp4)</sub>

### Baby dragon's first flight

A three-beat arc (try, resolve, fly) with one shot per beat and at most one line in each.

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a wide shot frames a grassy cliff edge above a green valley at sunrise, where a small round baby dragon with bright green scales, tiny wings and big golden eyes flaps its wings hard but only hops a little off the ground. No one speaks. [Shot 2] At 00:05.000, the camera cuts to a close-up of the little dragon as it takes a deep breath and narrows its eyes, and the little dragon with a small, determined voice (S1) says: <d>[English] I can do this.</d> [Shot 3] At 00:10.000, the shot cuts to a wide shot as the little dragon runs, leaps off the cliff and soars over the valley with its wings spread wide, and the little dragon (S1) shouts with joy: <d>[English] I'm flying!</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A soft morning breeze, small wings flapping hard, little feet thudding on the grass and a big rush of wind as the dragon takes off.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L126) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T28_s7028.mp4)</sub>

### Rooftop promise at sunset, anime

Two-shot anime dialogue: name the art style first, then give each speaker a look and a voice.

```text
integrated_multimodal_description: [Shot 1] 2D anime style, hand-drawn cel animation, a medium shot frames a school rooftop at sunset, the sky glowing orange and pink and cherry blossom petals drifting past. A high school girl with short black hair and a sailor uniform leans on the railing, turns to her friend and, with a bright, youthful voice (S1), says: <d>[English] Promise we'll still be friends next year.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of her friend, a boy with messy brown hair and a dark school blazer, who grins as the wind ruffles his hair, and the boy with a warm, cheerful voice (S2) replies: <d>[English] Of course. That's a promise.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed.

overall_soundscape: A gentle evening breeze, cicadas buzzing in the distance, a school bell ringing far away and petals rustling across the rooftop.

non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 model card gallery](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md?code=true#L138) · [Apache-2.0](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5/blob/dc66470bd7ae70efe0ff527452375bc077ffb278/README.md) · Prompts copied unchanged from the gallery blocks of the model card. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T14_g20144.mp4)</sub>

### Woman wrapped in colorful swirling smoke

A compact recipe: subject, effect, light, then shot size and focus.

```text
A woman surrounded by swirling smoke of vibrant colors, warm light bathing her figure. Medium shot, soft focus.
```

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Anime girl looks back from a ship deck

Names the style first, then subject, background and framing, in three short sentences.

```text
Japanese animated film style, a young woman standing on a ship's deck, looking back at the camera with a serene expression. The background shows the ocean and sky stretching out behind her. Medium shot focusing on her profile.
```

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L4) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Pink pig sprints at the camera in Tokyo

Movement toward the camera plus "Close-up, dynamic shot" gives energy in two sentences.

```text
A lively pink pig running swiftly towards the camera in a bustling Tokyo alleyway, surrounded by neon lights and signs. Close-up, dynamic shot.
```

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L8) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Toy robot in jeans strolls across Antarctica

An odd pairing made concrete with clothes, gait, expression and a wide shot that shows the scale.

```text
A toy robot in blue jeans and a white t-shirt leisurely walking in Antarctica as the sun sets beautifully. The robot has a friendly expression, moving with smooth steps. Wide shot capturing the vast icy landscape and colorful sky.
```

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/video_prompts_samples.txt?plain=1#L10) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Rain of everyday objects from a blue sky

A surreal idea with a clear camera plan: bird's-eye view, then a slow tilt down to one object landing.

```text
A surreal and dreamlike sequence where thousands of random everyday objects fall from a clear blue sky against a vast open landscape. Objects such as umbrellas, bicycles, books, and toys descend gracefully, creating a chaotic yet harmonious rain of items. The camera captures this magical scene from a bird's-eye view, slowly tilting down to focus on a single object landing softly on the ground. The objects vary in size, shape, and color, adding vibrant detail to the composition. The video maintains a continuous flow of falling objects throughout, emphasizing their natural motion and the serene beauty of the moment.
```

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/longsana_val.txt?plain=1#L4) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Horned brown cow gallops in slow motion

Image-to-video: a low angle and slow motion make a running cow feel almost airborne.

```text
A majestic brown cow with large curved horns gallops across a dusty field under a clear blue sky. The cow's powerful strides kick up clouds of dust, creating a dynamic sense of motion. The camera captures the animal from a low angle, emphasizing its imposing presence against the vast, open landscape. The sunlight highlights the cow's glossy coat, adding depth and vibrancy to the scene. A slow-motion effect enhances the fluidity of the cow's movement, making it appear almost airborne.
```

<sub>[SANA-Video and LongSANA sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sample_i2v.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### T-rex breathes fire at sunset

Single static shot: the energy comes from the subject, while sound and music get their own labelled fields.

```text
integrated_multimodal_description: [Shot 1] Cinematic, live-action, a close-up shot frames a Tyrannosaurus rex roaring fiercely against a dramatic sunset backdrop with rolling hills and scattered clouds. The dinosaur's mouth is agape as flames erupt from its jaws, sparks fly, and its eyes glow with intense prehistoric power. The camera holds a static shot to capture the raw energy and epic action of the moment. overall_soundscape: A deep, guttural roar fills the air as flames roar and crackle violently from the dinosaur's jaws. Sparks hiss and pop against the wind, accompanied by the distant rumble of thunder and the ambient whoosh of fire. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0195_ours.mp4)</sub>

### Dogfight through an asteroid field

Colour-codes the two ships and states camera amplitude and speed.

```text
integrated_multimodal_description: [Shot 1] 3D CG, cinematic, a medium-wide shot captures a dynamic space battle between two sleek futuristic spacecraft amidst a field of asteroids with a distant planet in the background. The leading ship, emitting bright blue exhaust, maneuvers skillfully and fires blue energy beams at adversaries. The trailing ship, with red glowing thrusters, retaliates with red laser shots, creating a vivid display of light and motion. Explosions and debris fly as the ships weave through the asteroid field, their engines roaring with power. The camera tracks the action with large amplitude at fast speed to emphasize the high-speed combat. overall_soundscape: The roaring of powerful engines dominates the scene, punctuated by the sharp crackle of blue and red energy beams firing, the metallic clatter of debris flying, and the deep rumble of distant explosions. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L2) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0172_ours.mp4)</sub>

### Dancer spinning among fire rings in slow motion

Names the camera rig, its height and its speed: steadicam, hip height, slow motion.

```text
integrated_multimodal_description: [Shot 1] Live-action, cinematic, a medium-wide shot at dusk frames a cobblestone square illuminated by flickering torches casting intense orange flames. A dancer wearing a golden bodysuit and a flowing skirt performs graceful spins, her metal belt enhancing her fluid movements. Fire rings create spiraling patterns in the air around her. A steadicam captures her dance in slow motion at hip height, casting dramatic shadows on the ground. overall_soundscape: The crackle of torches and the rhythmic whoosh of fire rings fill the air, accompanied by the soft thud of cobblestones and the swish of the dancer's flowing skirt. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/t2av/case_0004_ours.mp4)</sub>

### A little robot asks what a flower is

Question and answer split across a timestamped cut, each voice described differently.

```text
integrated_multimodal_description: [Shot 1] 3D animated, Pixar-style, a medium shot frames a sunny backyard garden full of colorful flowers, where a small round white robot with big glowing blue eyes kneels beside a little girl of about seven with red pigtails and green overalls. The robot points one metal finger at a tiny yellow flower, and the little robot with a gentle, curious, slightly electronic voice (S1) asks: <d>[English] What is this? It's so small.</d> [Shot 2] At 00:05.000, the camera cuts to a close-up of the little girl, who smiles widely, and the little girl with a sweet, high voice (S2) replies: <d>[English] It's a flower. Be gentle, it's alive.</d> Butterflies flutter in the soft-focus background. Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Birds chirping in a sunny garden, bees buzzing softly around the flowers, the faint whir and click of the robot's motors and leaves rustling in a light breeze. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_10s.txt?plain=1#L3) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T03_g20032.mp4)</sub>

### Keeper lights the lamp as a storm rolls in

Fifteen seconds in three shots, moving from the exterior to the lamp room to the face, each cut timed.

```text
integrated_multimodal_description: [Shot 1] Live-action, photorealistic, a wide shot frames a white stone lighthouse on a rocky cliff at dusk, dark waves crashing against the rocks below and storm clouds rolling in over the sea. No one speaks, and the camera slowly pushes in toward the lighthouse. [Shot 2] At 00:05.000, the camera cuts to a medium shot inside the lamp room, where an old lighthouse keeper in his seventies with a thick white beard and a dark blue wool sweater turns a brass crank beside the great glass lens, and the old man with a deep, rough voice (S1) mutters: <d>[English] Steady now. Almost there.</d> [Shot 3] At 00:10.000, the shot cuts to a medium close-up of the keeper as the lamp flares to life and its bright beam sweeps out across the dark sea, the warm light passing over his face, and the old man (S1) smiles and says quietly: <d>[English] There. Now the ships can see us.</d> Do not display spoken dialogue as subtitles or captions anywhere in the video. Text naturally present within the scene is allowed. overall_soundscape: Waves crashing on the rocks, a strong sea wind howling around the tower, the creak and click of a brass crank and a low ship's horn far away. non_diegetic_music: N/A
```

<sub>[SANA-Video 2.5 sample prompt files](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/asset/samples/sana_video25_demo_15s.txt?plain=1#L1) · [Apache-2.0](https://github.com/NVlabs/Sana/blob/edd85c306b0ed33615e83069bc57dfa016b801da/LICENSE) · Prompts copied unchanged, one line of the sample files each. · [▶ Sample clip](https://huggingface.co/datasets/Efficient-Large-Model/Sana-assets/resolve/21abbb0d08f0ad3544da00f06b1aff8e2ef6be29/Video25/media/src/talk/case_T22_s6022.mp4)</sub>

## Community cases (3)

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/xieenze_jr/status/1972865626399285693"><img src="https://pbs.twimg.com/amplify_video_thumb/1972865558258630656/img/JkzdEUOmu9o962vA?format=webp&amp;name=small" alt="Three rockets lift off from a desert base" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xieenze_jr-285693">Three rockets lift off from a desert base</a></b><br><sub>SANA-Video · @xieenze_jr · 🔖 65</sub><br>Flame and orange dust billow as three rockets rise together beside parked trucks with mountains behind. It accompanied the SANA-Video release as a sample of its fast video generation.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xieenze_jr-364373">SANA-Video 2.5 reel: speech, shots, sound effects</a></b><br><sub>SANA-Video 2.5 · @xieenze_jr · 🔖 282</sub><br>A 74-second reel shows spoken lines in live-action, anime and 3D looks, a three-shot baby-dragon story, sound-matched creature, space-battle and explosion clips, then speed figures. It was posted for the release, and the project page says each clip and its audio came from SANA-Video 2.5.</td><td width="33%" valign="top"><a href="https://x.com/xieenze_jr/status/2080515566964760764"><img src="https://pbs.twimg.com/amplify_video_thumb/2080515508412256256/img/VrM-zPyQocfD_b7H?format=webp&amp;name=small" alt="SANA-Video 2.0 montage: bottle village to popcorn" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=xieenze_jr-760764">SANA-Video 2.0 montage: bottle village to popcorn</a></b><br><sub>SANA-Video 2.0 · @xieenze_jr · 🔖 219</sub><br>A 24-second montage moves from a tiny village sealed in a bottle on a rough sea to fireworks over a snowy cabin, a fish riding a bicycle, a soaring hawk and bursting popcorn, ending on a grid of clips. Enze Xie posted it to announce SANA-Video 2.0 and its hybrid-attention design.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
