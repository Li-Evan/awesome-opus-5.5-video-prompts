# 可灵（Kling）

[← 全部模型](../../README.zh-CN.md) · [English](../../models/kling.md) · **简体中文** · [在画廊里打开](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kling&lang=zh)

> 快手的视频模型。4.5 Preview 能按文字或首尾帧生成 3–45 秒的有声视频；要多素材参考、改视频或 4K，用 4.0。

| | |
|---|---|
| **最新版本** | 4.5 Preview |
| **发布时间** | 2026-12-14 |
| **状态** | 预览 |
| **厂商** | 快手 |
| **哪里能用** | 可灵网页端、桌面端、CLI、API；4.5 手机端待上线 |
| **价格** | 按积分计费；API $0.066/秒（480p 草稿）、$0.246/秒（1080p） |
| **单条时长** | 3–45 秒（4.0 为 3–30 秒） |
| **分辨率** | 480p 草稿转 1080p；4.0 可到 4K |
| **声音** | 立体声对白、配乐、音效 |
| **输入方式** | 纯文字, 图生视频, 多参考素材, 视频输入与编辑 |

4.5 Preview 还没有多素材参考和中间关键帧；4.0 支持参考素材、改视频、4K 和最多 10 个关键帧。所附指南针对 4.0。API 里仍提供 3.0、3.0 Omni 和 3.0 Turbo（3–15 秒）；动作控制只有 3.0 和 2.6 支持。

## 可灵 提示词怎么写

**公式**

```text
整体：[谁]在[时间、地点]，[光线和材质]，[画面风格]，[镜头基调]。
素材（仅 4.0）：@Image1 是[角色]，保留[长相、服装]；@Video1 只借[动作或运镜]。
0–[X] 秒：[画面]、[动作]、[情绪]。
[X]–[Y] 秒：[运镜、接下来的动作、收尾画面]。
声音：[说话人]（[年龄、语气、语速、情绪]）说："[台词]"。环境声：[声音]。配乐：[内容，或写“不要背景音乐”]。
```

**要这样写**

- 开头一句话写清主体、场景、动作和情绪，再只补会影响结果的细节。
- 想要质感就写具体的光线、材质和构图，别只写“电影感”“高级感”。
- 长片段按时间分段写：每段拍什么、镜头怎么动、最后停在哪。
- 台词用目标语言放进引号，写明说话人的年龄、语气、语速和情绪。
- 用参考素材时（4.0），给 @Image1、@Video1 各指定用途：保留什么、忽略什么。
- 改视频时（4.0）写 Edit @Video1（不是 Reference），再加 Keep everything else unchanged。

**别这样写**

- 别罗列一堆“不要”；一般只需要“不要字幕”“不要背景音乐”。
- 别拿多素材参考或多关键帧的写法用在 4.5 Preview 上，它还不支持。
- 4.0 的多素材参考和关键帧两个入口不能一起用。

### 写法示例

本列表按官方写法写的语法示例，效果因次而异。

**按时间段写动作，台词加引号；适合用 4.5 Preview 生成 12 秒。**

```text
A florist preps the morning orders before dawn, warm desk lamp against a cold blue window, wet stems on a zinc table, realistic live action, close handheld camera.
0–4 s: she trims a bunch of tulips and drops them into a bucket.
4–9 s: the camera drifts to the window as a street sweeper truck passes.
9–12 s: back to her face; she reads a card, smiles a little and says in a low, slow voice: "Happy eightieth, Grandpa."
Audio: scissor snips, water in the bucket, a distant truck. No subtitles, no background music.
```

**4.0 多素材参考写法：先给每个素材分配用途。**

```text
@Image1 是快递员，保留她的脸、黄色头盔和绿色外套。@Image2 是老街场景。
0–3 秒：@Image1 在 @Image2 的单元门口锁好电动车。
3–8 秒：她低头核对包裹，抬头望向三楼亮灯的窗户。
声音：雨打在遮阳棚上，车铃响了一声。不要字幕，不要背景音乐。
```

[官方提示指南 ↗](https://kling.ai/quickstart/kling-4-model-user-guide) · [Kling ↗](https://kling.ai/feature/kling-4-5-preview)

## 社区案例（42）

### 🎬 叙事短片与电影感

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/keshiAIart/status/2134263925999108358"><img src="https://pbs.twimg.com/amplify_video_thumb/2134260352506535936/img/JbhppJi3t-_x2anN.jpg" alt="阳光石院里的水彩风年轻剑士" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=keshiaiart-108358&amp;lang=zh">阳光石院里的水彩风年轻剑士</a></b><br><sub>Kling 4.5 · @keshiAIart · 🔖 572</sub><br>蓝斗篷的年轻剑士在白墙石院里和披甲对手练剑，画面像一本水彩绘本。短片名为《少し成長した日》（成长了一点的那天），用可灵 4.5 Preview 制作。</td><td width="33%" valign="top"><a href="https://x.com/Oyu_Noi/status/2132696028092715264"><img src="https://pbs.twimg.com/amplify_video_thumb/2132694511247839232/img/VlF2tVbCN-61Nu6Z.jpg" alt="少女骑小摩托穿过彩色烟雾" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=oyu_noi-715264&amp;lang=zh">少女骑小摩托穿过彩色烟雾</a></b><br><sub>Kling 4.5 · @Oyu_Noi · 🔖 2.3k</sub><br>戴头盔的少女骑着小摩托冲过翻涌的粉色、青色烟团，手绘质感动起来也没走样。作者让 AI 按故事写出主视觉提示词，用 Midjourney 出图当可灵 4.5 的首帧，配乐用 Suno。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1kBZ7BYEtz/"><img src="https://i1.hdslb.com/bfs/archive/ee570906eff6593cec190aa28e40d259bd78085c.jpg@640w.webp" alt="女医生与害怕遗忘的病人" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1kbz7byetz&amp;lang=zh">女医生与害怕遗忘的病人</a></b><br><sub>Kling 3.0 · @AI-Talk · 🔖 588</sub><br>一部靠表演而不是特效撑起来的短片：戴眼镜的女医生翻看病历，白衣老人站在青色病房里，不愿忘掉某个人。全片用可灵 3.0 生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1X6WF6EEHH/"><img src="https://i2.hdslb.com/bfs/archive/71612b074e65afd5a2dc9ebdfbff631a2a32b4c0.jpg@640w.webp" alt="黏土打工人的荒诞讽刺喜剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1x6wf6eehh&amp;lang=zh">黏土打工人的荒诞讽刺喜剧</a></b><br><sub>Kling 4.0 · @六颗顽石 · 🔖 482</sub><br>黏土风荒诞系列第三集：整排显示器上方挂着内卷标语，拥挤的黏土街头，办公室对射炸得碎屑横飞。用可灵 4.0 抢先版制作。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV12NLH6VEHD/"><img src="https://i1.hdslb.com/bfs/archive/2a4f2d641c24432f749b6150bb279d1bea10ac56.jpg@640w.webp" alt="外星人猎手的访谈与肩头小怪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv12nlh6vehd&amp;lang=zh">外星人猎手的访谈与肩头小怪</a></b><br><sub>Kling 3.0 · @派饭豚 · 🔖 352</sub><br>穿卫衣的年轻人向采访者讲自己追查外星人的经历，其中有个浑身晶体的家伙，凡是见过它们的人都会被抹掉记忆。这是 24 小时黑客松里赶出来的短片，拿了最佳作品奖。</td><td width="33%" valign="top"><a href="https://x.com/studio_oneroom/status/2132072499055837436"><img src="https://pbs.twimg.com/amplify_video_thumb/2132072386019377152/img/ESa6iJwIeQsv5sVH.jpg" alt="动画风西班牙海鲜饭烹饪全程" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_oneroom-837436&amp;lang=zh">动画风西班牙海鲜饭烹饪全程</a></b><br><sub>Kling 4.5 · @studio_oneroom · 🔖 287</sub><br>切红椒、往金黄汤里放青口贝，最后俯拍整锅海鲜饭，暖色手绘动画风。这是可灵 4.5 Preview 抢先体验时的文生视频，用的是作者以前精心写过的提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/anglina0514/status/2132744290006958400"><img src="https://pbs.twimg.com/amplify_video_thumb/2132743509723770880/img/A1AMO0d4SK3BllHR.jpg" alt="少女骑巨型金鱼：长短提示词对比" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=anglina0514-958400&amp;lang=zh">少女骑巨型金鱼：长短提示词对比</a></b><br><sub>Kling 4.5 · @anglina0514 · 🔖 216</sub><br>同一张图生成两条 45 秒的可灵 4.5 动画：少女追着红鱼，最后骑着它闯进大海。一条用了 8000 字提示词，另一条只有一句话，作者让大家猜哪条是哪条。</td><td width="33%" valign="top"><a href="https://x.com/techhalla/status/2131699904825184617"><img src="https://pbs.twimg.com/amplify_video_thumb/2131698407005679616/img/Y4I7dqq8hoIKWQ2D.jpg" alt="粉色黄昏里少年在堤岸钓鱼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=techhalla-184617&amp;lang=zh">粉色黄昏里少年在堤岸钓鱼</a></b><br><sub>Kling 4.5 · @techhalla · 🔖 113</sub><br>粉色天空下少年在堤边垂钓，海鸥成群扑向桥墩，最后钓上一条大鱼，带着胶片颗粒感。作者拿到可灵 4.5 Preview 抢先体验，称单次最长 45 秒，可先出 480p 草稿再出 1080p。</td><td width="33%" valign="top"><a href="https://x.com/hiromi_sound/status/2132474192562094302"><img src="https://pbs.twimg.com/amplify_video_thumb/2132474139122503680/img/sBtoYxo7wc4J7rxh.jpg" alt="暖光走廊里夸张透视的狂奔少女" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=hiromi_sound-094302&amp;lang=zh">暖光走廊里夸张透视的狂奔少女</a></b><br><sub>Kling 4.5 · @hiromi_sound · 🔖 97</sub><br>少女在红色闹钟旁从床上惊跳起来，沿木地板走廊狂奔、冲上楼梯，身后拖出长长的速度痕迹，还穿插了鞋柜里红拖鞋的特写。作者只给一张图，提示词原本按 45 秒写，误设成 30 秒，可灵 4.5 照样把故事讲完整了。</td>
</tr>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=eattheethos-142508&amp;lang=zh">红衣女子推门穿越一个个世界</a></b><br><sub>Kling 4.5 · @eattheethos · 🔖 94</sub><br>穿红大衣的女子在森林里扑向一扇白门，又沿雨夜街道奔向黄门，最后停在车站的列车前。可灵 4.5 Preview 纯文生视频、没有首帧，提示词贴在帖子下方。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/CuriousRefuge/status/1996316130227667443"><img src="https://pbs.twimg.com/amplify_video_thumb/1996311798631579648/img/TByLJ3LLJL0bObmN.jpg" alt="四组同题测试 Kling 与 Veo" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=curiousrefuge-667443&amp;lang=zh">四组同题测试 Kling 与 Veo</a></b><br><sub>Kling 2.6 · @CuriousRefuge · 🔖 237</sub><br>Kling 2.6 和 Veo 3.1 用同样的参考图拍四个场景：林中骑马、拉面馆、水手的一句台词、小狗盯饼干。帖子附全部提示词，作者认为除特写外 Kling 更胜一筹。</td><td width="33%" valign="top"><a href="https://x.com/yzr_koba/status/2132611600582611400"><img src="https://pbs.twimg.com/amplify_video_thumb/2132588204876611584/img/zpwh1c7Vqukm1TEt.jpg" alt="橙发少女在高楼间急速坠落" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=yzr_koba-611400&amp;lang=zh">橙发少女在高楼间急速坠落</a></b><br><sub>Kling 4.5 · @yzr_koba · 🔖 86</sub><br>橙发少女从车流和玻璃高楼间俯冲而下，之后切到暖光里一位女性的脸部特写。可灵 4.5 一次生成 30 秒并自带配乐，作者觉得它比别家更敢发挥。</td>
</tr>
</table>

[叙事短片与电影感 全部 13 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kling&c=story&lang=zh)

### ⚡ 动作与特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1HvmfzgEbs/"><img src="https://i2.hdslb.com/bfs/archive/0c69171ddd24358717239196dad9bfc428e24f12.jpg@640w.webp" alt="大圣斗二郎神的法天象地大战" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1hvmfzgebs&amp;lang=zh">大圣斗二郎神的法天象地大战</a></b><br><sub>Kling 4.5 · @SiJiaFilm · 🔖 8.5k</sub><br>用可灵 4.5 做的近四分钟大战，孙悟空和二郎神从瀑布打到深水与雷云。作者称视频生成花了约 1500 元，Suno 配乐自己改过，手绘分镜草图给模型参考，再让 GPT 润色逐镜提示词；45 版完整提示词在评论区给了网盘链接。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1sWmRzwEJK/"><img src="https://i0.hdslb.com/bfs/archive/3771af2dbbb68d5f606ff7af368457403d45816d.jpg@640w.webp" alt="二维手绘大圣硬撼五指山" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1swmrzwejk&amp;lang=zh">二维手绘大圣硬撼五指山</a></b><br><sub>Kling 4.5 · @慌Oo · 🔖 5.1k</sub><br>约一分钟的手绘风动画（可灵 4.5）：悟空从五指山下挣出，和活过来的大山肉搏。作者公开了画风提示词，强调有限帧节奏、平涂色块和断续墨线，拒绝三维游戏质感。</td><td width="33%" valign="top"><a href="https://x.com/neco1751662/status/2131552111158518271"><img src="https://pbs.twimg.com/amplify_video_thumb/2131546107390099456/img/ULJV5UUoLQIAcud3.jpg" alt="雨夜持剑少女大战水之金鱼" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=neco1751662-518271&amp;lang=zh">雨夜持剑少女大战水之金鱼</a></b><br><sub>Kling 4.5 · @neco1751662 · 🔖 65</sub><br>雨夜屋顶上，持剑少女和一条水做的金鱼缠斗，水珠在子弹时间般的慢镜里凝住。可灵 4.5 Preview 1080p 生成，作者感叹这些质感和演出自己根本写不进提示词。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/adilinthewild/status/2132317680632009024"><img src="https://pbs.twimg.com/amplify_video_thumb/2132317187860013057/img/76cX8EnMcNP6u9qc.jpg" alt="捕兽夹头怪人大战骷髅脸巨熊" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=adilinthewild-009024&amp;lang=zh">捕兽夹头怪人大战骷髅脸巨熊</a></b><br><sub>Kling 4.5 · @adilinthewild · 🔖 14.9k</sub><br>头是生锈捕兽夹、甩着铁链的怪人大战骷髅脸巨熊，下方同步展示漫画分格。作者称 GPT-6.3 Astra 先画分格，再用 Higgsfield 上的可灵 4.5 Preview 做成动画，不传任何素材，6 分钟完成。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1HpUVz1EDB/"><img src="https://i2.hdslb.com/bfs/archive/0a21713b10c96b1d97f51e17063d14bd0f7a7998.jpg@640w.webp" alt="铁骑与箭雨的风格化古战场" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1hpuvz1edb&amp;lang=zh">铁骑与箭雨的风格化古战场</a></b><br><sub>Kling 4.5 · @红豆稀饭中 · 🔖 4k</sub><br>约两分钟的古战场动画，用可灵 4.5 预览版六小时左右做完：灰调厚涂风里的铁骑冲锋、箭雨和红甲军阵。配乐交给 GPT-6.3 Astra，没有多参考功能，就用故事板或拼图顶上。</td><td width="33%" valign="top"><a href="https://x.com/mdmadeit/status/2132631621824028955"><img src="https://pbs.twimg.com/amplify_video_thumb/2132630573508173824/img/1CGyF8rAyj8uMFM_.jpg" alt="穿荧光绿外套的人在楼间下坠" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=mdmadeit-028955&amp;lang=zh">穿荧光绿外套的人在楼间下坠</a></b><br><sub>Kling 4.5 · @mdmadeit · 🔖 2.3k</sub><br>穿荧光绿外套的人在发绿的雾气里从老楼之间纵身下坠，镜头从背后一路追拍。作者只给了一张图和一段提示词，用可灵 4.5 生成。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/nbykos/status/2133124256255107555"><img src="https://pbs.twimg.com/amplify_video_thumb/2133124022623961088/img/Ib2BbBlUkVszvdpI.jpg" alt="淡彩速写风小魔女挥杖施法" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nbykos-107555&amp;lang=zh">淡彩速写风小魔女挥杖施法</a></b><br><sub>Kling 4.5 · @nbykos · 🔖 1.8k</sub><br>戴尖顶帽的金发小魔女挥动长法杖，在米色纸面上卷起一圈圈粉色魔法气流，竖屏构图。作者只注明用可灵 4.5 Preview 制作。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/axultan/status/2132538020817711615"><img src="https://pbs.twimg.com/amplify_video_thumb/2132537932045291520/img/LR0jRJjb0T1qEZNq.jpg" alt="水与光两位法师的夜城对决" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=axultan-711615&amp;lang=zh">水与光两位法师的夜城对决</a></b><br><sub>Kling 4.5 · @axultan · 🔖 1.2k</sub><br>钟楼广场的夜色路灯下，白发法师与对手用水流和金光对轰，下方同步展示生成它的漫画分格。给 Agent 的要求只有一句话（帖里有原文）：先画漫画打斗，再用可灵动起来。</td><td width="33%" valign="top"><a href="https://x.com/aimikoda/status/2134814173767053678"><img src="https://pbs.twimg.com/amplify_video_thumb/2134812526705537024/img/asOOaCj0MvJgp5s-.jpg" alt="红发少女展翼迎战巨型虫怪" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=aimikoda-053678&amp;lang=zh">红发少女展翼迎战巨型虫怪</a></b><br><sub>Kling 4.5 · @aimikoda · 🔖 645</sub><br>红发少女在夜晚街头对上发光的黑色巨虫，周旋之后背后展开白色翅膀反击。作者分享怎么避免参考拼图串进可灵 4.5 的画面，附上拼图和部分分格描述，四次打样里成功三次。</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="https://x.com/dogukanbuilds/status/2134298961380839746"><img src="https://pbs.twimg.com/amplify_video_thumb/2134234532844875778/img/rAy9Jv7Rx_iDI4xG.jpg" alt="72 格漫画分镜打出红披风决斗" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=dogukanbuilds-839746&amp;lang=zh">72 格漫画分镜打出红披风决斗</a></b><br><sub>Kling 4.5 · @dogukanbuilds · 🔖 591</sub><br>从月下屋顶打到夕阳下的决战，红披风角色对决白眼黑影反派，下方 72 格分镜随进度点亮。作者让 Astra 拆出情节节点，用 fal 上的 GPT Image 2.6 花约 0.8 美元画完分镜，再拼成两张图当可灵 4.5 的首尾帧。</td><td width="33%" valign="top"><a href="https://x.com/suji_pop/status/2132848965733544116"><img src="https://pbs.twimg.com/amplify_video_thumb/2132848592272621568/img/pILJITwVTosqkOBf.jpg" alt="修掉动漫打斗里的中间帧变形" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=suji_pop-544116&amp;lang=zh">修掉动漫打斗里的中间帧变形</a></b><br><sub>Kling 4.5 · @suji_pop · 🔖 582</sub><br>粉发少女踩着荧光鞋在废墟里冲撞翻飞，几版画面依次标出哪里崩了、改了什么。作者让 GPT-6.3 Astra 分析 Higgsfield 可灵 4.5 的成片，重写分镜指令，减少大动作时糊掉的中间帧。</td><td width="33%" valign="top"><a href="https://x.com/muku_sns/status/2133038768693338507"><img src="https://pbs.twimg.com/amplify_video_thumb/2133038704881246208/img/Yc8cUaiFrZsf9ugd.jpg" alt="12 格分镜生成手绘篮球对决" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=muku_sns-338507&amp;lang=zh">12 格分镜生成手绘篮球对决</a></b><br><sub>Kling 4.5 · @muku_sns · 🔖 289</sub><br>黑发球员双眼发光，在高个防守者面前强行突破，手绘运动番的质感很足。角色和 12 格分镜用 Midjourney 逐格出图，角色表用 Nano Banana 3，最后可灵 4.5 一次生成 30 秒。</td>
</tr>
</table>

[动作与特效 全部 18 条 →](https://li-evan.github.io/awesome-opus-5.5-video-prompts/?m=kling&c=action&lang=zh)

### 🎤 口播、UGC 与 Vlog

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv16zga65ehk&amp;lang=zh">同一句台词，演出多种不同情绪</a></b><br><sub>Kling 3.0 · @皇家绅士KATE-KING · 🔖 1.7k</sub><br>同一位女子把同一句台词说了九遍，每遍换一种情绪，比如不耐烦、压着火、冷淡疏远，画面下方附上分时间段写的完整提示词。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🧠 科普与讲解

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1djz9bwejw&amp;lang=zh">可灵与 Seedance 同题对比</a></b><br><sub>Kling 3.0 · @赛博聊AI · 🔖 3.7k</sub><br>竖屏上下对比：屏幕上方打出提示词，下面分别是可灵 3.0 和 Seedance 2.0 的结果，题材有宫廷帝王、烈焰神猴和持枪西装男。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV15BXHBHEU9/"><img src="https://i2.hdslb.com/bfs/archive/a4f93499cc201441fa58c507f40ba4d31dea59a5.jpg@640w.webp" alt="泳圈浣熊示范可灵3.0六个技巧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv15bxhbheu9&amp;lang=zh">泳圈浣熊示范可灵3.0六个技巧</a></b><br><sub>Kling 3.0 · @AI导演Henry · 🔖 2k</sub><br>用一只戴草帽墨镜、躺在泳圈里喝果汁的浣熊当例子，讲用可灵 3.0 做视频的六条实战心得。</td><td width="33%" valign="top"><p align="center"><a href="https://x.com/nijokestu/status/2133577962238726408"><img src="https://pbs.twimg.com/amplify_video_thumb/2133577165253849088/img/dIyDTpdtGraFHnXs.jpg" alt="把分镜和设定拼成首帧的图解" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=nijokestu-726408&amp;lang=zh">把分镜和设定拼成首帧的图解</a></b><br><sub>Kling 4.5 · @nijokestu · 🔖 32</sub><br>竖屏图解：把分镜格和角色道具设定拼成一张横图，当作可灵 4.5 Preview 的首帧，再逐格对照生成出的片段。</td>
</tr>
<tr>
<td width="33%" valign="top"><p align="center"><a href="https://x.com/FellMentKE/status/2133581730405908549"><img src="https://pbs.twimg.com/amplify_video_thumb/2133581697128206336/img/jyzqxbI4mWB7szQ5.jpg" alt="把参考拼板当首帧喂给可灵" width="52%"></a></p><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=fellmentke-908549&amp;lang=zh">把参考拼板当首帧喂给可灵</a></b><br><sub>Kling 4.5 · @FellMentKE · 🔖 4</sub><br>带字幕的小教程外加成品动画：一张图左边放角色和表情、右边放场景环境，整张图作为首帧交给可灵 4.5 Preview。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🎵 MV 与歌词动画

<table>
<tr>
<td width="33%" valign="top"><a href="https://x.com/miilesus/status/2131785424183996543"><img src="https://pbs.twimg.com/amplify_video_thumb/2131785195787358208/img/qyAre_sS_02I7E4-.jpg" alt="白衣歌手在日落海滩边走边唱" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=miilesus-996543&amp;lang=zh">白衣歌手在日落海滩边走边唱</a></b><br><sub>Kling 4.5 · @miilesus · 🔖 293</sub><br>MV 从暖光里唱歌的女子特写，切到她身穿飘逸白裙走在海边、远处浪里摆着一架钢琴。图来自 Midjourney V9，提示词由 GPT Astra 写，再用可灵 4.5 Preview 生成对口型的视频。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🌍 世界观、3D 与风景

<table>
<tr>
<td width="33%" valign="top"><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=ozansihay-009126&amp;lang=zh">用土耳其湿拓画拍国家宣传片</a></b><br><sub>Kling 4.5 · @ozansihay · 🔖 2.1k</sub><br>用土耳其传统湿拓画（ebru）拍国家宣传片：少女塔浮在流动的蓝色颜料上，梳子划过红色墨点，最后化成一朵郁金香。30 秒画面只用一段提示词让可灵 4.5 生成，旁白用 ElevenLabs。</td><td width="33%" valign="top"><a href="https://x.com/studio_yebisu/status/2133494409102831873"><img src="https://pbs.twimg.com/amplify_video_thumb/2133484563410382848/img/qWph5jva3uvDvSGr.jpg" alt="红色飞机一路飞向太空的无缝循环" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=studio_yebisu-831873&amp;lang=zh">红色飞机一路飞向太空的无缝循环</a></b><br><sub>Kling 4.5 · @studio_yebisu · 🔖 397</sub><br>78 秒无缝循环：一架红色小飞机穿过水晶般的通道和光环，一路飞到地球轨道。作者说只拼接了 3 条可灵 4.5 Preview 长镜头，特意多做场景切换来考验模型，环境音也卡得很准。</td><td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1PARxBUENH/"><img src="https://i0.hdslb.com/bfs/archive/a60b676ef6b0abdc7ee54338d43e04b669902836.jpg@640w.webp" alt="雨窗侧脸、风暴灯塔与雷电之城" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1parxbuenh&amp;lang=zh">雨窗侧脸、风暴灯塔与雷电之城</a></b><br><sub>Kling · @何止维 · 🔖 2.7k</sub><br>几组细节很满的可灵画面：雨夜车窗旁的女子侧脸、被巨浪拍打的灯塔、城市上空密布的闪电，每个画面都附中英文提示词。</td>
</tr>
</table>

### 😂 爆款、搞笑与创意特效

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.bilibili.com/video/BV1u6m2zEENG/"><img src="https://i2.hdslb.com/bfs/archive/94ad19cfb814ea8be3588f34b840d82e32215120.jpg@640w.webp" alt="图书馆抽筋引发的夸张手绘喜剧" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=bili-bv1u6m2zeeng&amp;lang=zh">图书馆抽筋引发的夸张手绘喜剧</a></b><br><sub>Kling 4.5 · @慌Oo · 🔖 1.3k</sub><br>约一分钟的复古赛璐璐喜剧：男生在安静的图书馆里小腿抽筋，身体压扁、拉长、怼到镜头前，却死死捂住嘴。附可灵 4.5 提示词，作者称是没反复抽卡、一次直出的 480p 样片。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

### 🔁 改编与视频编辑

<table>
<tr>
<td width="33%" valign="top"><a href="https://www.reddit.com/r/VEO3/comments/1qcoif5/i_made_photorealistic_video_with_veo_then_applied/"><img src="https://external-preview.redd.it/cWt4ank1cGhxYmRnMapXfxSDqBbAOzPPSmuEO1SNF9j8osYo0HA7EPKOJ2yI.png?width=640&amp;crop=smart&amp;format=pjpg&amp;auto=webp&amp;s=ccf6aabf98b9936802508cbc97090b449cf8b62f" alt="写实镜头重绘成漫画风剧情" width="100%"></a><br><b><a href="https://li-evan.github.io/awesome-opus-5.5-video-prompts/?p=buildbacknever-1qcoif5&amp;lang=zh">写实镜头重绘成漫画风剧情</a></b><br><sub>Kling · u/BuildBackNever · ♥ 58</sub><br>办公室和加油站旁的男人特写，像会动的手绘漫画。作者先用 Veo 生成写实画面，再用 Kling 的运动控制套上插画风格。</td><td width="33%"></td><td width="33%"></td>
</tr>
</table>

<sub>最后更新于 2026-12-22。</sub>
