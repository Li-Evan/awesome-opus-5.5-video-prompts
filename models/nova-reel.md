# Amazon Nova Reel

[← All models](../README.md) · **English** · [简体中文](../zh-CN/models/nova-reel.md) · [Open in the gallery](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=nova-reel)

> AWS ended Nova Reel on 30 September 2026, and requests to it now fail.

| | |
|---|---|
| **Latest** | 1.1 |
| **Released** | 2025-04-07 |
| **Status** | Retired |
| **By** | Amazon |
| **Where to use** | Shut down |
| **Pricing** | Not sold |
| **Clip length** | — |
| **Resolution** | — |
| **Sound** | — |
| **Inputs** | Text only, Image to video |

AWS's advice still helps with many models: write a caption rather than a command, and avoid “no” and “not”.

[Official guide ↗](https://docs.aws.amazon.com/nova/latest/userguide/prompting-video-generation.html) · [Amazon Nova Reel ↗](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-reel.html)

## Copy-ready prompts from official sources

### Seashell in the surf with a zoom-in

Nova Reel wants a caption, not a command: subject and motion, then the camera move at the end.

```text
Closeup of a large seashell in the sand, gentle waves flow around the shell. Camera zoom in.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/01_text_to_video_generation.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Camera move only, on a source image

With an input image describing the scene, two words of camera motion can be the whole prompt.

```text
Dolly forward.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### First-person walk through a snowy forest

Part one of a chained video: viewpoint, weather, light and a steady dolly forward.

```text
First person view walking through light snowfall in a forest, sunlight through trees, dolly forward, cinematic
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/03_chaining_video_generations.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Continuation into a clearing with heavier snow

The second clip starts from the last frame and repeats the core elements ('continuing dolly forward').

```text
First person view entering a clearing with heavy snowfall, sun creating diamond-like sparkles, continuing dolly forward, cinematic
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/video-generation/notebook/03_chaining_video_generations.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Palm-print tees rippling on a beach clothesline

A product lifestyle shot written as a scene: fabric motion first, then foreground, background and light.

```text
fabric shirts ripple in the strong breeze, white collared t-shirts with black palm tree graphics in their centers hang rippling on a clothes line between two real palm trees. Lush greenery in the foreground opens to a beautiful beach and waves in the background. Soft sunlight.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/01-text-to-video.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Static shot of a printed tee on the beach

'static camera:' up front plus tiny subject motion keeps an image-to-video product shot stable.

```text
static camera: waves roll in, sandy beach, a man wearing a tshirt with a palm tree graphic on it. The man shifts his body subtley
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/02-image-to-video.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Tropical island tour in three linked shots

One prompt for Nova Reel 1.1 automated multi-shot: 'Start with', 'Transition to', 'End with'.

```text
A cinematic video that showcases the beauty and calm of a tropical island. Start with a closeup of a shell in the sand near the surf. Transition to handheld shot (shakey) of a simple, welcoming hut at the edge of a jungle of palm trees bordering the sand, slowy approaching the hut's dark entrance. End with a drone shot of the beautiful isolated tropical island the hut is on.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Slow-motion macro of a finished T-shirt print

One storyboard shot: shot type first, then a light change that reveals texture.

```text
Slow motion macro shot of a finished white t-shirt with the palm tree graphic being illuminated by changing light, showing the texture and print quality in detail.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/workshop-sample/NovaReel/03-video-storyboarding.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Glowing red balloon in an empty subway tunnel

Camera move first, one glowing subject and its light effect, then a short quality tag.

```text
Track right shot of single red balloon floating through empty subway tunnel. Balloon glows from within, casting soft red light on concrete walls. Cinematic 4k, moody lighting
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/sample-apps/01-aws-summit-seoul-2025-comicai-studio/tooncraft/02_image_to_video_expansion.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Orbit around premium headphones

Orbit plus dramatic side light to show product edges and material quality.

```text
Orbit shot of premium over-ear headphones on a reflective surface. Dramatic side lighting accentuates the curves and edges, casting subtle shadows that highlight the product’s premium build quality.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/sample-apps/01-aws-summit-seoul-2025-comicai-studio/tooncraft/02_image_to_video_expansion.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Slow-motion urban dust explosion

A VFX plate in three lines: the event, how it fills the frame, then a quality tag.

```text
Slow motion massive dust explosion in an urban setting.
                   Dust and debris erupt up to the sky occuping the full image.
                   Cinematic, 4K.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

### Cockpit view jumping into hyperspace

First-person sci-fi told beat by beat: stars stretch, panels frame the view, the blue glow builds.

```text
First-person view inside a spacecraft cockpit entering hyperspace.
                   Stars visible through windshield begin stretching into blue-white streaks, creating a radial tunnel effect.
                   Control panels with blinking lights frame the view.
                   The cockpit illuminates with cool blue glow as the hyperjump intensifies.
                   Capture the sensation of incredible speed from the safety of the pilot's seat.
```

<sub>[AWS Nova Reel samples](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/multimodal-generation/repeatable-patterns/02-video-replication/01_video_replication_basic.ipynb) · [MIT-0](https://github.com/aws-samples/amazon-ai-samples/blob/3acdd39b3af4b469755e15e8514bd722e6feee77/LICENSE) · © Amazon.com, Inc. or its affiliates (MIT-0). Prompts copied unchanged from samples at the last commit before the folder was removed with Nova Reel's deprecation; Chinese translations added.</sub>

<sub>Last updated 2026-12-22.</sub>
