# Midjourney Video

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/midjourney-video.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=midjourney-video)

> Turns one image into a 5 s clip that can be extended to 21 s. It cannot make video from text alone.

| | |
|---|---|
| **Latest** | V1 |
| **Released** | 2025-06-18 |
| **Status** | Available |
| **By** | Midjourney |
| **Where to use** | midjourney.com and Discord, paid plans |
| **Pricing** | $10-120/month; a 4-video SD job uses about 8 GPU-minutes |
| **Clip length** | 5 s, extendable to 21 s |
| **Resolution** | 480p; 720p on Standard plan and up |
| **Sound** | None documented |
| **Inputs** | Image to video |

Companies earning over $1M a year need the Pro or Mega plan.

## How to prompt Midjourney Video

**Formula**

```text
[subject] [how it moves], [camera movement], [pace] --motion [low|high] --raw --bs 1
```

**Do**

- Use --motion low for subtle movement and --motion high for big action, which can glitch.
- Add --raw so your words have more control over the motion.
- Use --loop for a seamless loop, or --end with an image URL to set the last frame.
- Use --bs 1 while testing to save GPU time.
- Use Extend Manual to change the prompt for the next 4 seconds.

**Avoid**

- Other image parameters; video accepts only --motion, --raw, --loop, --end and --bs.
- Expecting HD in Relax mode; HD runs in Fast mode only.
- Re-describing what the start image already shows (general practice).

### Syntax examples

Written for this list to show the syntax; results will vary.

**Small, specific movements suit low motion.**

```text
The paper lanterns sway gently and the old man slowly lifts his teacup, steam curling; the camera drifts a little closer --motion low --raw
```

**Big action with high motion; one video at a time while testing.**

```text
The surfer drops down the face of the wave, spray bursting past the lens, the camera racing alongside --motion high --raw --bs 1
```

[Official guide ↗](https://docs.midjourney.com/hc/en-us/articles/37460773864589-Video) · [Midjourney Video ↗](https://www.midjourney.com)

## Community cases (27)

### 🎬 Stories and Short Films

<table>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1th9euy/an_artificial_zombie_apocalypse_newsroom/"><img src="https://external-preview.redd.it/cGppNTZ6NXo4MDJoMfGzvtqEHWemOzxOv3SNdqj32xd69iK7xcFlwuYHI7FQ.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=00a001512f156695d44ab9a3c8f03a55326c43e2" alt="Found-footage zombie outbreak inside a TV newsroom" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eyetoai-1th9euy">Found-footage zombie outbreak inside a TV newsroom</a></b><br><sub>Midjourney · u/EyeToAI · ♥ 2.4k</sub><br>A two-and-a-half-minute vertical found-footage piece that tells a zombie outbreak through timestamped camcorder shots, a news anchor on an old CRT set and dim office corridors.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1s0as44/a_10000_year_journey_to_find_you/"><img src="https://external-preview.redd.it/em5jNjc5emdqaXFnMQz2NdZVPV7EPZq3LyITYY27aZLlydHWQFCizgMQu3kz.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=0098b1c2d8686bc00dd361856182cae46956c2d1" alt="Lone travelers roam alien worlds beneath giant planets" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=negrocollegefund-1s0as44">Lone travelers roam alien worlds beneath giant planets</a></b><br><sub>Midjourney · u/NegroCollegeFund · ♥ 1.1k</sub><br>A two-minute animated short in which lone travelers, mostly young women with backpacks or space gear, cross snow, deserts, cliffs and shallow seas under towering clouds and enormous planets.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1y6zr5q/look_how_far_weve_come/"><img src="https://external-preview.redd.it/ZzFreW44YTAzNzRpMUdVC1bO4GdlCYwWtkTJEZ-AvaRMbBC_TBTmkVkDn7MU.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4df14ef0870fb1739acc6707d1df10ab26d55b6b" alt="Spacecraft drifts toward a glowing black hole" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=uisato-1y6zr5q">Spacecraft drifts toward a glowing black hole</a></b><br><sub>Midjourney · u/uisato · ♥ 252</sub><br>A 30-second short that pairs sweeping black-hole vistas with a craft skimming through amber gas, with short lines of text on screen.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/1937957412373217473"><img src="https://pbs.twimg.com/amplify_video_thumb/1937955973571702785/img/bVhECZnOhFJUSkHA?format=webp&amp;name=small" alt="Curly-haired boy drifts from plaza to beach" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-217473">Curly-haired boy drifts from plaza to beach</a></b><br><sub>Midjourney · @nickfloats · 🔖 1.1k</sub><br>In an animated-feature look, one boy goes from a busy square to flowery rocks and a deck chair beside a seagull. The creator says it all grew out of one still, pushed into new scenes by extending the Midjourney video again and again.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1vqe2o2/meridian_group_742_pm/"><img src="https://external-preview.redd.it/ZGl4dTFjeGY0dWpoMabPyNlarB4_INzJFhI7A97mH4rLkIsQwgalKLNbMwML.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=28e4c84c53f577f542f9bb5c3e1369c048a94fa7" alt="Office night turns to chaos in found footage" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=metr0punk-1vqe2o2">Office night turns to chaos in found footage</a></b><br><sub>Midjourney · u/metr0punk · ♥ 1.1k</sub><br>A 13-second vertical found-footage clip in which a late evening in an open-plan office breaks into panic as paper piles up and flies.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1y33q7q/brunswick_west/"><img src="https://external-preview.redd.it/bnZka25tcDE2OTNpMaS99f1CJ50mmzTquVdPmdqrjU3Y4YDcrU6IjnLpB88e.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=3dedbd0eb66df2e2e2f076decc14cc0f89f368ef" alt="Suburban disaster footage hints at an adversary" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=metr0punk-1y33q7q">Suburban disaster footage hints at an adversary</a></b><br><sub>Midjourney · u/metr0punk · ♥ 930</sub><br>A 25-second vertical found-footage sequence: a crumpled sedan, a plane flying low over rooftops and a wall poster naming &#x27;The Adversary&#x27;.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1y4ci9b/warrawong_estate/"><img src="https://external-preview.redd.it/dGt6dXc3bG80azNpMZxsOw7FiBfj1ocsCltWCmFnuSfo0EpvE6qseis6DqcS.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ef55a9c75c1061e2d5a481f00fcc8028eb8d10e1" alt="Camcorder wedding ends in panic and hazmat suits" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=metr0punk-1y4ci9b">Camcorder wedding ends in panic and hazmat suits</a></b><br><sub>Midjourney · u/metr0punk · ♥ 205</sub><br>A 25-second vertical found-footage piece: a hillside wedding with a bride in white breaks into a stampede, then people in hazmat suits and gas masks restrain a bald, snarling child in a wheelchair. It ends on a fictional agency&#x27;s archive card.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1yjlqsh/the_day_the_sky_shattered_226/"><img src="https://external-preview.redd.it/MDUweTdxd2MzOTdpMTewcPAmtjetZ5t-ZRQnVH1bsiFBOjh41QKmoihuMRlu.jpeg?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=6ef0892486f5b00ee2587edd77493c14068eaf3e" alt="Dark citadel and knight under a shattering sky" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=slave_human-1yjlqsh">Dark citadel and knight under a shattering sky</a></b><br><sub>Midjourney · u/Slave_Human · ♥ 109</sub><br>A 29-second vertical dark-fantasy sequence: a fortress on a cliff, an armored knight holding up a flame and lightning striking across the curve of a planet.</td><td width="33%"></td>
</tr>
</table>

### ⚡ Action and VFX

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1yp2bn6/smoke_break/"><img src="https://external-preview.redd.it/aGswZXVqNnl5bDhpMRjAj6rBpkllKcOU4eY82z3P_YSdEUAqpylIF4Vjpqx2.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4dee9d292c6c9551903d03bfaac0b50a2a9cdf91" alt="Red-coated fighter battles across a smoky rooftop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=protec_my_balls-1yp2bn6">Red-coated fighter battles across a smoky rooftop</a></b><br><sub>Midjourney · u/Protec_My_Balls · ♥ 192</sub><br>A one-minute anime action short: a fighter in a red hooded coat and pink lenses scraps across a burning city rooftop, then the scene turns to a dark face-off with a green-goggled man.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ✨ Motion Design and Showreels

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/egeberkina/status/1953479810098852050"><img src="https://pbs.twimg.com/amplify_video_thumb/1953478093638692865/img/9qXlY0OBMYXE_UZ4?format=webp&amp;name=small" alt="Teal space toys morph in a seamless loop" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=egeberkina-852050">Teal space toys morph in a seamless loop</a></b><br><sub>Midjourney · @egeberkina · 🔖 1.9k</sub><br>A telescope satellite, a rover and a tiny astronaut in matching teal turn into one another on a white backdrop. The creator animated the loop in Midjourney&#x27;s HD video mode, starting from a look built with GPT-4o JSON prompting.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 📜 History and Documentary

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1uo146e/roman_empire_restored_footage_concept/"><img src="https://external-preview.redd.it/Y3FubDd6aGNvZWJoMTU9U4IRThRlVUfbt_tYyqOg2BzF06W8jtG8F2s-WdKt.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=04d3c8bc80bb7d79cab42dfe88290249f867c7eb" alt="Ancient Roman life presented as restored footage" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=frontbackend-1uo146e">Ancient Roman life presented as restored footage</a></b><br><sub>Midjourney · u/frontbackend · ♥ 1.1k</sub><br>A concept of about eight and a half minutes that treats ancient Rome like recovered film: army camps, painted street fronts and a man tending his donkey, with captions.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 Worlds, 3D and Scenery

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1rjo1ri/i_of_the_storm/"><img src="https://external-preview.redd.it/eDY2Yng4c2JxdG1nMX8fqsPYvj7JnTMbhO-Ln47KQLDg1HBOZC_7_o5E47dr.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9390f5255d1152da823d50b30673fd58224f011c" alt="A giant eye swirls from storm and sea" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dropdeadlegs84-1rjo1ri">A giant eye swirls from storm and sea</a></b><br><sub>Midjourney · u/Dropdeadlegs84 · ♥ 3.2k</sub><br>In a painterly coastal landscape, rolling clouds and surf curl into an enormous eye above a winding path, brought to life for five seconds with Midjourney video.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1x9h9av/driving_under_the_influence/"><img src="https://external-preview.redd.it/Mzl4YW96eXY1YndoMZ3HK8q7hzxjpmx_jNvUI2mlanto4PPwbvs1kVAZHSk6.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=4811c63219a0a320d6aa1754fbee39fb593fbc31" alt="A first-person drive into impossible roads" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1x9h9av">A first-person drive into impossible roads</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 2.5k</sub><br>Hands stay on the wheel while the view through the windshield keeps folding into colonnades and tangled steel structures, in a 16-second vertical Midjourney video.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1xxxdqc/driving_on_bad_news/"><img src="https://external-preview.redd.it/Z2JnaWc2ZW9yMDJpMbnAzpy5o6G3k8kuTDFiYi7JiouxhQ9x1zo_ATt0Pjrm.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=de5d01ea0a3edcd6dcc9a2922ccaaf1235d5f905" alt="POV drive where the freeway folds overhead" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1xxxdqc">POV drive where the freeway folds overhead</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.4k</sub><br>An 18-second vertical shot from the driver&#x27;s seat where a packed freeway bends and curls upward like a folding city.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/1944758449599844461"><img src="https://pbs.twimg.com/amplify_video_thumb/1944750769766359040/img/btzKTjDUjSuADd76?format=webp&amp;name=small" alt="Cozy Midjourney moodboard in warm film tones" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-844461">Cozy Midjourney moodboard in warm film tones</a></b><br><sub>Midjourney · @nickfloats · 🔖 391</sub><br>A two-minute reel of hills seen from a moving window, an open book by the sea and quiet tabletop moments, all Midjourney video. The creator reports 115 jobs yielding 460 clips for roughly $23 in under an hour.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1uwx3hp/angelic_visions/"><img src="https://external-preview.redd.it/MDYzY2kwZDAyY2RoMYzmka_7xzNGZUuhwtyUMRJUdE5RIRw5MPwoyrvDbLt7.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=956c55ffd91fff7b9b8579854788d49040e6b485" alt="Angelic tableaux lit like a vintage stage show" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1uwx3hp">Angelic tableaux lit like a vintage stage show</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.3k</sub><br>A 20-second vertical vision of winged, statue-like figures gathered around a seated onlooker, ending inside glowing geometric lines.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1wwo7uu/flooded_rooms/"><img src="https://external-preview.redd.it/aG1oY25mbDZmOXRoMUATM9FunrhmRcSd3-X_eJ8933QI_c2gH-uDKSMevmfs.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=9aa22184e6ab7b4e7ca98c93e3572ae9ab58c38d" alt="Palace halls and rooms flooded by ocean waves" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hauntedplayback-1wwo7uu">Palace halls and rooms flooded by ocean waves</a></b><br><sub>Midjourney · u/HauntedPlayback · ♥ 1.2k</sub><br>A 93-second vertical montage of ornate halls, archways and quiet rooms filling with rolling sea and clouds. Made with Midjourney (the creator notes V8.2) and set to music the creator wrote.</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1twcn1j/hello_is_what_a_mirror_says/"><img src="https://external-preview.redd.it/Z3hlcHRrazZ4NjVoMWuO9TyC17nT0DubhWdAuHxIJOZqSqOV4XMKgZd3xQOA.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=b90600ab214454f8a054e096f1fcd606bde09edd" alt="Impressionist village painting comes alive with mirrored crowds" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mueducationresearch-1twcn1j">Impressionist village painting comes alive with mirrored crowds</a></b><br><sub>Midjourney · u/mueducationresearch · ♥ 1.1k</sub><br>A 74-second vertical piece rendered like thick impressionist oil paint, moving from lakeside crowds and their reflections to narrow alleys and packed hillside stairs.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1yml5zj/overwhelmed/"><img src="https://external-preview.redd.it/cG81YnpvNDJwejdpMYRGRSFiCP4MdOzqKILrs5DIzQoM1UtoEap5eP9DODPY.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=69e4a7b9a4065143b826383d6418b182a12e69b9" alt="Driver&#x27;s view of overpasses stacking into a vortex" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1yml5zj">Driver&#x27;s view of overpasses stacking into a vortex</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 302</sub><br>A 20-second vertical first-person drive where ramps and overpasses multiply and wrap around the windshield until the city seems to close in.</td><td width="33%" valign="top"><a href="https://www.reddit.com/r/midjourney/comments/1yndh2n/tsu/"><img src="https://external-preview.redd.it/cmJpYXZqcmJvNjhpMTqJ4FYAciGtjKlcaP3SfHJA34kLiRd_m-bnEOcXAZsb.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=05c6fabdb2e08c7ef75e583cbf4baaab3b38ab48" alt="Ringed alien ship charges above a restless ocean" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=sharpdress176-1yndh2n">Ringed alien ship charges above a restless ocean</a></b><br><sub>Midjourney · u/SharpDress176 · ♥ 160</sub><br>A 16-second shot drawn from the creator&#x27;s nightmare about tsunami-launching invaders: a giant ringed craft hovers over the sea, gathers energy and erupts in white light.</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Artedeingenio/status/1953804191677170039"><img src="https://pbs.twimg.com/amplify_video_thumb/1953804044754997248/img/sEYDrPMY8kj99JD3?format=webp&amp;name=small" alt="Sketched city street blooms into painted rush hour" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artedeingenio-170039">Sketched city street blooms into painted rush hour</a></b><br><sub>Midjourney 1 · @Artedeingenio · 🔖 821</sub><br>An aerial crossroads grows from pen-like linework into a saturated painted street with moving cars. Midjourney V1 animated between a sketch as the start frame and a finished version from the Midjourney Editor as the end frame.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1vc2z2s/transcending_the_body/"><img src="https://external-preview.redd.it/amljMGlxcnRvbWdoMZkxrV63gi7Kvi7mt8uPnqfTG2lBJj5o88vBtoeXBZpW.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=2fb20d6352d5473e6456da8a145f2bf6b02ccd24" alt="Floral ribcage and mirror lake in retro surrealism" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1vc2z2s">Floral ribcage and mirror lake in retro surrealism</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.6k</sub><br>A 31-second vertical art piece about leaving the body: women bending over orange blooms, a figure whose torso opens into a ribcage of flowers, then a still mountain lake.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1vd15nn/the_inner_ego/"><img src="https://external-preview.redd.it/a3RlOTZ5d2JldWdoMUzgDPo9FmmIIVRviULFtfYdUnDjvrQZ3fr6IGdcAQTC.png?width=320&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=836e1b9a094944cac5fe1d339a0e60f5e1fdc86b" alt="Cobalt-blue retro dream of pyramids and rituals" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mysticlinear-1vd15nn">Cobalt-blue retro dream of pyramids and rituals</a></b><br><sub>Midjourney · u/MysticLinear · ♥ 1.2k</sub><br>A 34-second vertical string of dream images: a cloth-like pyramid behind a sun-masked child, a face stitched like fabric and white-robed dancers under blue light.</td>
</tr>
</table>

[All 13 in Worlds, 3D and Scenery →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=midjourney-video&c=worlds)

### 🎮 Games and Characters

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/nickfloats/status/1937574619000488339"><img src="https://pbs.twimg.com/amplify_video_thumb/1937574310018711552/img/nb_MC8YKiLTq5ROv?format=webp&amp;name=small" alt="Curly-haired boy conjures fire across video extensions" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nickfloats-488339">Curly-haired boy conjures fire across video extensions</a></b><br><sub>Midjourney · @nickfloats · 🔖 196</sub><br>A 3D-style boy conjures a fireball and carries on through further actions, built by extending a Midjourney video with six prompts in turn. Audio came later from ElevenLabs voice conversion and stock effects.</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 Viral, Comedy and Effects

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Artedeingenio/status/1959222438417306010"><img src="https://pbs.twimg.com/amplify_video_thumb/1959222278173999104/img/I2ecgL55yC2186jn?format=webp&amp;name=small" alt="Toddler strums a doodled electric guitar" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=artedeingenio-306010">Toddler strums a doodled electric guitar</a></b><br><sub>Midjourney · @Artedeingenio · 🔖 253</sub><br>Midjourney blends a child&#x27;s-drawing style code into a realistic toddler shot, so the guitar reads as a doodle. The image and video prompts, sref numbers included, are in the post.</td><td width="33%" valign="top"><p align="center"><a href="https://www.reddit.com/r/midjourney/comments/1qa5ip2/bedroom_restoration/"><img src="https://external-preview.redd.it/cGlob2lsNHRhcmNnMa2E-4NsxqgY6PQg6K1870foDWQ44aAxCwt06Byxx-ka.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=94072ebd818e80dccb09da639635b43164921709" alt="Ruined palace bedroom restores itself over water" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=danielwrbg-1qa5ip2">Ruined palace bedroom restores itself over water</a></b><br><sub>Midjourney · u/danielwrbg · ♥ 833</sub><br>A 17-second vertical restoration time-lapse in which a crumbling vaulted room rebuilds into a gilded bedchamber with a glass floor over glowing water.</td><td width="33%"></td>
</tr>
</table>

<sub>Last updated 2026-12-22.</sub>
