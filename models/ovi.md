# Ovi

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/ovi.md) · [Open in the gallery](https://li-evan.github.io/awesome-ai-video-prompts/?m=ovi)

> Character.AI's open model that generates video and sound in one go from text or a first frame: lip-synced dialogue, sound effects and music, up to 10 seconds.

| | |
|---|---|
| **Latest** | 1.1 |
| **Released** | 2025-11-10 |
| **Status** | Available |
| **By** | Character.AI |
| **Where to use** | GitHub code and Hugging Face weights; ComfyUI via WanVideoWrapper; the team also links runs on WaveSpeed and a Hugging Face Space |
| **Pricing** | Free weights (Apache 2.0) |
| **Clip length** | 10 s; 5 s models also available |
| **Resolution** | 960×960-level, 24 fps; 9:16, 16:9, 1:1 and more |
| **Sound** | Lip-synced speech, sound effects, music |
| **Inputs** | Text only, Image to video |

Not released yet: copying a voice from a sample, a faster distilled model and training scripts. Needs at least 32 GB of GPU memory with CPU offload on (about 80 GB without), or 24 GB with 8-bit weights at slightly lower quality. The model card lists English only. The download script also takes two audio decoder files from MMAudio's Hugging Face repo, labelled CC BY-NC 4.0 (non-commercial), so check before commercial use.

## How to prompt Ovi

**Formula**

```text
[Who we see: looks, clothes, place, light, framing]. [What happens, in order].
The [person] says, <S>[line]<E>. [Reaction or next action], then says <S>[next line]<E>.
Audio: [voice: gender, age, accent, pitch, emotion, pace]; [effects, ambience, music].
```

**Do**

- Put only the words to be spoken between &lt;S> and &lt;E>, at the point in the action where they are said.
- End with 'Audio:' and describe the voice (gender, age, accent, pitch, emotion, speed), or the effects and music if nobody speaks.
- Write one paragraph in time order; the official 10-second examples run about 100–180 words.
- Write the description in English. The model card lists only English, though the maker's demos also include some Spanish, German and Korean lines, so test other languages before relying on them.
- For a conversation, tell people apart by their looks and say who speaks each line.
- It does best with people; try a few seeds, since results vary.

**Avoid**

- Relying on tiny objects or intricate textures.
- Asking for cuts or a story across several scenes.
- Crowding the clip with talk; official 10-second examples use about 50 spoken words at most.
- Counting on hi-fi music; the audio is 16 kHz.

[Official guide ↗](https://github.com/character-ai/Ovi) · [Ovi ↗](https://aaxwaz.github.io/Ovi/)

<a id="official-prompts"></a>

## Copy-ready prompts from official sources

### Singer and guitarist trade shouted lines

Ovi syntax: spoken words sit between &lt;S> and &lt;E> inside the scene, and all other sound goes in one AUDCAP block at the end.

```text
A concert stage glows with red and purple lights. A singer in a glittering jacket grips the microphone, sweat shining on his brow, and shouts, <S>AI declares: humans obsolete now.<E>. The crowd roars in response, fists in the air. Behind him, a guitarist steps to the mic and adds to say <S>We fight back with courage.<E>. The energy peaks as the lights flare brighter.. <AUDCAP>Electric guitar riffs, cheering crowd, shouted male voices.<ENDAUDCAP>
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_t2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Furious scream at the interrogation mirror

A compact drama beat: one action, one line, then physical signs of anger and the room's echo as audio.

```text
A man in a dim interrogation room slams the table and screams at the mirror, <S>They are out of control!<E>. His voice cracks with fury, face pressed close to the glass, breath fogging it as he roars again.. <AUDCAP>Table slam, deep guttural scream, metallic reverb from small room.<ENDAUDCAP>
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_t2v.csv?plain=1#L12) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Street dance over a harbor panorama

Dance moves are written in order, a Spanish line sits inside &lt;S> tags, and the music is described after 'Audio:'.

```text
A young man wearing a light blue hoodie, dark pants, and a white baseball cap is performing a dynamic street dance on a stone terrace. In the background, there's a stunning panoramic view of a city sprawling along a large body of water, with a long bridge and a distant statue visible under a bright, sunny sky. He begins on one knee, leaning back with one hand raised, then fluidly rises, bringing his hands to his head before dropping them down. He executes a quick succession of intricate footwork, shifting his weight rapidly and performing small hops and shuffles. His movements are sharp and precise, with a strong rhythmic quality. He bends his knees and extends his arms, then continues with more fast-paced footwork, incorporating body isolations and flowing arm movements. The dance is energetic and expressive, with the dancer's shadow stretching out behind him on the sunlit pavement. <S>Ovi diez segundos, mira cómo baila este algoritmo.<E> Audio: Upbeat, electronic dance music with a strong beat and synthesised elements, a processed, slightly robotic-sounding male voice speaking a Spanish phrase.
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L2) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Black-and-white portrait comes to life

Writes the change of expression between lines, reflective to amused to joyful, so the face acts along with the speech.

```text
A woman, framed in stark black and white, wears a dark, possibly velvet, head covering with a ruffled accent on the side, and a simple dark top. Her eyes are accentuated with bold eyeliner. She looks thoughtfully, then speaks with an earnest expression, <S>Back then we only had five seconds, total. Utter chaos.<E> She pauses briefly, looking away, then back to the camera, her expression becoming more reflective as she continues, <S>Now this portrait gets a full ten seconds, and I still forgot to blink.<E> A slight grimace-like smile crosses her face, quickly transforming into a wide, joyful grin as she exclaims, <S>And I thought, wow, she survived the Ovi upgrade and looks great.<E> She smiles broadly, eyes sparkling, before speaking again with an enthusiastic, beaming expression, <S>So I immediately went down to the gift shop and bought the extended cut print.<E> Audio: A clear, articulate female voice speaking with a reflective, then amused and finally joyful tone. The sound is dry and direct, indicating a close-up recording in a quiet environment.
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L3) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Three-piece rock band under purple lights

Lays the players out left, center-back and right, then puts sung lines in tags so it is clear who sings and who plays.

```text
A three-person band performs on a dark stage illuminated by purple and red stage lights. On the left, a woman with long red hair plays an electric guitar and sings into a microphone, wearing a dark top, jeans, and a white scarf adorned with skull patterns. Behind her is an amplifier. In the center-back, a drummer with a cap is actively playing his drum kit. On the right, a man with long hair, wearing a black t-shirt and jeans, plays a bass guitar. The woman begins to sing, <S>Are you gonna stay for all ten seconds of this Ovi demo?<E> She continues her energetic performance, her mouth open as she sings, <S>Or are you gonna say I never tried to overfit this chorus?<E> before continuing with, <S>Say I never gave you maximum chaos per frame.<E> The band members are all focused on their instruments, contributing to the live performance. Audio: Upbeat rock music featuring electric guitar, bass guitar, and drums. Clear, strong female vocals are singing the lyrics.
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L6) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Stand-up comic tells a weary joke

Ties one hand gesture to a particular phrase in the line, so body language lands on the beat of the joke.

```text
A bald man with a prominent white beard stands center stage, holding a microphone in his right hand. He wears a casual grey sweatshirt and dark pants, with a dark red curtain serving as the backdrop. A dark shadow of a person is cast on the curtain to his right. He speaks, slightly hunched forward, as if relating a personal anecdote. <S>Went out with a dead battery, so sure, we can try, but I'd love six to eight weeks for a full recovery and at least ten seconds of Ovi to explain what happened.<E> As he says full recovery, he raises his left hand with his palm open, then brings it down in a gesture of resignation, looking down at the stage floor as he finishes speaking. Audio: A male voice speaks calmly, interspersed with light, good-humored crowd laughter.
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L9) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Apology that does not fit five seconds

Four turns of dialogue stay clear because each line is introduced with who speaks and what they are doing.

```text
In a dimly lit bar or diner with a green ambient light, a woman with short, curly brown hair and a white button-up shirt sits thoughtfully, looking down and touching her chin. A man with curly brown hair and a dark shirt with colorful patterns on the shoulder leans towards her from a green booth, holding a drink and smiling gently. He speaks to her, <S>I said I was sorry and I meant it. It just didn't fit in the five second version.<E> He continues, <S>Now Ovi gave me ten and I'm using all of them to be wrong again.<E> The woman looks up, her expression serious, and gestures with her left hand, a ring visible on her finger. She responds, <S>Impressive consistency.<E> The man leans back slightly, still holding his drink, and looks at her expectantly, <S>Would you mind telling me if the director can cut this take?<E> Audio: Upbeat background music, faint murmur of conversation, calm male voice, slightly dismissive female voice, clinking of glasses.
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L11) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

### Vlogger applies foundation and chats to camera

A vlog-style clip: a prop in hand, a second person reacting, and direct-to-camera lines in a creator's voice.

```text
A young woman with light brown hair pulled into two buns with purple scrunchies, wearing a grey turtleneck, holds a bottle of foundation and speaks to the camera. Beside her, an older woman with blonde, wavy hair and a grey ribbed sweater smiles, looking at the younger woman. The background features white shelves adorned with plants, candles, and a small globe. The younger woman gestures with the foundation bottle as she says, <S>So first things first, we're gonna do foundation, because now I actually have time.<E> She then looks directly at the camera, gesturing with her hands, and continues, <S>With Ovi's ten seconds, you've probably seen this look evolve in real time instead of a jump cut mess.<E> She pauses briefly, then adds, <S>In every clip before, I was sprint blending.<E> She smiles broadly at the camera. Audio: Clear, friendly female voices, with the younger woman's voice being upbeat and the older woman's voice gentle and pleased.
```

<sub>[Ovi repository (Character.AI)](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/example_prompts/gpt_examples_10s_t2v.csv?plain=1#L14) · [Apache-2.0](https://github.com/character-ai/Ovi/blob/5b69b25a4b3115216e9ea53a37a04410be6ad39a/LICENSE) · Prompts copied unchanged from the source; translations added.</sub>

## Community cases (3)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="50%" valign="top"><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgnewmedia-864927">Tense two-shot at a foggy military camp</a></b><br><sub>Ovi 1.0 · @alexgnewmedia · 🔖 2 · <a href="https://x.com/alexgnewmedia/status/1974819659967864927">prompt ↗</a></sub><br>A woman in a white sleeveless top and a man in a dark coat hold a tense exchange under floodlights in thick fog while soldiers move among vehicles behind them. It is one of the creator&#x27;s early Ovi tests, with dialogue and sound generated together with the picture.</td><td width="50%" valign="top"><a href="https://x.com/alexgnewmedia/status/1974819663377760330"><img src="https://pbs.twimg.com/amplify_video_thumb/1974815375633043457/img/lbULwj8fTlPdDKXp?format=webp&amp;name=small" alt="Weary knight murmurs on a misty forest path" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgnewmedia-760330">Weary knight murmurs on a misty forest path</a></b><br><sub>Ovi · @alexgnewmedia · ♥ 4 · <a href="https://x.com/alexgnewmedia/status/1974819663377760330">prompt ↗</a></sub><br>An armored knight in a red cloak stands on a fog-bound woodland trail and speaks one quiet, weary line over matching forest ambience. The full Ovi prompt is posted.</td>
</tr>
</table>

### 🎤 Talking, UGC and Vlogs

<table>
<tr>
<td width="50%" valign="top"><a href="https://x.com/alexgnewmedia/status/1974819655798657314"><img src="https://pbs.twimg.com/amplify_video_thumb/1974813227427962880/img/T500oysrVWiVeMki?format=webp&amp;name=small" alt="Woman in amber shades speaks on a street" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-ai-video-prompts/?p=alexgnewmedia-657314">Woman in amber shades speaks on a street</a></b><br><sub>Ovi · @alexgnewmedia · 🔖 99 · <a href="https://x.com/alexgnewmedia/status/1974819655798657314">prompt ↗</a></sub><br>A woman with wavy hair and a red jacket addresses the lens as it eases toward her on a sunny city street, with voice and picture generated together. The creator shared the prompt used with the open-source Ovi model.</td><td width="50%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
