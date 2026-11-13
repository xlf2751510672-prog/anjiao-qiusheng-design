# 31-spells-lv4-6 · 法术总表 4–6 环（103 条）

> 状态：`[已迁入]` **阶段二 第二批**（2026-11-09）
> 来源：母文档 v1.7 第 4.8.4–4.8.6 章（源行 1021–1143），**逐字复制，零内容改写**
> 条数口径（源稿 第 8.7 章 统计）：4 环 34 · 5 环 38 · 6 环 31 = **103 条**，均为 SRD 5.2.1
> ⚠ 本表承 `31-spells-lv1-3` 的**表头说明**（列名含义、判定/豁免约定、已删字段、材料消耗取消），不重复粘贴。
│ 列契约：`30-SCHEMA.md` 的 `TAB-SPELLS` 段 ｜ 规则本体（豁免/专注/法术位/冷却/升环）归 `10-CORE/14-magic`
│ 版权口径唯一依据：`14-magic` 14-magic 第 4.1 节「法术机制」（只使用 SRD 5.2.1，CC-BY-4.0，需署名）；决策见 `ADR-0008`
│ 纪律：**只搬值不搬理由**（R9）· 不复述规则数值（R1）· 表内引用已 ID 化（R2，2026-11-12 数据层欠账批 A6）：首列 `spell_id` 为行 ID，牧师视图「详见」列改引行 ID
│ **禁忌法术三行**（第三十三批 `OPEN-0256` ✅ `ADR-0032`）：`SP-05-CONTACT-OTHER-PLANE`／`SP-05-DREAM`／`SP-06-MAGIC-JAR` 的效果与理智代价**唯一事实源 = `11-world 第 1.7 节`**，本表只承载环位/距离/专注/冷却等结构列；环位按 D&D 5e SRD 官方（5/5/6 环），原世界稿"1/1/4 环"已更正留痕

---

#### 4.8.4 四环法术（4th Level）

| spell_id | 环位 | 法术名 | 伤害类型 | 法术伤害 | 效果 | 施法距离 | 专注 | 冷却 | ip_status | release_first |
| --- | ------ | -------- | ---------- | --------- | ------ | --------- | ------ | ------ | ------ |---|
| SP-04-ARCANE-EYE | 4 | 秘法眼 (Arcane Eye) | — | — | 生成隐形飞行传感器进行侦察 | 30 尺 | 是 | 20 s | SRD | false |
| SP-04-AURA-OF-LIFE | 4 | 生命灵光 (Aura of Life) | — | — | 30 尺光环：己方获得黯蚀抗性（原"HP 归零恢复"效果因无濒死机制失效，**此效果需改造或删除**） | 自身(30尺) | 是 | 20 s | SRD | false |
| SP-04-BANISHMENT | 4 | 放逐术 (Banishment) | — | — | 魅力豁免，失败则目标被送往其原生位面（或无害空间） | 60 尺 | 是 | 20 s | SRD | false |
| SP-04-BLACK-TENTACLES | 4 | 黑触手 (Black Tentacles) | 钝击 | 3d6 | 20 尺方形内触手涌动，敏捷豁免否则受困并受伤 | 90 尺 | 是 | 20 s | SRD | false |
| SP-04-BLIGHT | 4 | 枯萎术 (Blight) | 黯蚀 | **8d8**（植物类目标受最大伤害） | 体质豁免减半；对植物生物造成最大伤害 | 30 尺 | 否 | 20 s | SRD | false |
| SP-04-CHARM-MONSTER | 4 | 魅惑怪物 (Charm Monster) | — | — | 任意生物魅力豁免，失败则被你魅惑 | 30 尺 | 否 | 20 s | SRD | false |
| SP-04-COMPULSION | 4 | 强迫术 (Compulsion) | — | — | 感知豁免，失败者被迫向你指定方向移动 | 30 尺 | 是 | 20 s | SRD | false |
| SP-04-CONFUSION | 4 | 困惑术 (Confusion) | — | — | 10 尺球形内生物感知豁免，失败则行为随机（攻击/发呆/乱走） | 90 尺 | 是 | 20 s | SRD | false |
| SP-04-CONJURE-MINOR-ELEMENTALS | 4 | 召唤次级元素 (Conjure Minor Elementals) | — | — | 召唤元素生物作战，专注维持 | 90 尺 | 是 | 20 s | SRD | false |
| SP-04-CONJURE-WOODLAND-BEINGS | 4 | 召唤林地生物 (Conjure Woodland Beings) | — | — | 召唤精类生物作战，专注维持 | 60 尺 | 是 | 20 s | SRD | false |
| SP-04-CONTROL-WATER | 4 | 操控水位 (Control Water) | 钝击 | 2d8（漩涡形态） | 控制水体：涨落改向、形成漩涡或造出水墙 | 300 尺 | 是 | 20 s | SRD | false |
| SP-04-DEATH-WARD | 4 | 防死结界 (Death Ward) | — | — | 目标 HP 首次降为 0 时改为 1 HP（**对抗"归零即死"的关键防御资源**） | 接触 | 否 | 20 s | SRD | false |
| SP-04-DIMENSION-DOOR | 4 | 任意门 (Dimension Door) | — | — | 瞬移至 500 尺内，可携带一个自愿生物 | 500 尺 | 否 | 20 s | SRD | false |
| SP-04-DIVINATION | 4 | 预言术 (Divination) | — | — | 就一个具体事件获得可靠预兆（**材料消耗已取消**） | 自身 | 否 | 20 s | SRD | false |
| SP-04-DOMINATE-BEAST | 4 | 支配野兽 (Dominate Beast) | — | — | 野兽感知豁免，失败则被你完全控制 | 60 尺 | 是 | 20 s | SRD | false |
| SP-04-FABRICATE | 4 | 制造术 (Fabricate) | — | — | 将原材料转化为成品（**与 21-building 第 91.1 节「建造模块」强关联**） | 120 尺 | 否 | 20 s | SRD | false |
| SP-04-FAITHFUL-HOUND | 4 | 忠实猎犬 (Faithful Hound) | 穿刺 | 1d8 | 召唤隐形猎犬守卫，对靠近者进行**法术攻击** | 30 尺 | 否 | 20 s | SRD | false |
| SP-04-FIRE-SHIELD | 4 | 火焰护盾 (Fire Shield) | 火焰 / 寒冷 | 2d8 | 自身环绕护盾，获得对应伤害抗性；近战攻击你者受 2d8 反伤 | 自身 | 否 | 20 s | SRD | false |
| SP-04-FREEDOM-OF-MOVEMENT | 4 | 行动自如 (Freedom of Movement) | — | — | 目标免疫困难地形、麻痹与受困 | 接触 | 否 | 20 s | SRD | false |
| SP-04-GIANT-INSECT | 4 | 巨型昆虫 (Giant Insect) | — | — | 将小型昆虫变为巨型形态供驱使 | 30 尺 | 是 | 20 s | SRD | false |
| SP-04-GREATER-INVISIBILITY | 4 | 高等隐形 (Greater Invisibility) | — | — | 目标隐形，且**攻击或施法不会解除** | 接触 | 是 | 20 s | SRD | false |
| SP-04-GUARDIAN-OF-FAITH | 4 | 信仰守卫 (Guardian of Faith) | 光耀 | 20（累计上限） | 生成大型幽灵守卫，靠近者敏捷豁免否则受 20 光耀伤害并远离 | 30 尺 | 否 | 20 s | SRD | false |
| SP-04-HALLUCINATORY-TERRAIN | 4 | 幻觉地形 (Hallucinatory Terrain) | — | — | 使 150 尺立方的地形外观与触感伪装为其他地形 | 300 尺 | 否 | 20 s | SRD | false |
| SP-04-ICE-STORM | 4 | 冰风暴 (Ice Storm) | 钝击 + 寒冷 | 2d8 + 4d6 | 20 尺圆柱 40 尺高冰雹区，敏捷豁免减半；地面变为困难地形 | 300 尺 | 否 | 20 s | SRD | false |
| SP-04-LOCATE-CREATURE | 4 | 定位生物 (Locate Creature) | — | — | 感知 1000 尺内指定生物的方向 | 自身 | 是 | 20 s | SRD | false |
| SP-04-PHANTASMAL-KILLER | 4 | 幻影杀手 (Phantasmal Killer) | 心灵 | 4d10 | 感知豁免，失败则陷入恐惧并每轮末受 4d10（豁免成功则结束） | 120 尺 | 是 | 20 s | SRD | false |
| SP-04-POLYMORPH | 4 | 变形术 (Polymorph) | — | — | 目标变形为野兽（HP 与能力完全替换）；可对敌施放（感知豁免） | 60 尺 | 是 | 20 s | SRD | false |
| SP-04-PRIVATE-SANCTUM | 4 | 私人圣所 (Private Sanctum) | — | — | 120 尺立方内禁止探知、传送与跨位面进入（**施法时长 10 分钟**） | 120 尺 | 否 | 20 s | SRD | false |
| SP-04-RESILIENT-SPHERE | 4 | 弹性球体 (Resilient Sphere) | — | — | 目标被封入不可穿透的力场球内，敏捷豁免 | 30 尺 | 是 | 20 s | SRD | false |
| SP-04-SECRET-CHEST | 4 | 秘密宝箱 (Secret Chest) | — | — | 将宝箱存入以太位面（**材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-04-STONE-SHAPE | 4 | 塑石术 (Stone Shape) | — | — | 将石材塑成任意形状（**与 21-building 第 91.1 节「建造模块」关联**） | 接触 | 否 | 20 s | SRD | false |
| SP-04-STONESKIN | 4 | 石肤术 (Stoneskin) | — | — | 目标对钝击/穿刺/挥砍获得抗性（**材料消耗已取消**） | 接触 | 是 | 20 s | SRD | false |
| SP-04-VITRIOLIC-SPHERE | 4 | 腐蚀球 (Vitriolic Sphere) | 酸蚀 | 10d4 + 5d4 | 酸液球爆炸，敏捷豁免减半；下轮再受 5d4（无法豁免） | 150 尺 | 否 | 20 s | SRD | false |
| SP-04-WALL-OF-FIRE | 4 | 火墙术 (Wall of Fire) | 火焰 | 5d8 | 生成 60 尺长火墙，进入或开始处于其中者敏捷豁免减半 | 120 尺 | 是 | 20 s | SRD | false |

---

#### 4.8.5 五环法术（5th Level）

| spell_id | 环位 | 法术名 | 伤害类型 | 法术伤害 | 效果 | 施法距离 | 专注 | 冷却 | ip_status | release_first |
| --- | ------ | -------- | ---------- | --------- | ------ | --------- | ------ | ------ | ------ |---|
| SP-05-ANIMATE-OBJECTS | 5 | 活化物体 (Animate Objects) | 钝击 | 按物体体型 1d4–1d12 | 活化最多 10 个物体作战，攻击加值与伤害随体型变化 | 120 尺 | 是 | 20 s | SRD | false |
| SP-05-ANTILIFE-SHELL | 5 | 反生命结界 (Antilife Shell) | — | — | 10 尺半径结界，非亡灵的生物无法进入 | 自身(10尺) | 是 | 20 s | SRD | false |
| SP-05-AWAKEN | 5 | 唤醒术 (Awaken) | — | — | 赋予植物或野兽智力与言语能力，成为友方（**施法时长 8 小时；材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-05-ARCANE-HAND | 5 | 秘法之手 (Arcane Hand) | 力场 | 4d8 | 生成大型力场之手，可攻击（**法术攻击**）、抓握、冲撞 | 120 尺 | 是 | 20 s | SRD | false |
| SP-05-CLOUDKILL | 5 | 云杀术 (Cloudkill) | 毒素 | 5d8 | 20 尺球形毒云，进入者体质豁免减半；云体会移动 | 120 尺 | 是 | 20 s | SRD | false |
| SP-05-COMMUNE | 5 | 通神术 (Commune) | — | — | 向神明询问最多 3 个可回答"是/否"的问题（**施法时长 1 分钟**） | 自身 | 否 | 20 s | SRD | false |
| SP-05-COMMUNE-WITH-NATURE | 5 | 与自然交融 (Commune with Nature) | — | — | 得知 3 英里内自然环境与生物的信息（**施法时长 1 分钟**） | 自身 | 否 | 20 s | SRD | false |
| SP-05-CONE-OF-COLD | 5 | 寒冰锥 (Cone of Cold) | 寒冷 | **8d8** | 60 尺圆锥冰霜，体质豁免减半 | 自身(60尺圆锥) | 否 | 20 s | SRD | false |
| SP-05-CONJURE-ELEMENTAL | 5 | 召唤元素 (Conjure Elemental) | — | — | 召唤一个元素生物作战（**施法时长 1 分钟**），专注维持 | 90 尺 | 是 | 20 s | SRD | false |
| SP-05-CONTACT-OTHER-PLANE | 5 | 接触异界 (Contact Other Plane) | — | — | **禁忌法术**：效果与理智代价以 `11-world 第 1.7 节` 为唯一事实源（施放 −10 理智·事件池；DC 13 感知豁免，失败额外 −5 并获得"战栗"）〔第三十三批 `OPEN-0256` ✅ `ADR-0032`：原 SRD"智力豁免失败受 6d6 心灵伤害并精神失常"效果描述作废留痕，环位 5 环不变〕（**施法时长 1 分钟**） | 自身 | 否 | 20 s | SRD | false |
| SP-05-CONTAGION | 5 | 疫病术 (Contagion) | — | — | **法术攻击**命中后目标中毒并感染一种疾病，体质豁免三次成功才解除 | 接触 | 否 | 20 s | SRD | false |
| SP-05-CREATION | 5 | 创造术 (Creation) | — | — | 用星界物质创造物品（**施法时长 1 分钟**） | 30 尺 | 否 | 20 s | SRD | false |
| SP-05-DISPEL-EVIL-AND-GOOD | 5 | 解除邪恶 (Dispel Evil and Good) | — | — | 自身获得防护：异界生物/亡灵攻击有劣势，可中断其魅惑或将其放逐 | 自身 | 是 | 20 s | SRD | false |
| SP-05-DOMINATE-PERSON | 5 | 支配人类 (Dominate Person) | — | — | 人形生物感知豁免，失败则被你完全控制 | 60 尺 | 是 | 20 s | SRD | false |
| SP-05-DREAM | 5 | 托梦术 (Dream) | 心灵 | 3d6 | **禁忌法术**：效果与理智代价以 `11-world 第 1.7 节` 为唯一事实源（施法者 −5、目标 −5 理智·事件池；DC 12 感知豁免，成功则目标只感知到"被窥视"）〔第三十三批 `OPEN-0256` ✅ `ADR-0032`：原 SRD"噩梦使其无法休息并受伤"效果描述作废留痕，环位 5 环与心灵 3d6 骰面不变〕（**施法时长 1 分钟**） | 特殊 | 否 | 20 s | SRD | false |
| SP-05-FLAME-STRIKE | 5 | 火焰打击 (Flame Strike) | 火焰 + 光耀 | 4d6 + 4d6 | 10 尺半径 40 尺高神圣火柱，敏捷豁免减半 | 60 尺 | 否 | 20 s | SRD | false |
| SP-05-GEAS | 5 | 指示术 (Geas) | — | — | 强迫目标执行或禁止某行为；违抗受 5d10 心灵伤害（**施法时长 1 分钟**） | 60 尺 | 否 | 20 s | SRD | false |
| SP-05-GREATER-RESTORATION | 5 | 高等复原术 (Greater Restoration) | — | — | 解除诅咒/魅惑/石化/属性减值/等级降低等高等负面状态（**材料消耗已取消**；**与 11-world 第 1.1 节「主世界」 NPC 聚落（教堂职能，待细化）"治疗与净化"职能对应**） | 接触 | 否 | 20 s | SRD | false |
| SP-05-HALLOW | 5 | 圣化 (Hallow) | — | — | 使 60 尺半径区域圣化，附加一项永久效果（**施法时长 24 小时；材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-05-HOLD-MONSTER | 5 | 怪物定身术 (Hold Monster) | — | — | 任意生物感知豁免，失败则麻痹（可重豁） | 90 尺 | 是 | 20 s | SRD | false |
| SP-05-INSECT-PLAGUE | 5 | 虫群瘟疫 (Insect Plague) | 穿刺 | 4d10 | 20 尺球形虫群，进入者体质豁免减半；区域变为困难地形 | 300 尺 | 是 | 20 s | SRD | false |
| SP-05-LEGEND-LORE | 5 | 传奇传说 (Legend Lore) | — | — | 得知关于指定人/地/物的重要传说信息（**施法时长 10 分钟；材料消耗已取消**） | 自身 | 否 | 20 s | SRD | false |
| SP-05-MASS-CURE-WOUNDS | 5 | 群体治疗创伤 (Mass Cure Wounds) | — | 治疗 3d8+施法属性 | 30 尺球形内最多 6 个目标恢复 HP | 60 尺 | 否 | 20 s | SRD | false |
| SP-05-MISLEAD | 5 | 误导术 (Mislead) | — | — | 自身隐形，同时生成一个可操控的幻影分身 | 自身 | 是 | 20 s | SRD | false |
| SP-05-MODIFY-MEMORY | 5 | 修改记忆 (Modify Memory) | — | — | 篡改目标最近 1 分钟的记忆（**施法时长 1 分钟；与剧情系统联动候选**） | 30 尺 | 是 | 20 s | SRD | false |
| SP-05-PASSWALL | 5 | 穿墙术 (Passwall) | — | — | 在石质表面开出 5×8 尺通道 | 30 尺 | 否 | 20 s | SRD | false |
| SP-05-PLANAR-BINDING | 5 | 异界绑定 (Planar Binding) | — | — | 绑定异界生物为你服务（**施法时长 1 小时；材料消耗已取消**） | 60 尺 | 否 | 20 s | SRD | false |
| SP-05-RAISE-DEAD | 5 | 死者复活 (Raise Dead) | — | — | 使死亡 10 天内的生物复活，恢复 1 HP 并承受复活惩罚（**施法时长 1 小时；材料消耗已取消**；硬核模式口径已由 `OPEN-0015` ✅ 裁决＝**禁第三层复活手段（含死者复活/复生术/教堂复活）**，与 `11-world 第 6.1 节` 一致；~~原行内裸 [待定]~~ 第三十三批补挂指针） | 接触 | 否 | 20 s | SRD | false |
| SP-05-REINCARNATE | 5 | 转生术 (Reincarnate) | — | — | 使死者以全新躯体复活（**施法时长 1 小时；材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-05-SCRYING | 5 | 探知 (Scrying) | — | — | 通过传感器观察指定生物或地点，感知豁免抵抗（**施法时长 10 分钟；材料消耗已取消**） | 自身 | 是 | 20 s | SRD | false |
| SP-05-SEEMING | 5 | 伪装术 (Seeming) | — | — | 改变任意数量可见生物的外观，魅力豁免 | 30 尺 | 否 | 20 s | SRD | false |
| SP-05-SUMMON-DRAGON | 5 | 召唤巨龙 (Summon Dragon) | — | — | 召唤龙魂形态的生物作战（**施法时长 1 分钟**），专注维持（SRD 5.2 新增） | 60 尺 | 是 | 20 s | SRD | false |
| SP-05-TELEKINESIS | 5 | 心灵遥控 (Telekinesis) | — | — | 以意念移动生物（力量对抗）或物体 | 60 尺 | 是 | 20 s | SRD | false |
| SP-05-TELEPATHIC-BOND | 5 | 心灵链接 (Telepathic Bond) | — | — | 最多 8 个自愿生物建立心灵通讯（**施法时长 1 分钟**） | 30 尺 | 否 | 20 s | SRD | false |
| SP-05-TELEPORTATION-CIRCLE | 5 | 传送法阵 (Teleportation Circle) | — | — | 建立通往指定地点的永久传送阵（**施法时长 1 分钟；材料消耗已取消**；**与 11-world 第 1.1 节「主世界」 村镇/11-world 第 1.3 节「小世界」 地牢入口的交通设计强关联**） | 10 尺 | 否 | 20 s | SRD | false |
| SP-05-TREE-STRIDE | 5 | 树跃术 (Tree Stride) | — | — | 在同种树木之间传送（**与 11-world 第 1.1 节 主世界森林地形关联**） | 自身 | 是 | 20 s | SRD | false |
| SP-05-WALL-OF-FORCE | 5 | 力墙术 (Wall of Force) | — | — | 生成不可摧毁、不可穿透的力场墙 | 120 尺 | 是 | 20 s | SRD | false |
| SP-05-WALL-OF-STONE | 5 | 石墙术 (Wall of Stone) | — | — | 生成实心石墙（可永久化为真实石材） | 120 尺 | 是 | 20 s | SRD | false |

---

#### 4.8.6 六环法术（6th Level —— 本作最高环位）

> **说明**：因职业等级封顶 12 级，**6 环为本作最高法术环位**（满施法者 11 级解锁，12 级按 14-magic 第 4.4 节「法术资源」 表拥有 1 个 6 环法术位）。无 7–9 环内容。

| spell_id | 环位 | 法术名 | 伤害类型 | 法术伤害 | 效果 | 施法距离 | 专注 | 冷却 | ip_status | release_first |
| --- | ------ | -------- | ---------- | --------- | ------ | --------- | ------ | ------ | ------ |---|
| SP-06-BLADE-BARRIER | 6 | 剑刃屏障 (Blade Barrier) | 挥砍 | 6d10 | 生成 100 尺长旋转刀刃墙，穿过者敏捷豁免减半 | 90 尺 | 是 | 20 s | SRD | false |
| SP-06-CHAIN-LIGHTNING | 6 | 连锁闪电 (Chain Lightning) | 闪电 | **10d8** | 主目标受 10d8（敏捷豁免减半），闪电跳跃至最多 3 个次要目标 | 150 尺 | 否 | 20 s | SRD | false |
| SP-06-CIRCLE-OF-DEATH | 6 | 死亡法阵 (Circle of Death) | 黯蚀 | 8d6 | 60 尺球形负能量爆发，体质豁免减半（**材料消耗已取消**） | 150 尺 | 否 | 20 s | SRD | false |
| SP-06-CONJURE-FEY | 6 | 召唤精类 (Conjure Fey) | — | — | 召唤一个精类生物作战（**施法时长 1 分钟**），专注维持 | 90 尺 | 是 | 20 s | SRD | false |
| SP-06-CONTINGENCY | 6 | 应急术 (Contingency) | — | — | 预设一个 5 环及以下法术，在指定条件满足时自动触发（**施法时长 10 分钟；材料消耗已取消**；**本作可用于设计"自动保命"机制**） | 自身 | 否 | 20 s | SRD | false |
| SP-06-CREATE-UNDEAD | 6 | 创造不死生物 (Create Undead) | — | — | 将尸体变为食尸鬼等高等亡灵仆从（**施法时长 1 分钟；材料消耗已取消**） | 10 尺 | 否 | 20 s | SRD | false |
| SP-06-DISINTEGRATE | 6 | 解离术 (Disintegrate) | 力场 | 10d6+40 | **法术攻击**；命中造成伤害，HP 归零则目标**彻底灰飞烟灭**（敏捷豁免减半） | 60 尺 | 否 | 20 s | SRD | false |
| SP-06-EYEBITE | 6 | 目之诅咒 (Eyebite) | — | — | 每轮对一个目标施加睡眠/恐慌/致病效果，感知豁免（**作用于 60 尺内可见目标**） | 自身 | 是 | 20 s | SRD | false |
| SP-06-FIND-THE-PATH | 6 | 寻找捷径 (Find the Path) | — | — | 得知通往指定固定地点的最短路径（**施法时长 1 分钟；材料消耗已取消**；**与 11-world 第 1.1 节「主世界」 情报系统/11-world 第 1.4 节「小世界玩法」 地牢导航关联**） | 自身 | 是 | 20 s | SRD | false |
| SP-06-FLESH-TO-STONE | 6 | 石化术 (Flesh to Stone) | — | — | 目标体质豁免，连续失败三次则永久石化 | 60 尺 | 是 | 20 s | SRD | false |
| SP-06-FORBIDDANCE | 6 | 禁制术 (Forbiddance) | 光耀 | 5d10 / 10d10 | 40000 平方英尺区域禁止传送与跨位面进入；不同阵营者进入受伤（**施法时长 10 分钟；材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-06-FREEZING-SPHERE | 6 | 冰封球 (Freezing Sphere) | 寒冷 | 10d6 | 60 尺球形冰霜爆发，体质豁免减半；亦可延迟触发 | 300 尺 | 否 | 20 s | SRD | false |
| SP-06-GLOBE-OF-INVULNERABILITY | 6 | 免疫法球 (Globe of Invulnerability) | — | — | 10 尺半径结界，5 环及以下法术无法影响内部（**材料消耗已取消**） | 自身(10尺) | 是 | 20 s | SRD | false |
| SP-06-GUARDS-AND-WARDS | 6 | 守卫与结界 (Guards and Wards) | — | — | 使 2500 平方英尺区域布满防护法术（**施法时长 10 分钟；材料消耗已取消**；**与 21-building 第 4 节「设施总表」 基地防御建造强关联**） | 接触 | 否 | 20 s | SRD | false |
| SP-06-HARM | 6 | 伤害术 (Harm) | 黯蚀 | **14d6** | 释放疫病能量，体质豁免失败受 14d6 黯蚀、成功减半；**伤害无法将目标 HP 降至 1 以下**；对亡灵与构装体无效（因"无法降至 1 以下"，此法术不能直接致死） | 60 尺 | 否 | 20 s | SRD | false |
| SP-06-HEAL | 6 | 治疗术 (Heal) | — | **治疗 70** | 恢复 70 HP，并解除目盲、耳聋与所有疾病 | 60 尺 | 否 | 20 s | SRD | false |
| SP-06-HEROES-FEAST | 6 | 英雄盛宴 (Heroes' Feast) | — | — | 最多 12 个目标：免疫毒素与恐惧、感知豁免优势、HP 上限 +2d10（**施法时长 10 分钟；材料消耗已取消**；**与 11-world 第 1.1 节「主世界」 NPC 聚落（酒馆职能，待细化）"食物 Buff"职能对应**） | 30 尺 | 否 | 20 s | SRD | false |
| SP-06-INSTANT-SUMMONS | 6 | 即时召唤 (Instant Summons) | — | — | 召唤一件预先标记的物品到你手中（**材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-06-IRRESISTIBLE-DANCE | 6 | 不可抗拒之舞 (Irresistible Dance) | — | — | 目标无法控制地起舞：攻击有劣势、敏捷豁免自动失败、无法移动（感知豁免结束） | 30 尺 | 是 | 20 s | SRD | false |
| SP-06-MAGIC-JAR | 6 | 魔魂壶 (Magic Jar) | — | — | **禁忌法术**：效果与理智代价以 `11-world 第 1.7 节` 为唯一事实源（每次换位 −10 理智·战斗池；每完成一次占据额外 −15，被占据者 DC 15 魅力豁免）〔第三十三批 `OPEN-0256` ✅ `ADR-0032`：环位 6 环不变，原"剧情潜力"注记作废留痕〕（**材料消耗已取消**） | 自身 | 否 | 20 s | SRD | false |
| SP-06-MASS-SUGGESTION | 6 | 群体暗示 (Mass Suggestion) | — | — | 对最多 12 个生物施加暗示，感知豁免（**材料消耗已取消**） | 60 尺 | 否 | 20 s | SRD | false |
| SP-06-MOVE-EARTH | 6 | 移土术 (Move Earth) | — | — | 重塑 40 尺方方的泥土/沙石地形（**与 21-building 第 91.1 节「建造模块」/11-world 第 1.1 节「主世界」 地形改造关联**） | 120 尺 | 是 | 20 s | SRD | false |
| SP-06-PLANAR-ALLY | 6 | 异界盟友 (Planar Ally) | — | — | 请求异界生物协助，需支付报酬（**施法时长 10 分钟；与 11-world 第 1.1 节「主世界」 NPC 聚落（教堂职能，待细化）宗教任务链关联**） | 60 尺 | 否 | 20 s | SRD | false |
| SP-06-PROGRAMMED-ILLUSION | 6 | 预设幻影 (Programmed Illusion) | — | — | 预设一个在条件触发时出现的 30 尺立方幻象（**材料消耗已取消**） | 120 尺 | 否 | 20 s | SRD | false |
| SP-06-SUNBEAM | 6 | 日光束 (Sunbeam) | 光耀 | 6d8 | 60 尺线状强光，体质豁免减半并目盲；每轮可重复触发 | 自身(60尺线) | 是 | 20 s | SRD | false |
| SP-06-TRANSPORT-VIA-PLANTS | 6 | 植物传送 (Transport via Plants) | — | — | 在两株同种植物之间建立传送通道 | 10 尺 | 否 | 20 s | SRD | false |
| SP-06-TRUE-SEEING | 6 | 真实目光 (True Seeing) | — | — | 目标获得 120 尺真实视觉：看穿幻象、隐形、位面（**材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-06-WALL-OF-ICE | 6 | 冰墙术 (Wall of Ice) | 寒冷 | 10d6（穿墙） | 生成冰墙，穿过者敏捷豁免减半并受伤 | 120 尺 | 是 | 20 s | SRD | false |
| SP-06-WALL-OF-THORNS | 6 | 荆棘墙 (Wall of Thorns) | 穿刺 | 7d8 | 生成荆棘墙阻挡移动，穿过者敏捷豁免减半 | 120 尺 | 是 | 20 s | SRD | false |
| SP-06-WIND-WALK | 6 | 风行术 (Wind Walk) | — | — | 最多 10 个目标化为气态高速飞行（**施法时长 1 分钟**） | 30 尺 | 否 | 20 s | SRD | false |
| SP-06-WORD-OF-RECALL | 6 | 召回术 (Word of Recall) | — | — | 自身与最多 5 个自愿生物瞬移至预设圣所（**与 11-world 第 1.1 节「主世界」 NPC 聚落（教堂职能，待细化）"存档/重生点"机制天然契合**） | 5 尺 | 否 | 20 s | SRD | false |
