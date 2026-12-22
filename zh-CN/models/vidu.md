# Vidu（Vidu）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/vidu.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=vidu&lang=zh)

> 生数科技的模型。Q4 Preview 用最多 15 张参考图和 3 段参考音色，生成 3–16 秒有声视频，最高 4K。

| | |
|---|---|
| **最新版本** | Q4 Preview |
| **发布时间** | 2026-10-07 |
| **状态** | 预览 |
| **厂商** | 生数科技 |
| **哪里能用** | vidu.com / vidu.cn 和开放平台 API |
| **价格** | Q4 API $0.045/秒（540p）、$0.08（720p/1080p）、$0.32（4K） |
| **单条时长** | 3–16 秒 |
| **分辨率** | 540p 到 4K |
| **声音** | 对白、音效，最多 3 段参考音色 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

提示词指南由阿里云百炼发布，不是专为 Q4 写的。Q4 文生视频只见于 API 文档，产品页没列。开放权重的 Vidu S3（2026-12）是另一类实时数字人、实时改画面模型，许可不覆盖美国、欧盟、英国和韩国。

## Vidu 提示词怎么写

**公式**

```text
[主体]在[场景]里[做什么]，[环境]，[艺术风格或媒介]。
镜头：[推/拉/固定/航拍]，[景别]，[角度]。动态：[大动态/中等动态/小动态]。
参考生视频：[@reference_image_1] 用 [reference_audio_1] 的声音说："[台词]"。
```

**要这样写**

- 按“主体/场景、场景描述、环境描述、艺术风格”来写。
- 用“大动态”“中等动态”“小动态”控制运动幅度。
- 运镜和景别直接写：推、拉、固定、航拍、特写、低角度。
- 要控制运动方向就写大小变化，如公交车越来越大、身后的树越来越小。
- 关键风格换个说法，在开头和结尾各提一次。
- 参考生视频用标签指代素材：[@reference_image_1]、[reference_audio_1]。

**别这样写**

- 主体别太多、太散。
- 别用含糊的词和过于文艺的长句。
- 写实视频别套导演风格，这类词只适合动漫文生视频。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**按公式写，末尾用“小动态”控制幅度。**

```text
一位老钟表匠在堆满齿轮的小铺里给铜钟上发条，窗外下着雨，暖色写实胶片风格。镜头缓缓推近到他的手指，小动态。
```

**参考生视频写法：用标签指定人物和音色。**

```text
In a sunlit kitchen, [@reference_image_1] pours tea for [@reference_image_2], then uses [reference_audio_1] to say: "Sit down, it's still hot." Static medium shot, warm film look, small motion.
```

[官方提示指南 ↗](https://help.aliyun.com/zh/model-studio/vidu-video-generation-prompt-guide) · [Vidu ↗](https://www.vidu.com/vidu-q4)

## 社区案例（8）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Z2g56YELp/"><img src="https://i1.hdslb.com/bfs/archive/5b4cec525b265e0c311bcf377dd5e35bb2cb78ec.jpg@640w.webp" alt="地铁、敞篷车与华尔兹：五种运镜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1z2g56yelp&amp;lang=zh">地铁、敞篷车与华尔兹：五种运镜</a></b><br><sub>Vidu · @Vidu-AI · 🔖 4k</sub><br>一节 Vidu 运镜提示词课：从镜头跟着奔跑女子同速横移，到固定机位拍出舞者的拖影，五种动静关系逐一演示，画面上直接写出提示词。</td><td width="33%" valign="top"><a href="https://x.com/TomLikesRobots/status/2109770987319472311"><img src="https://pbs.twimg.com/amplify_video_thumb/2109769808153579520/img/laC2s9IygauX2DRw.jpg" alt="巨型步行机脚下的孩子和白色小兽" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=tomlikesrobots-472311&amp;lang=zh">巨型步行机脚下的孩子和白色小兽</a></b><br><sub>Vidu Q4 · @TomLikesRobots · 🔖 16</sub><br>Vidu Q4 的上手测试：男孩和小女孩带着圆滚滚的白色小兽，走过雾蒙蒙的废土，头顶是生锈的巨型步行机。作者想要跳切却打错了一个词，对动画质量仍然很满意。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1s8L165ETs/"><img src="https://i0.hdslb.com/bfs/archive/a0a7d5427eeeb07e5f8f8aae36a71b6368388ec5.jpg@640w.webp" alt="首尾帧做变焦、甩镜和升降拉远" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1s8l165ets&amp;lang=zh">首尾帧做变焦、甩镜和升降拉远</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.1k</sub><br>用 Vidu 首尾帧示范三种经典运镜：扭曲空间的希区柯克变焦、衔接两处场景的甩镜、把人物留在原处的升降拉远。画面有粉色汽车旅馆、白色海崖等。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV14SjR6LEXq/"><img src="https://i1.hdslb.com/bfs/archive/c5553eeff14a373143baa18df584d8cbf93f0f05.jpg@640w.webp" alt="黑色电影到青橙调的色彩配方" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv14sjr6lexq&amp;lang=zh">黑色电影到青橙调的色彩配方</a></b><br><sub>Vidu · @Vidu-AI · 🔖 972</sub><br>Vidu 的调色小课：黑色电影、洋红配青的霓虹、青橙对比、复古暖调四种风格，用示例镜头搭配关键词清单来讲。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Framer_X/status/2030279570759565503"><img src="https://pbs.twimg.com/amplify_video_thumb/2030264181828816896/img/Uj-VP9t7riACik5J.jpg" alt="血色天空下的红披风战士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=framer_x-565503&amp;lang=zh">血色天空下的红披风战士</a></b><br><sub>Vidu Q3 · @Framer_X · 🔖 84</sub><br>暗黑动画风的镜头：怒目战士、分叉闪电和赤红荒原。同一张输入图和同一条提示词，上半屏是 Vidu Q3，下半屏是 Sora 2。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1Dit36sETc/"><img src="https://i0.hdslb.com/bfs/archive/a5de272b5a60d498dcb695f4042111acb1bb218b.jpg@640w.webp" alt="中式色卡：雪宫、荷叶与蓝夜" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1dit36setc&amp;lang=zh">中式色卡：雪宫、荷叶与蓝夜</a></b><br><sub>Vidu · @Vidu-AI · 🔖 1.7k</sub><br>把九组传统中式配色各拍成一个 Vidu 镜头：宫墙落雪、仰拍荷叶、大漠驼队、雪夜宫城等，画面上附提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎮 游戏与角色

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Korgamiai/status/2130327419005411729"><img src="https://pbs.twimg.com/amplify_video_thumb/2130326120276938752/img/LGhi2mW-Yruyavo9.jpg" alt="银发动画枪手举枪对镜头" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=korgamiai-411729&amp;lang=zh">银发动画枪手举枪对镜头</a></b><br><sub>Vidu Q4 · @Korgamiai · 🔖 9</sub><br>头戴骷髅面具的银发角色举枪对准镜头，用来对比 Vidu Q4 Preview 的 2K 与 720p。提示词在置顶评论里，作者也坦言那一枪没打出来。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV12Qnm6vEHi/"><img src="https://i2.hdslb.com/bfs/archive/c7b4779a98fc561ec03bfc3b22570e9e752a08fb.jpg@640w.webp" alt="给现成镜头加上光影雾风雨" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv12qnm6vehi&amp;lang=zh">给现成镜头加上光影雾风雨</a></b><br><sub>Vidu Q4 · @Vidu-AI · 🔖 1.6k</sub><br>用 Vidu Q4 给现成镜头做五组前后对比，每组只添一种氛围：阳台洒上夕阳、宫墙拉出长影、帆船陷进浓雾、原野起风、窗上落雨，画面上附修改指令。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
