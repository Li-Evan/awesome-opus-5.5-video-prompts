# 百度蒸汽机（MuseSteamer）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/musesteamer.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=musesteamer&lang=zh)

> 只能图生视频：把一张照片做成 5 秒短片；有声版可做 10 秒，还能让画面里的人说中文并对上口型。

| | |
|---|---|
| **最新版本** | 2.1 |
| **发布时间** | — |
| **状态** | 可用 |
| **厂商** | 百度 |
| **哪里能用** | 百度千帆 API、绘想平台 |
| **价格** | 按积分计费；价目页只列了旧版 Air（5 秒 1 元） |
| **单条时长** | 5 秒；有声版 5 或 10 秒 |
| **分辨率** | 720p；2.0 Pro 为 1080p |
| **声音** | 有声版支持台词和环境声 |
| **输入方式** | 图生视频 |

特效模型会忽略文字提示。百度文档里 2.0、2.1 的模型名有出入，调用前以接口文档为准。

## 百度蒸汽机 提示词怎么写

**公式**

```text
[主体描述]，[运动方式]，[轻微或中等]运动，[运镜]，[景别]，[角度]。
有声版：[哪个角色]说：“[台词]”
```

**要这样写**

- 用看得见的特征指代主体，比如“戴黄色帽子的女孩”。
- 写明运动幅度：轻微、中等或强烈运动。
- 镜头用基本说法：拉近、拉远、左右移、跟随，再加景别和角度。
- 台词要短：5 秒约 20 字以内，10 秒约 35 字以内。
- 两人对话时写清各是谁、谁先说。
- 尽量用中文写，500 字以内，效果比英文好。

**别这样写**

- 别要求切镜头或超快推拉。
- 不动的背景少描述，背景动作要比主体弱。
- 有台词的角色别超过两个。

### 写法示例

本站按官方写法写的语法示例，效果因次而异。

**有声版：一个主体、一个动作、运动幅度、运镜，最后一句短台词。**

```text
穿藏青色围裙的花店老板娘，低头给一束向日葵扎上麻绳，轻微运动，镜头缓慢拉近，中景，平视角度。老板娘说：“送人的话，这束最亮。”
```

**无台词版：主体、动作、幅度、运镜。**

```text
戴黄色帽子的小男孩蹲在水坑边，伸手放下一只纸船，纸船慢慢漂远，中等运动，镜头跟随纸船向右移动，近景。
```

[官方提示指南 ↗](https://cloud.baidu.com/doc/qianfan-docs/s/hmes3gwe3) · [MuseSteamer ↗](https://cloud.baidu.com/doc/qianfan-docs/s/rmejr4y27)

## 社区案例（5）

### 🚀 产品发布与广告

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Baidu_Inc/status/1941151611755393210"><img src="https://pbs.twimg.com/amplify_video_thumb/1941050497521078272/img/nhXyWpjGbyZI2h-z?format=webp&amp;name=small" alt="雨夜爱情短片发布蒸汽机" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=baidu_inc-393210&amp;lang=zh">雨夜爱情短片发布蒸汽机</a></b><br><sub>MuseSteamer · @Baidu_Inc · 🔖 222</sub><br>霓虹雨夜的街头，年轻男子在张望，女子在挂满雨珠的窗边喝咖啡，后来撑着透明伞走远，剧情配中文字幕，以片名卡收尾。百度用这支约半分钟的短片发布蒸汽机，称它能从一张图生成带中文对白和音效的视频。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎬 故事与短片

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=4LmP3N3aCWw"><img src="https://i.ytimg.com/vi/4LmP3N3aCWw/maxresdefault.jpg" alt="闯过恐龙和风暴回家" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-4lmp3n3acww&amp;lang=zh">闯过恐龙和风暴回家</a></b><br><sub>MuseSteamer 2.0 · @Chris Yao</sub><br>两分钟科幻短片：男子开车躲过风暴和霸王龙，又在控制台前撞上巨型蜘蛛，直到电脑入侵把怪物打散，他终于回到家人身边。导演姚骐在片尾注明视频模型是百度蒸汽机；他在百度蒸汽机 2.0 发布会上介绍，全片 40 多个镜头出自 120 多段生成素材。</td><td width="33%" valign="top"><a href="https://x.com/Baidu_Inc/status/1958771224072659407"><img src="https://pbs.twimg.com/amplify_video_thumb/1958753154612568064/img/eFqxDDNL_BO0U8Oc?format=webp&amp;name=small" alt="冷色调武侠片里的斗笠剑客" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=baidu_inc-659407&amp;lang=zh">冷色调武侠片里的斗笠剑客</a></b><br><sub>MuseSteamer 2.0 · @Baidu_Inc · 🔖 166</sub><br>戴宽檐斗笠的剑客置身青灰色的冷峻山石间：张臂腾空，地面裂开一道发光缝隙，头生巨角的庞然大物逼近，随后他在碎石飞溅中跃起。百度用它展示图生视频模型蒸汽机 2.0。</td><td width="33%"></td>
</tr>
</table>

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.youtube.com/watch?v=uhRHUBN546w"><img src="https://i.ytimg.com/vi/uhRHUBN546w/maxresdefault.jpg" alt="斗笠侠客对决蓝色牛角巨兽" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yt-uhrhubn546w&amp;lang=zh">斗笠侠客对决蓝色牛角巨兽</a></b><br><sub>MuseSteamer 2.0 · @Baidu Inc.</sub><br>戴斗笠的侠客俯瞰巨大的阵台，在兵马俑般的士兵前压低身形，随后跃起迎战红眼蓝色牛角巨兽，地面裂开透出火光。百度官方频道把它作为蒸汽机 2.0 图生视频案例发布，画面全程带模型水印。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/Baidu_Inc/status/1978505872805658960"><img src="https://pbs.twimg.com/amplify_video_thumb/1978501491293093890/img/SWUcc3o-CRe-UppZ?format=webp&amp;name=small" alt="戴巫师帽的小狗骑扫帚飞过老街" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=baidu_inc-658960&amp;lang=zh">戴巫师帽的小狗骑扫帚飞过老街</a></b><br><sub>MuseSteamer · @Baidu_Inc · 🔖 209</sub><br>戴尖帽披斗篷的小白狗骑着扫帚穿过雾气老街，升上半空，又来了第二只飞天小狗，从行人身边掠过。百度用它说明蒸汽机已能突破原来的 10 秒限制持续续写视频，画面带模型水印。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
