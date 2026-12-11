# 《今晚玻璃还在，但信任碎了》竖屏分镜提示词集

依据作品线上版（https://lee-yu-lo.github.io/tonight-the-glass-holds-opt/）的平面叙事与美术效果整理。
用途：沉浸式历史事件与艺术博物馆舞美的**分镜关键帧**（静帧生成）与**动态分镜**（图生视频 / 首尾帧）。

---

## 0. 使用说明

**拼接方式**：`通用前缀` + `本镜提示词` + `光态追加词`（如需要）+ `通用负面词`。中文提示词用于中文模型，英文版用于只认英文的模型，两者内容一一对应，不要混用。

**三条使用规则（直接决定成片质感）**

1. **画面里不生成本该后期加的东西。** HUD（信任值、5.4 cm 刻度）、微光圆点、字幕、进度保存提示，一律在剪辑 / 合成阶段叠加。生成模型写不对字，会直接触发"错误文字"这一禁用项。
2. **名画与档案影像用原图垫图，不靠文字描述。** 《蒙娜丽莎》用卢浮宫 C2RMF 公有领域扫描件作为参考图或首帧；闪回用第 11 节列出的原件垫图。只靠提示词，模型必然给出"泛化蒙娜丽莎"。
3. **文字、标识一律写成"不可读"。** 警示牌、胸牌、工牌、登记本保留其形，但在提示词里声明无可读字符，避免模型编造文字。

**画幅**：主画幅 9:16（1080×1920）。只有第 1 镜的开场俯视和第 6 镜的环绕全景可另出 16:9 母版，竖屏版由其重构图裁切，不要直接裁两边。

---

## 1. 全局设定

### 1.1 色板（取自作品源码）

| 角色 | 色值 | 在画面里的位置 |
|---|---|---|
| 夜底 | `#07080a` | 未被灯照到的空间、暗角 |
| 暗金 | `#c9a25e` / 暗金 `#8a7140` | 画框、门框倒角、字幕与圆点 |
| 暖光 | `#e0b877` | 2700K 射灯下的墙面与肤色 |
| 冷光 | `#8bb2d2` | 5600K 监控屏与冷白灯 |
| 玻璃青 | `rgba(176,206,232,.10)` | 防弹玻璃的多层反光 |
| 墨绿 | 深绿展墙 | 主墙面，是暗金的底色 |
| 裂纹红 | `#b4523f` | 信任出现裂纹时唯一允许的暖红 |

### 1.2 六层纵深（每个镜头都按这个顺序写）

后墙 → 空间光（射灯光锥、灯带）→ 介质（画框、玻璃罩、家具）→ 蒙纱（玻璃反光叠在画心之上）→ 浮尘（光锥里的颗粒）→ 镜头暗角。

### 1.3 通用前缀 · 中文

> 第一人称夜间视角，闭馆后的卢浮宫德农馆展厅，竖构图 9:16。低照度，暗金与墨绿主调，冷灰蓝阴影，玻璃泛青。真实石材地面有磨损与鞋印，深绿展墙有轻微不均，金色画框有旧痕，射灯形成斜向光锥，防弹玻璃多层反光，空气中有浮尘，画面四周有镜头暗角。手持轻微呼吸感，水平视角，不夸张运镜。纪实摄影质感，高感光颗粒，35mm 镜头。画面内不出现任何可读文字。

### 1.3 通用前缀 · 英文

> First-person night view inside the Salle des États of the Louvre after closing hours, vertical 9:16 composition. Very low light, dark gold and deep green palette, cold grey-blue shadows, cyan-tinted glass. Real stone floor with wear and footprints, deep green exhibition walls with slight unevenness, aged gilt frames, slanted spotlights forming visible cones, multiple reflections on the bulletproof glass, floating dust, lens vignette. Subtle handheld breathing, eye level, no showy camera moves. Documentary photography look, high-ISO grain, 35mm lens. No readable text anywhere in frame.

### 1.4 通用负面词 · 中文

> 通用模型素材感，塑料光滑的 CG 渲染，泛化的卢浮宫，失真的《蒙娜丽莎》复制品，网红滤镜，奇幻化打光，霓虹色，过度粒子特效，夸张运镜，鱼眼，真实人物肖像，可辨识的名人脸，品牌 logo，水印，签名，任何可读文字，血条，分数，游戏 UI，卡通，插画，过度饱和，过曝，白天。

### 1.4 通用负面词 · 英文

> generic stock imagery, smooth plastic CG render, generic Louvre interior, distorted Mona Lisa replica, influencer filter, fantasy lighting, neon colors, excessive particles, showy camera move, fisheye, portrait of a real person, recognizable celebrity face, brand logo, watermark, signature, any readable text, health bar, score, game UI, cartoon, illustration, oversaturated, overexposed, daytime.

### 1.5 三种光 · 追加词

| 光态 | 中文追加 | 英文追加 |
|---|---|---|
| 暖光 | 当前为暖光状态：2700K 钨丝射灯，金琥珀色调，高光落在暗金 `#c9a25e`，阴影偏褐，玻璃反光呈淡金。 | Warm state: 2700K tungsten spotlights, amber-gold cast, highlights at dark gold, brown shadows, pale gold glass reflections. |
| 冷光 | 当前为冷光状态：5600K 冷白灯，偏青的灰蓝色调，高光落在冷蓝 `#8bb2d2`，阴影偏墨绿灰，金属反光冷硬。 | Cold state: 5600K cool white light, cyan grey-blue cast, highlights at steel blue, greenish-grey shadows, hard cold metal reflections. |
| 熄灯 | 当前为熄灯状态：主灯全部熄灭，画面亮度压到极低，只剩远处安全出口指示灯的一点绿光和玻璃边缘的微弱反光，人物只剩轮廓。 | Lights-out state: all main lights off, exposure near black, only a distant green exit sign glow and faint reflections along the glass edges, figures reduced to silhouettes. |

### 1.6 人物定妆（每个含该人物的镜头都整段带入，保证跨镜一致）

| 人物 | 中文定妆 | 英文定妆 |
|---|---|---|
| **亨利** 45 岁策展人 | 45 岁男性策展人，炭灰色深色西装，白衬衫领口松开、未系领带，胸前一枚馆方胸牌（表面无可读文字），眼下疲惫，神情克制，右手食指沾一点纸灰。 | 45-year-old male curator, charcoal dark suit, white shirt collar open without a tie, a museum badge on the chest with no readable text, tired eyes, restrained expression, a little paper dust on his right index finger. |
| **马库斯** 22 岁监控员 | 22 岁男性监控员，深蓝保安制服外套拉链半开，单耳监听耳机，颈间挂着工牌（无可读文字），脸被屏幕的冷蓝光照亮。 | 22-year-old male surveillance officer, dark navy guard jacket half unzipped, single-ear headset, a staff card on a lanyard with no readable text, face lit by cold blue monitor light. |
| **伊利亚** 68 岁老守卫 | 68 岁男性老守卫，洗旧的深色制服、肩线磨白，背挺得笔直，深皱纹，手背有老年斑，手里握一支旧金属手电。 | 68-year-old male night guard, faded dark uniform with worn shoulders, back held straight, deep wrinkles, age spots on his hands, holding an old metal flashlight. |
| **艾达** 58 岁修复师 | 58 岁女性修复师，银灰色短发，白色工作围裙，白色棉质手套，护目镜挂在颈间，手持一盏细长的紫外灯。 | 58-year-old female conservator, short silver-grey hair, white work apron, white cotton gloves, goggles resting around her neck, holding a slim ultraviolet lamp. |
| **玩家** 第一人称 | 只出现自己的右手、深色外套袖口、落在地面与画上的影子、皮鞋鞋尖；影子会压在画心上。 | Only the viewer's right hand, dark coat sleeve, shadow falling on the floor and across the painting, leather shoe tips; the shadow falls across the painted face. |

---

## 2. 分镜序列

### 镜 1 · 开场平面图

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 6 秒 / 9:16（另出 16:9 母版） |
| 机位 | 正上方俯视，缓慢下压 |

**关键帧 1-A（俯视平面）· 中文**
> 夜间闭馆后的卢浮宫德农馆俯视平面图，写实材质而非示意图：真实石材地面，深绿展墙围出七个房间，以极暗的微光逐一区分，其中一条狭窄的东侧走廊藏在墙体之间、几乎没有光。每个房间顶部有极小的暗金微光点。整体近乎全黑，只有微光轮廓、石材反光和极少量浮尘。镜头正上方垂直俯视，竖构图。画面内不出现任何文字与标注。

**关键帧 1-A · 英文**
> Top-down plan view of the Louvre's Salle des États at night after closing, rendered as real materials rather than a diagram: real stone floor, deep green walls enclosing seven rooms, each barely separated by a faint glow, with one narrow hidden east corridor tucked between walls and almost unlit. A tiny dark-gold point of light above each room. Near-total darkness, only glowing outlines, stone reflections and sparse dust. Directly overhead camera, vertical composition. No text or labels.

**动态分镜 1-B（下穿玻璃）· 中文**
> 以关键帧 1-A 为首帧。镜头从平面图正上方缓慢下压，穿过一层悬在半空的玻璃反光，反光在画面上铺开、扭曲、随后散去，平面图在过程中逐渐变成立体的房间，最后落到第一人称站立高度，正面朝向画厅。全程匀速缓慢，无旋转，无抖动放大，手持呼吸感极轻。

**动态分镜 1-B · 英文**
> Use keyframe 1-A as the first frame. The camera slowly pushes straight down from above, passes through a sheet of glass reflection floating in mid-air that spreads, warps and dissipates across the frame, while the flat plan turns into real three-dimensional rooms, finally settling at a standing first-person height facing the painting hall. Slow and even throughout, no rotation, no zoom shake, barely any handheld sway.

**声音**：空调低频，远处监控蜂鸣。
**备注**：平面图上的七个空间名、5.4 cm 刻度、进度自动保存提示为后期叠加。减弱动效开启时取消"下穿玻璃"的形变，改为 2 秒淡入。L4 及以下降级去掉玻璃形变与浮尘。

---

### 镜 2 · 画厅（三态）

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 每态 4 秒 / 9:16 |
| 机位 | 第一人称站于画前约 1.5 米，视线略高于画面中线，水平角 ±26° 环视 |

**关键帧 2-A 暖光 · 中文**
> 第一人称站在《蒙娜丽莎》正前方，画心被一件防弹玻璃罩罩住，画面以 C2RMF 公有领域扫描件为参考，画作清晰、不变形。暖光状态。斜向射灯光锥从右上方打在画上，在深绿展墙上拖出一块暖金色的光斑。玻璃表面有指纹、细小灰尘与一道极细的划痕，多层反光叠在画心之上。调查者的影子压在画中人的脸上，遮住半张面孔。画框为多层旧金色木框，底部有磨损。真实石材地面上有一圈被游客鞋底磨出的浅痕。竖构图，近景到中景。

**关键帧 2-A · 英文**
> First person standing directly in front of the Mona Lisa, the painting sealed behind a bulletproof glass case; the painting matches the public-domain C2RMF scan, sharp and undistorted. Warm state. A slanted spotlight cone falls from upper right, throwing a warm gold pool on the deep green wall. Fingerprints, fine dust and a hairline scratch on the glass, with layered reflections over the painted face. The investigator's shadow falls across the face, covering half of it. Multi-layered aged gilt wooden frame, worn at the base. A faint ring of shoe wear on the stone floor. Vertical composition, close to medium shot.

**关键帧 2-B 冷光**
> 中文：在 2-A 的描述基础上，把"暖光状态"一句换成冷光追加词；光斑转为冷蓝，展墙的墨绿更沉，影子偏墨绿灰。
> 英文：Take the 2-A description and replace the warm-state sentence with the cold-state add-on; the light pool turns steel blue, the green walls sink darker, the shadow turns greenish grey.

**关键帧 2-C 熄灯**
> 中文：在 2-A 的描述基础上，把"暖光状态"一句换成熄灯追加词；射灯光锥消失，画心隐入黑暗，只有玻璃边缘一道极细的青色反光和远处安全出口的一点绿光；调查者的影子不再可见。
> 英文：Take the 2-A description and replace the warm-state sentence with the lights-out add-on; the spotlight cone is gone, the painting sinks into darkness, only a hairline cyan reflection along the glass edge and a distant green exit glow; the investigator's shadow is no longer visible.

**动态分镜 2-D（三态过渡）**
> 中文：以 2-A 为首帧、2-C 为尾帧。镜头几乎静止，只有手持的轻微呼吸起伏和光锥里缓慢漂浮的浮尘。随后光线由暖转冷、再缓缓熄灭，每一次变化都是灯的色温在变，而不是画面在淡入淡出；玻璃上的反光随光源移动而缓慢滑动。环视幅度不超过左右各 26°。
> 英文：Use 2-A as the first frame and 2-C as the last frame. The camera is nearly still, only a slight handheld breathing rise and fall and dust drifting slowly in the light cone. The light then shifts from warm to cold and slowly goes out; each change is the colour temperature of the lamp changing, not a dissolve, and the glass reflections slide slowly as the light source moves. Panning stays within plus or minus 26 degrees.

**声音**：灯泡电流声，自己的呼吸声。
**备注**：微光圆点（可点物件）、5.4 cm 刻度为后期叠加；查看后圆点转暗金 `#c9a25e`。减弱动效下浮尘停止漂浮。L3 及以下降级关闭浮尘与玻璃反光层，仅保留明暗变化。

---

### 镜 3 · 监控室

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 7 秒 / 9:16 |
| 机位 | 中景起，推近至雪花屏 |

**关键帧 3-A · 中文**
> 夜间监控室内，一面由六块监视器拼成的屏幕墙，其中第四块只有雪花噪点，其余五块显示着展厅监控画面。屏幕的冷蓝光（`#8bb2d2`）是房间里唯一的主光源。马库斯坐在屏幕前，22 岁男性监控员，深蓝保安制服外套拉链半开，单耳监听耳机，颈间挂着工牌（无可读文字），脸被屏幕蓝光照亮。伊利亚坐在角落的一把旧木椅上，68 岁男性老守卫，洗旧的深色制服、背挺直、手握旧手电。桌上有对讲机、翻开的登记本（无可读文字）和一杯冷掉的咖啡。墙面有电缆与磨损。竖构图，中景，轻微俯视屏幕。

**关键帧 3-A · 英文**
> A night surveillance room with a wall of six monitors; the fourth shows only static, the other five show gallery feeds. The cold blue monitor light (`#8bb2d2`) is the room's only main source. Marcus sits before the screens, a 22-year-old male surveillance officer in a dark navy guard jacket half unzipped, single-ear headset, staff card on a lanyard with no readable text, face lit blue. Ilya sits in the corner on an old wooden chair, a 68-year-old male night guard in a faded dark uniform, back straight, holding an old flashlight. A walkie-talkie, an open logbook with no readable text and a cold cup of coffee on the desk. Cables and scuffed paint on the walls. Vertical composition, medium shot, slight downward angle.

**动态分镜 3-B（贴近雪花屏）**
> 中文：以 3-A 为首帧。镜头缓慢推近第四块雪花屏，噪点持续闪动；推到最近时，屏幕的深色玻璃上映出调查者的一只眼睛，与雪花叠在一起。过程中没有剪辑，没有镜头切换。
> 英文：Use 3-A as the first frame. The camera slowly pushes in on the fourth monitor; the static keeps flickering. At the closest point, the viewer's own eye is reflected in the dark screen glass, overlaid on the static. No cuts throughout.

**声音**：硬盘转动声，蜂鸣声。
**备注**：屏幕上的"01:43"时间码为后期叠加，不交给模型生成。雪花噪点在 L3 及以下降级改为静态噪点纹理。减弱动效下噪点闪烁频率减半。

---

### 镜 4 · 修复台

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 6 秒 / 9:16 |
| 机位 | 特写空槽，摇至停顿的手 |

**关键帧 4-A · 中文**
> 修复工作台在紫外灯的紫色光下，光圈之外仍是夜的暗绿与暗金。台面铺着浅色无尘纸，一个工具盘里整齐排着修复工具，其中编号 R-07 的刮刀位置空着，只剩一个空槽。台面上散落极细的玻璃碎屑，在紫外光下泛出淡荧光。艾达，58 岁女性修复师，银灰色短发，白色工作围裙，白色棉质手套，护目镜挂在颈间，双手停在工具盘上方，动作中断。她的手套上有一道细小的擦痕。竖构图，特写转近景，浅景深。

**关键帧 4-A · 英文**
> A conservation workbench under purple ultraviolet light, the area beyond the lamp still in night greens and dark gold. The bench is covered with pale lint-free paper; a tool tray holds neatly arranged conservation tools, and the slot for scraper R-07 is empty. Very fine glass shards on the paper glow faint under UV. Ada, a 58-year-old female conservator with short silver-grey hair, white work apron, white cotton gloves, goggles around her neck, both hands paused above the tray mid-motion. A small scuff mark on one glove. Vertical composition, close to medium shot, shallow depth of field.

**动态分镜 4-B**
> 中文：以 4-A 为首帧。镜头从空槽缓慢上摇，焦点由空槽移到艾达停住的双手，再移到她垂下的眼睛；她的手指极轻地收拢了一下，没有拿起任何东西。浮尘在紫外光里缓慢下沉。
> 英文：Use 4-A as the first frame. The camera tilts up slowly from the empty slot; focus shifts from the slot to Ada's stopped hands, then to her lowered eyes. Her fingers close very slightly without picking anything up. Dust sinks slowly in the UV light.

**声音**：镊子碰金属的轻响，紫外灯嗡鸣。
**备注**："R-07"编号为后期叠加。紫外荧光在 L4 及以下降级改为固定色块，不闪烁。

---

### 镜 5 · 策展办公室

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 6 秒 / 9:16 |
| 机位 | 越肩，焦点由文字移到手指 |

**关键帧 5-A · 中文**
> 夜间的策展办公室，一盏暖黄台灯照亮桌面的一角，其余部分沉在暗绿与暗金里。亨利，45 岁男性策展人，炭灰色深色西装，白衬衫领口松开、未系领带，胸前馆方胸牌（无可读文字），眼下疲惫，神情克制，坐在桌前。桌上有几封未归档的信纸（无可读文字），一只抽屉半开。身后墙上挂着一幅黑白历史照片，照片里是一个空画框。桌角有旧木纹、水杯留下的圆痕。竖构图，越过亨利的肩看向信纸，浅景深。

**关键帧 5-A · 英文**
> A curator's office at night, one warm desk lamp lighting a corner of the desk, the rest sunk in dark green and dark gold. Henry, a 45-year-old male curator in a charcoal suit, white shirt collar open without a tie, museum badge with no readable text, tired eyes, restrained expression, seated at the desk. Several unfiled letters on the desk with no readable text, one drawer half open. On the wall behind him a black-and-white historical photograph of an empty picture frame. Worn wood grain and a cup ring on the desk edge. Vertical composition, looking over Henry's shoulder at the letters, shallow depth of field.

**动态分镜 5-B**
> 中文：以 5-A 为首帧。焦点从信纸表面缓慢移到亨利放在桌上的手指，他的食指沾着一点纸灰，指尖轻轻敲了一下桌面后停住。台灯的光有极轻微的波动。
> 英文：Use 5-A as the first frame. Focus slides slowly from the surface of the letters to Henry's fingers on the desk; his index finger carries a little paper dust and taps the desk once, then stops. The desk lamp flickers almost imperceptibly.

**声音**：纸张翻动，钟表走针，远处脚步。
**备注**：墙上的"1911 空框"照片用公有领域原件垫图。信纸上的字迹不生成，后期以虚化笔迹叠加。

---

### 镜 6 · 中央对质（一镜到底，三态）

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 24 秒连续 / 9:16（另出 16:9 母版） |
| 机位 | 缓慢环绕，约 90°，不剪辑 |

**关键帧 6-A 暖光 · 中文**
> 夜间的中央房间，六把旧木椅围成一圈，正上方一盏顶灯。四个人各坐一角：亨利（炭灰西装、领口松开、胸牌无可读文字）、马库斯（深蓝制服外套、耳机、工牌无可读文字）、伊利亚（洗旧制服、手握手电）、艾达（白围裙、棉手套、护目镜挂颈）。调查者站着，画面里只有调查者的右手和落在地面的长影。暖光状态，顶灯为暖金色，把每个人的影子拉得很长，投在石材地面上相互交叉。房间里没有别的家具。竖构图，略高机位，人物在中景。

**关键帧 6-A · 英文**
> A central room at night, six old wooden chairs in a circle beneath a single overhead lamp. Four people sit at four corners: Henry (charcoal suit, open collar, badge with no readable text), Marcus (navy guard jacket, headset, card with no readable text), Ilya (faded uniform, holding a flashlight), Ada (white apron, cotton gloves, goggles at her neck). The investigator stands; only the investigator's right hand and a long shadow on the floor are visible. Warm state, the overhead lamp is warm gold, stretching everyone's shadow long across the stone floor, shadows crossing one another. No other furniture in the room. Vertical composition, slightly high angle, figures in medium shot.

**关键帧 6-B 冷光**
> 中文：在 6-A 的基础上把暖光追加词换成冷光追加词；四人的姿态略微放松，肩膀放低，视线开始避开彼此。
> 英文：Take 6-A and replace the warm-state sentence with the cold-state add-on; the four figures are slightly more relaxed, shoulders lower, eyes beginning to avoid one another.

**关键帧 6-C 熄灯**
> 中文：在 6-A 的基础上换成熄灯追加词；顶灯熄灭，只剩安全出口的绿光，四人只剩轮廓，长影消失。
> 英文：Take 6-A and replace the warm-state sentence with the lights-out add-on; the overhead lamp goes out, only the green exit glow remains, the four figures are silhouettes and the long shadows are gone.

**动态分镜 6-D（环绕）**
> 中文：以 6-A 为首帧、6-C 为尾帧。镜头围绕椅子的圆圈缓慢匀速环绕约 90°，一镜到底，没有任何剪辑。环绕过程中光从暖转冷再到熄灭，人物的表情随光线逐渐卸下防备，身体微微前倾。顶灯把影子拉长，并在镜头移动时在每个人身上扫过。
> 英文：Use 6-A as the first frame and 6-C as the last frame. The camera orbits slowly and evenly about 90 degrees around the circle of chairs in a single unbroken shot. During the orbit the light goes warm, then cold, then out; the figures' expressions gradually lose their guard and they lean slightly forward. The overhead lamp stretches the shadows, which sweep across each person as the camera moves.

**声音**：顶灯电流，椅子轻微吱呀，呼吸。
**备注**：本镜的"说出口的话变成别人手里的证据"不在画面里具象化，靠表演与光线完成，不加字幕气泡或图标。减弱动效下环绕幅度减为 30°。L2 及以下降级时取消连续环绕，改为三个光态的静帧切换。

---

### 镜 7 · 东侧走廊

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 8 秒 / 9:16 |
| 机位 | 贴墙侧向前进 |

**关键帧 7-A · 中文**
> 一条狭窄的博物馆后勤走廊，在平面图上并不存在。应急灯发出微弱的暗绿光，墙面的旧漆起皮剥落，露出底下的旧涂层。墙上有沿墙敷设的电缆、线槽和一块警示牌（无可读文字）。地面石材未打磨，有积灰和脚印。走廊尽头有一扇旧门，门缝里透出一条极细的暖光。空气里有灰尘。竖构图，镜头贴近左侧墙面，沿走廊望向尽头的门。

**关键帧 7-A · 英文**
> A narrow back-of-house museum corridor that does not exist on the public plan. An emergency lamp gives off a faint greenish glow; old paint peels off the walls revealing earlier coats. Cable runs, a trunking and a warning sign with no readable text along the wall. Unpolished stone floor with dust and footprints. An old door at the far end with a very thin line of warm light showing through the gap. Dust in the air. Vertical composition, camera close to the left wall, looking down the corridor toward the door.

**动态分镜 7-B**
> 中文：以 7-A 为首帧。镜头贴着墙面缓慢向门前进，墙面在近处掠过，门缝的细光逐渐变宽；快到门口时门被推开一道缝，门轴转动，细光变成长条光落在地面和墙面上。全程没有剪辑。
> 英文：Use 7-A as the first frame. The camera creeps forward along the wall toward the door; the wall slides past in the foreground and the thin line of light at the door gradually widens. Near the end the door is pushed open a crack; as the hinge turns the line becomes a bar of light falling across the floor and wall. No cuts throughout.

**声音**：脚步回声，门轴轻响。
**备注**：走廊里的监控摄像头只作为画外的暗示，不进入画面。L3 及以下降级去掉墙面剥落细节与浮尘。

---

### 镜 8 · 历史闪回插片（五段）

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 每段 2 到 3 秒 / 9:16（档案原画幅嵌在黑色衬底中） |
| 机位 | 极缓慢推近，轻微胶片抖动，不旋转 |

所有插片统一使用下面的"闪回追加词"，并在竖屏里**以档案原画幅嵌在黑色衬底中**，不裁切原画幅。字幕只标年份与出处，后期叠加，不生成对白。

**闪回追加词 · 中文**
> 历史档案影像质感：黑白或已褪色的棕褐调，粗颗粒，可见纸张纤维与折痕，旧印刷品的网点，轻微划痕与灰尘，边缘略有磨损。纪实，不美化，不补色。竖屏 9:16 画面内嵌一幅接近方形的原始档案画幅，四周为黑色衬底。

**闪回追加词 · 英文**
> Historical archive image look: black and white or faded sepia, coarse grain, visible paper fibres and creases, halftone dots of old printing, light scratches and dust, slightly worn edges. Documentary, unembellished, no colourisation. A near-square original archival frame set inside the vertical 9:16 image with a black matte around it.

| 编号 | 内容 | 关键帧提示词（中文） | 关键帧提示词（英文） |
|---|---|---|---|
| **8-A** | 1911 · 沙龙方形厅空框 | 1911 年卢浮宫沙龙方形厅，墙上的四个挂钩还挂着，画已经不在，只剩一面空墙，人群围在墙前抬头看。男子穿粗布衬衫、背带裤和鸭舌帽，女子穿长裙与宽檐帽。以历史原照片为参考。 | The Salon Carré of the Louvre in 1911: four hooks still hanging on the wall, the painting gone, an empty wall with a crowd gathered before it looking up. Men in coarse cloth shirts, braces and flat caps, women in long dresses and wide-brimmed hats. Based on the original historical photograph. |
| **8-B** | 1911 · 报纸插图 | 1911 年法国报纸的封面插图，网点印刷，画面为人群在空画框前围观，黑白的旧报纸纸张，有折痕。以原报页为参考。 | A 1911 French newspaper cover illustration, halftone printing, showing a crowd gathered before an empty frame, black and white newsprint with creases. Based on the original newspaper page. |
| **8-C** | 1913 · 乌菲兹验画 | 1913 年佛罗伦萨乌菲兹美术馆内，几个人围着一幅刚找回的画，一名男子俯身用放大镜细看画面的边缘，桌上铺着纸。男子穿深色三件套西装与礼帽。以历史原照片为参考。 | Inside the Uffizi Gallery in Florence in 1913, several men gathered around a just-recovered painting, one bending over it with a magnifier to study the edge of the panel, papers spread on the table. Men in dark three-piece suits and hats. Based on the original historical photograph. |
| **8-D** | 1914 · 归位 | 1914 年卢浮宫内，工作人员把一幅画重新挂回墙上，一人双手扶着画框，一人站在旁边确认位置。男子穿深色西装与制服。以历史原照片为参考。 | In the Louvre in 1914, museum staff rehang a painting on a wall, one holding the frame with both hands, another standing by to check the position. Men in dark suits and uniforms. Based on the original historical photograph. |
| **8-E** | 1914 · 讽刺明信片 | 1914 年的讽刺明信片，褪色印刷，画的是人群在一面空墙前排队观看，画面略带夸张的漫画笔触，纸张泛黄。以原件为参考。 | A 1914 satirical postcard, faded printing, showing a crowd queueing to look at an empty wall, slightly exaggerated caricature drawing, yellowed paper. Based on the original. |

**可选 · 袭画物证特写**（用于蒙太奇插片或作为可点物件的档案图，同样采用档案影像质感，各自用公有领域新闻照片垫图，无品牌包装）

| 编号 | 物件 | 关键帧提示词（中文） | 关键帧提示词（英文） |
|---|---|---|---|
| **8-F-1956** | 酸液瓶与石块 | 1956 年的黑白新闻照片质感，一只敞口的玻璃酸液瓶和一块粗石块放在桌上，旁边是一件深色大衣，颗粒粗，画面有旧纸边痕。 | Black-and-white 1956 news-photo look: an open glass acid bottle and a rough stone on a table, a dark overcoat nearby, coarse grain, worn paper edges. |
| **8-F-2009** | 白瓷茶杯 | 2009 年的褪色新闻照片质感，一只碎裂的白瓷茶杯躺在展厅石地上，碎片散开，画面偏灰。 | Faded 2009 news-photo look: a shattered white porcelain teacup lying on gallery stone floor, shards scattered, greyish cast. |
| **8-F-2022** | 蛋糕盒 | 2022 年的褪色新闻照片质感，一只打开的蛋糕盒和一块被抹开的奶油留在画框下的地面，包装无任何标识。 | Faded 2022 news-photo look: an open cake box and a smear of cream on the floor beneath a picture frame, packaging with no markings. |
| **8-F-2024** | 汤罐 | 2024 年的褪色新闻照片质感，一只倾倒的汤罐和泼洒的橙色汤汁留在画框下方的地面，罐身无可读标签。 | Faded 2024 news-photo look: a tipped soup can and spilled orange soup on the floor below a picture frame, no readable label on the can. |

**动态分镜（五段通用）**
> 中文：以对应关键帧为首帧。镜头极缓慢地向前推近，画面有轻微的胶片抖动与画门晃动，颗粒持续闪动。每段 2 到 3 秒，与前后的夜间展厅硬切，不叠化。
> 英文：Use the matching keyframe as the first frame. The camera pushes in extremely slowly, with slight film jitter and gate weave; the grain keeps flickering. Each insert runs two to three seconds and hard-cuts against the night gallery footage, no dissolve.

**声音**：留白或极轻的老式放映机走片声。
**备注**：五段插片各自只用其原件垫图，不用生成模型"重画"历史照片。L3 及以下降级时胶片抖动关闭，改为静态插图。

---

### 镜 9 · 出口落笔

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 10 秒 / 9:16 |
| 机位 | 俯视纸面，停在纸面与玻璃反光之间 |

**关键帧 9-A · 中文**
> 夜间展厅出口处的一张登记台，台面是深色旧木头，上面只有一张空白的纸和一支馆方提供的普通黑色签字笔（笔身无可读文字、无标识）。台面右上方可见玻璃罩的一角，玻璃的多层青色反光斜斜地落在纸面上。调查者的右手握着笔，笔尖悬在纸面上方几毫米处。暖光状态，一盏顶灯照在纸上，纸面有细微的纤维纹理，纸边略有毛边。竖构图，俯视，特写。

**关键帧 9-A · 英文**
> A registry table at the exit of the night gallery, dark aged wood, with only a blank sheet of paper and a plain black pen supplied by the museum (no readable text or markings on it). The corner of the glass case is visible at the upper right, layered cyan reflections of the glass falling obliquely across the paper. The investigator's right hand holds the pen, nib a few millimetres above the paper. Warm state, an overhead lamp on the paper, fine paper fibres visible, slightly rough edges. Vertical composition, overhead view, close shot.

**动态分镜 9-B（笔尖落下）**
> 中文：以 9-A 为首帧。笔尖落到纸上，手写下几个字，字迹在镜头里保持不可辨认；笔尖接触的瞬间，玻璃的反光里浮现出一道极细的裂纹，带着很弱的暖色光晕，并从落笔处向外延伸。镜头保持不动，焦点停在纸面与玻璃反光之间。
> 英文：Use 9-A as the first frame. The nib touches the paper and the hand writes a few characters, kept illegible on camera. At the instant of contact a hairline crack appears in the glass reflection, with a very faint warm glow, spreading out from the point of the pen. The camera holds still, focus resting between the paper and the glass reflection.

**四个结局的落笔语气**（关键帧 9-A 不变，只替换动作与光；结局与语气的对应为建议方案，可按最终叙事调整）

| 结局 | 落笔语气 | 中文追加 | 英文追加 |
|---|---|---|---|
| **A · 触碰** | 庇护 | 笔迹圆润平缓，一笔写成没有停顿，玻璃裂纹极细，光晕偏暖。 | The handwriting is round and even, written in one unhurried stroke; the glass crack is barely visible, the glow warm. |
| **B · 毁掉** | 冷硬 | 笔迹短促有力，笔画压得很深，纸面有压痕，玻璃裂纹清晰且发白。 | The handwriting is short and forceful, strokes pressed deep into the paper; the glass crack is distinct and whitish. |
| **C · 被看见** | 留白 | 纸上只写了开头一两个笔画便停住，笔尖离开纸面，玻璃裂纹未出现，只有一道很淡的光。 | Only the first stroke or two is written before the hand stops and lifts the pen; no crack forms in the glass, only a very faint light. |
| **D · 误判** | 迟疑 | 笔迹有反复描改的痕迹，落笔前笔尖悬停了很久，玻璃裂纹断续、忽明忽暗。 | The handwriting shows repeated corrections; the nib hovers for a long time before touching down; the glass crack is broken and flickers. |

**声音**：笔尖划纸，一声极轻的玻璃应力声。
**备注**：5.4 cm 刻度及其变化、信任值光晕为后期叠加。5.4 cm 是本作虚构的信任刻度，不作为真实防弹玻璃数据出现。字迹在画面中保持不可辨认，词本身以字幕形式在后期出现。减弱动效下取消裂纹延伸动画，改为静态细纹。

---

### 镜 10 · 收尾

| 项 | 内容 |
|---|---|
| 时长 / 画幅 | 8 秒 / 9:16 |
| 机位 | 由画前缓拉，回到俯视平面 |

**关键帧 10-A · 中文**
> 夜间的画厅恢复安静，《蒙娜丽莎》仍在防弹玻璃后，暖光已调到极暗，只剩画心周围一圈微光。玻璃上的指纹与灰尘仍在，调查者的影子已经不在画面里。房间空无一人。石材地面有磨损，深绿展墙沉入黑暗。竖构图，第一人称站在画前，远景。

**关键帧 10-A · 英文**
> The painting hall at night, quiet again. The Mona Lisa is still behind the bulletproof glass, the warm light dimmed to almost nothing, leaving only a faint halo around the painting. Fingerprints and dust remain on the glass; the investigator's shadow is no longer in frame. The room is empty. Worn stone floor, deep green walls sinking into darkness. Vertical composition, first person standing before the painting, wide shot.

**动态分镜 10-B（回到平面图）**
> 中文：以 10-A 为首帧。镜头从画前缓慢后退、升高，重新穿过一层玻璃反光，回到第 1 镜的俯视平面图；七个房间依次熄灭，最后只剩画厅的一点微光，随后也熄灭。匀速，无旋转。
> 英文：Use 10-A as the first frame. The camera slowly pulls back and rises from before the painting, passes back through a sheet of glass reflection and returns to the overhead plan from shot 1; the seven rooms go dark one after another until only a faint glow remains in the painting hall, which then also goes out. Even speed, no rotation.

**声音**：一声极轻的玻璃应力声，之后只剩空调低频。
**备注**：片尾字幕"今晚玻璃还在，但信任碎了"为后期叠加。减弱动效下取消升镜，直接淡出。

---

## 3. 交互、UI 与降级（只在分镜备注里体现，不进画面）

| 项 | 表现 | 落实方式 |
|---|---|---|
| 微光圆点 | 可点物件的提示，查看后转暗金 `#c9a25e` | 后期叠加 |
| 行走 | 左下虚拟摇杆（移动端）或 WASD（桌面） | 不进画面 |
| 环视 | 拖动环视，左右各 ±26°，移动端轻微视差 | 写进分镜的运动描述 |
| 站定 | 站着不动 8 秒触发沉默对话 | 分镜备注标注 |
| 三种光 | 暖光、冷光、熄灯对应同一问题的不同回答 | 用光态追加词切换 |
| HUD | 只保留信任值与玻璃厚度，没有血条、分数、失败 | 后期叠加 |
| 六级性能降级 | L0–L5，逐级减少玻璃反光、浮尘、胶片抖动与环绕运镜 | 见各镜备注 |
| 减弱动效 | 关闭镜头运动类动画，改为淡入淡出与静帧 | 见各镜备注 |

---

## 4. 素材、授权与合规

| 用途 | 素材 | 授权 |
|---|---|---|
| 画心 | 《蒙娜丽莎》，卢浮宫 C2RMF 公有领域扫描件 | PD |
| 1911 空框 | 1911 年沙龙方形厅空墙历史照片 | PD |
| 1911 报纸插图 | Le Petit Parisien 1911 年封面 | PD |
| 1913 验画 | 1913 年乌菲兹美术馆验画历史照片 | PD |
| 1914 归位 | 1914 年《蒙娜丽莎》归位历史照片 | PD |
| 1914 明信片 | 1914 年讽刺明信片 | PD |

**硬性约束**

- 含 SA、NC、ND 条款的素材一律不用。
- 亨利、马库斯、伊利亚、艾达四人均为虚构人物，立绘标注"AI 生成影像，不指涉真实个人"，不给他们安任何真实身份。
- 5.4 cm 是本作虚构的信任刻度，不在画面里标为真实防弹玻璃厚度；真实厚度约 2 cm 只在说明文字中出现。
- 历史闪回只用公有领域原件，不用生成模型重画；不把虚构档案当作史实。

---

## 5. 出片建议（按镜数）

| 批次 | 镜头 | 画幅 | 数量 |
|---|---|---|---|---|
| 第一批 | 镜 1、镜 2-A/2-B/2-C、镜 10 | 9:16 | 6 帧关键帧 |
| 第二批 | 镜 3、镜 4、镜 5、镜 7 | 9:16 | 4 帧关键帧 |
| 第三批 | 镜 6-A/6-B/6-C | 9:16（另出 16:9） | 3 帧关键帧 |
| 分批 | 镜 8-A 至 8-E | 9:16 内嵌档案画幅 | 5 帧关键帧 |
| 分批 | 镜 9-A 及四种落笔语气 | 9:16 | 1 帧关键帧 + 4 段动态 |
| 后期 | HUD、圆点、字幕、刻度 | — | 全部后期叠加 |

共 19 帧关键帧、11 段动态分镜。
