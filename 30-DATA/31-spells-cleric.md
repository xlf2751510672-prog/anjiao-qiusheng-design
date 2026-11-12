# 31-spells-cleric · 牧师神术总表（0–6 环，86 条）

> 状态：`[已迁入]` **阶段二 第二批**（2026-11-09）
> 来源：母文档 v1.7 第 4.9 章（源行 1162–1338），**逐字复制，零内容改写**
> 条数口径（源稿 第 4.9.8 节「牧师神术统计与职业平衡参考」）：戏法 6 · 1 环 15 · 2 环 17 · 3 环 17 · 4 环 9 · 5 环 13 · 6 环 9 = **86 条**
> ⚠ **不重复计入** 1–6 环主表的 257 条：本节是 31-spells-cantrip 第 4.7 节「戏法总表」/31-spells-lv1-3 第 4.8 节「法术总表」 主表的**职业视图**（同一法术的另一视角），非新增条目。
│ 列契约：`30-SCHEMA.md` 的 `TAB-SPELLS` 段 ｜ 规则本体（豁免/专注/法术位/冷却/升环）归 `10-CORE/14-magic`
│ 版权口径唯一依据：`14-magic` 14-magic 第 4.1 节「法术机制」（只使用 SRD 5.2.1，CC-BY-4.0，需署名）；决策见 `ADR-0008`
│ 纪律：**只搬值不搬理由**（R9）· 不复述规则数值（R1）· 表内引用已 ID 化（R2，2026-11-12 数据层欠账批 A6）：首列 `spell_id` 为行 ID，牧师视图「详见」列改引行 ID

---

### 4.9 牧师神术总表（Cleric Spell List）[已定]

> **说明**：
> - 本表为 **DnD 牧师（Cleric）职业可用法术的完整清单**，仅收录 **0–6 环**（12 级封顶）；
> - 施法属性 = **感知 (WIS)**；熟练豁免 = **感知、魅力**；生命骰 = **d8（固定值 5）**；
> - 所有条目均**不需要 V/S/M 成分**（14-magic 第 4.1 节「法术机制」），冷却遵循 14-magic 第 4.5 节「法术冷却」（戏法全局 2 秒、1–6 环单法术独立 20 秒）；
> - 本表为 31-spells-cantrip 第 4.7 节「戏法总表」 / 31-spells-lv1-3 第 4.8 节「法术总表」 总表的**职业视图**：数值、效果与版权判定以总表为准，此处不重复填写，仅补充「牧师专属」标记；
> - **牧师神术的完整规则细节（伤害骰、豁免类型、效果文本）请直接查阅 31-spells-cantrip 第 4.7 节「戏法总表」 / 31-spells-lv1-3 第 4.8 节「法术总表」 对应条目**。

#### 4.9.1 牧师戏法（0 环）

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/效果 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-00-GUIDANCE | 0 | 神导术 (Guidance) | 预言 | — | 目标一次属性检定 +1d4 | 接触 | 是 | 2 s | SRD | TAB-SPELLS.SP-00-GUIDANCE |
| SP-00-LIGHT | 0 | 光亮术 (Light) | 塑能 | — | 物体发出 20 尺明亮光照 | 接触 | 否 | 2 s | SRD | TAB-SPELLS.SP-00-LIGHT |
| SP-00-MENDING | 0 | 修复术 (Mending) | 变化 | — | 修复物品单处破损 | 接触 | 否 | 2 s | SRD | TAB-SPELLS.SP-00-MENDING |
| SP-00-RESISTANCE | 0 | 抵抗术 (Resistance) | 防护 | — | 目标一次豁免检定 +1d4 | 接触 | 是 | 2 s | SRD | TAB-SPELLS.SP-00-RESISTANCE |
| SP-00-SACRED-FLAME | 0 | 圣焰术 (Sacred Flame) | 塑能 | 光耀 | 1d8，敏捷豁免，**无视掩蔽** | 60 尺 | 否 | 2 s | SRD | TAB-SPELLS.SP-00-SACRED-FLAME |
| SP-00-THAUMATURGY | 0 | 奇术 (Thaumaturgy) | 变化 | — | 制造小型神迹（声音/火焰/震动/外貌） | 30 尺 | 否 | 2 s | SRD | TAB-SPELLS.SP-00-THAUMATURGY |

> 牧师共 **6 个**可用戏法（原 7 个中的「安抚濒死者」因无濒死机制已删除，31-spells-cantrip 第 4.7 节「戏法总表」 对应处理），其中圣焰术、奇术为牧师独有于 SRD 戏法列表。

#### 4.9.2 牧师一环神术

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/治疗 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-01-BANE | 1 | 灾祸 (Bane) | 惑控 | — | 目标攻击与豁免 −1d4（魅力豁免） | 30 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-BANE |
| SP-01-BLESS | 1 | 祝福 (Bless) | 惑控 | — | 目标攻击与豁免 +1d4 | 30 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-BLESS |
| SP-01-COMMAND | 1 | 命令术 (Command) | 惑控 | — | 一词命令（感知豁免） | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-COMMAND |
| SP-01-CURE-WOUNDS | 1 | 治疗创伤 (Cure Wounds) | 防护 | — | 治疗 1d8+感知调整值 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-CURE-WOUNDS |
| SP-01-DETECT-EVIL-AND-GOOD | 1 | 侦测善恶 (Detect Evil and Good) | 预言 | — | 感知 30 尺内异界生物/亡灵 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-DETECT-EVIL-AND-GOOD |
| SP-01-DETECT-MAGIC | 1 | 侦测魔法 (Detect Magic) | 预言 | — | 感知 30 尺内魔法与学派 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-DETECT-MAGIC |
| SP-01-DETECT-POISON-AND-DISEASE | 1 | 侦测毒素与疾病 (Detect Poison and Disease) | 预言 | — | 感知 30 尺内毒素与疾病 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-DETECT-POISON-AND-DISEASE |
| SP-01-GUIDING-BOLT | 1 | 曳光弹 (Guiding Bolt) | 塑能 | 光耀 | 4d6（法术攻击），后续攻击获得优势 | 120 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-GUIDING-BOLT |
| SP-01-HEALING-WORD | 1 | 治疗真言 (Healing Word) | 防护 | — | 治疗 1d4+感知调整值 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-HEALING-WORD |
| SP-01-INFLICT-WOUNDS | 1 | 致伤术 (Inflict Wounds) | 死灵 | 黯蚀 | 3d10（近战法术攻击） | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-INFLICT-WOUNDS |
| SP-01-PROTECTION-FROM-EVIL-AND-GOOD | 1 | 防护邪恶 (Protection from Evil and Good) | 防护 | — | 目标获得异界生物/亡灵防护 | 接触 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-PROTECTION-FROM-EVIL-AND-GOOD |
| SP-01-PURIFY-FOOD-AND-DRINK | 1 | 净化食物 (Purify Food and Drink) | 变化 | — | 净化 5 尺半径内食物与水 | 10 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-PURIFY-FOOD-AND-DRINK |
| SP-01-SANCTUARY | 1 | 圣所术 (Sanctuary) | 防护 | — | 攻击目标者需感知豁免，失败则必须改换目标 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-SANCTUARY |
| SP-01-SHIELD-OF-FAITH | 1 | 信仰护盾 (Shield of Faith) | 防护 | — | 目标 AC +2 | 60 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-01-SHIELD-OF-FAITH |
| SP-01-CREATE-OR-DESTROY-WATER | 1 | 创造或摧毁水 (Create or Destroy Water) | 变化 | — | 创造或摧毁最多 10 加仑水 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-01-CREATE-OR-DESTROY-WATER |

> **说明**：牧师一环神术与 31-spells-lv1-3 第 4.8.1 节 一环法术总表完全对应，全部 15 个条目均为 ✅ SRD 内容。其中「圣所术」「曳光弹」「致伤术」「创造或摧毁水」为牧师高频核心神术。

#### 4.9.3 牧师二环神术

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/治疗 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-02-AID | 2 | 援助 (Aid) | 防护 | — | HP 上限 +5（最多 3 目标） | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-AID |
| SP-02-AUGURY | 2 | 占卜 (Augury) | 预言 | — | 获得行动预兆 | 自身 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-AUGURY |
| SP-02-BLINDNESS-DEAFNESS | 2 | 目盲/耳聋 (Blindness/Deafness) | 变化 | — | 体质豁免，失败则目盲或耳聋 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-BLINDNESS-DEAFNESS |
| SP-02-CALM-EMOTIONS | 2 | 安定心神 (Calm Emotions) | 惑控 | — | 压制群体敌意（魅力豁免） | 60 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-02-CALM-EMOTIONS |
| SP-02-CONTINUAL-FLAME | 2 | 持续火焰 (Continual Flame) | 塑能 | — | 永久无热火焰光源 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-CONTINUAL-FLAME |
| SP-02-ENHANCE-ABILITY | 2 | 强化属性 (Enhance Ability) | 变化 | — | 指定属性检定优势 | 接触 | 是 | 20 s | SRD | TAB-SPELLS.SP-02-ENHANCE-ABILITY |
| SP-02-FIND-TRAPS | 2 | 寻找陷阱 (Find Traps) | 预言 | — | 感知 120 尺内陷阱 | 120 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-FIND-TRAPS |
| SP-02-GENTLE-REPOSE | 2 | 温和安息 (Gentle Repose) | 死灵 | — | 遗体停止腐化 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-GENTLE-REPOSE |
| SP-02-HOLD-PERSON | 2 | 人类定身术 (Hold Person) | 惑控 | — | 感知豁免，失败则麻痹 | 60 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-02-HOLD-PERSON |
| SP-02-LESSER-RESTORATION | 2 | 次级复原术 (Lesser Restoration) | 防护 | — | 解除一个疾病或状态 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-LESSER-RESTORATION |
| SP-02-LOCATE-OBJECT | 2 | 定位物件 (Locate Object) | 预言 | — | 感知 1000 尺内物件方向 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-02-LOCATE-OBJECT |
| SP-02-PRAYER-OF-HEALING | 2 | 治疗祷言 (Prayer of Healing) | 防护 | — | 治疗 2d8+感知调整值（最多 6 目标，10 分钟） | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-PRAYER-OF-HEALING |
| SP-02-PROTECTION-FROM-POISON | 2 | 防护毒素 (Protection from Poison) | 防护 | — | 中和毒素并给予豁免优势 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-PROTECTION-FROM-POISON |
| SP-02-SILENCE | 2 | 沉默术 (Silence) | 幻术 | — | 20 尺球形范围内**直接禁止施法（禁魔效果）**（v1.6 改版，详见 14-magic 第 4.1 节「法术机制」） | 120 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-02-SILENCE |
| SP-02-SPIRITUAL-WEAPON | 2 | 灵体武器 (Spiritual Weapon) | 塑能 | 力场 | 1d8+感知调整值（法术攻击） | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-SPIRITUAL-WEAPON |
| SP-02-WARDING-BOND | 2 | 守护纽带 (Warding Bond) | 防护 | — | 联结分担伤害，目标 AC 与豁免 +1 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-WARDING-BOND |
| SP-02-ZONE-OF-TRUTH | 2 | 真言领域 (Zone of Truth) | 惑控 | — | 15 尺球形内无法说谎 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-02-ZONE-OF-TRUTH |

#### 4.9.4 牧师三环神术

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/治疗 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-03-ANIMATE-DEAD | 3 | 操纵死灵 (Animate Dead) | 死灵 | — | 生成骷髅/僵尸仆从 | 10 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-ANIMATE-DEAD |
| SP-03-BEACON-OF-HOPE | 3 | 希望信标 (Beacon of Hope) | 防护 | — | 感知豁免优势、治疗量最大化 | 30 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-03-BEACON-OF-HOPE |
| SP-03-BESTOW-CURSE | 3 | 降咒 (Bestow Curse) | 死灵 | — | 四种诅咒之一（感知豁免） | 接触 | 是 | 20 s | SRD | TAB-SPELLS.SP-03-BESTOW-CURSE |
| SP-03-CLAIRVOYANCE | 3 | 千里眼 (Clairvoyance) | 预言 | — | 生成隐形传感器观察 | 1 英里 | 是 | 20 s | SRD | TAB-SPELLS.SP-03-CLAIRVOYANCE |
| SP-03-CREATE-FOOD-AND-WATER | 3 | 创造食物与水 (Create Food and Water) | 咒法 | — | 供 15 人一天的食物与 30 加仑水 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-CREATE-FOOD-AND-WATER |
| SP-03-DAYLIGHT | 3 | 昼明术 (Daylight) | 塑能 | — | 60 尺球形明亮光照 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-DAYLIGHT |
| SP-03-DISPEL-MAGIC | 3 | 解除魔法 (Dispel Magic) | 防护 | — | 结束 3 环及以下法术 | 120 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-DISPEL-MAGIC |
| SP-03-GLYPH-OF-WARDING | 3 | 守护印记 (Glyph of Warding) | 防护 | 自选 | 5d8 或存储法术（1 小时施法） | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-GLYPH-OF-WARDING |
| SP-03-MAGIC-CIRCLE | 3 | 魔法法阵 (Magic Circle) | 防护 | — | 禁制指定类型生物 | 10 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-MAGIC-CIRCLE |
| SP-03-MASS-HEALING-WORD | 3 | 群体治疗真言 (Mass Healing Word) | 防护 | — | 治疗 1d4+感知调整值（最多 6 目标） | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-MASS-HEALING-WORD |
| SP-03-MELD-INTO-STONE | 3 | 融身入石 (Meld into Stone) | 变化 | — | 融入石材隐藏 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-MELD-INTO-STONE |
| SP-03-REMOVE-CURSE | 3 | 移除诅咒 (Remove Curse) | 防护 | — | 解除所有诅咒 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-REMOVE-CURSE |
| SP-03-REVIVIFY | 3 | 复生术 (Revivify) | 死灵 | — | 死亡 1 分钟内以 1 HP 复活 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-REVIVIFY |
| SP-03-SENDING | 3 | 传讯术 (Sending) | 预言 | — | 跨位面传送 25 字讯息 | 无限 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-SENDING |
| SP-03-SPIRIT-GUARDIANS | 3 | **精魂守卫 (Spirit Guardians)** | 咒法 | 光耀 / 黯蚀 | **3d8**，感知豁免减半（15 尺半径） | 自身(15尺) | 是 | 20 s | SRD | TAB-SPELLS.SP-03-SPIRIT-GUARDIANS |
| SP-03-TONGUES | 3 | 通晓语言（高阶）(Tongues) | 预言 | — | 理解并使用任意语言 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-TONGUES |
| SP-03-WATER-WALK | 3 | 水面行走 (Water Walk) | 变化 | — | 最多 10 目标可液面行走 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-03-WATER-WALK |

> **牧师三环核心**：**精魂守卫**是牧师的标志性持续输出法术 —— 15 尺半径光环内每轮 3d8，配合其重甲（板甲 AC 18）可形成"贴身碾压"打法。建议作为牧师 Build 的核心能力进行专门平衡。

#### 4.9.5 牧师四环神术

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/治疗 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-04-AURA-OF-LIFE | 4 | 生命灵光 (Aura of Life) | 防护 | — | 30 尺光环黯蚀抗性（**HP 归零恢复效果已失效**，需改造） | 自身(30尺) | 是 | 20 s | SRD | TAB-SPELLS.SP-04-AURA-OF-LIFE |
| SP-04-BANISHMENT | 4 | 放逐术 (Banishment) | 防护 | — | 魅力豁免，失败则被送走 | 60 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-04-BANISHMENT |
| SP-04-CONTROL-WATER | 4 | 操控水位 (Control Water) | 变化 | 钝击 | 控制水体形态 | 300 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-04-CONTROL-WATER |
| SP-04-DEATH-WARD | 4 | **防死结界 (Death Ward)** | 防护 | — | HP 首次归零时改为 1 HP | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-04-DEATH-WARD |
| SP-04-DIVINATION | 4 | 预言术 (Divination) | 预言 | — | 获得具体事件预兆 | 自身 | 否 | 20 s | SRD | TAB-SPELLS.SP-04-DIVINATION |
| SP-04-FREEDOM-OF-MOVEMENT | 4 | 行动自如 (Freedom of Movement) | 防护 | — | 免疫困难地形、麻痹与受困 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-04-FREEDOM-OF-MOVEMENT |
| SP-04-GUARDIAN-OF-FAITH | 4 | 信仰守卫 (Guardian of Faith) | 咒法 | 光耀 | 20（累计上限），敏捷豁免 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-04-GUARDIAN-OF-FAITH |
| SP-04-LOCATE-CREATURE | 4 | 定位生物 (Locate Creature) | 预言 | — | 感知 1000 尺内生物 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-04-LOCATE-CREATURE |
| SP-04-STONE-SHAPE | 4 | 塑石术 (Stone Shape) | 变化 | — | 将石材塑形 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-04-STONE-SHAPE |

> **牧师四环核心**：**防死结界 (Death Ward)** 在「HP 归零即死」规则下价值极高 —— 它是**唯一能在 HP 归零瞬间挽救生命**的法术（不同于复生术的事后复活）。建议将其作为牧师职业的核心卖点，并对冷却/法术位消耗做专门平衡（`[待定]`，见 第 7.1 章 T21）。

#### 4.9.6 牧师五环神术

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/治疗 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-05-COMMUNE | 5 | 通神术 (Commune) | 预言 | — | 向神询问 3 个是/否问题 | 自身 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-COMMUNE |
| SP-05-CONTAGION | 5 | 疫病术 (Contagion) | 死灵 | — | 法术攻击命中后感染疾病 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-CONTAGION |
| SP-05-DISPEL-EVIL-AND-GOOD | 5 | 解除邪恶 (Dispel Evil and Good) | 防护 | — | 防护并放逐异界生物/亡灵 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-05-DISPEL-EVIL-AND-GOOD |
| SP-05-FLAME-STRIKE | 5 | **火焰打击 (Flame Strike)** | 塑能 | 火焰 + 光耀 | **4d6 + 4d6**，敏捷豁免减半 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-FLAME-STRIKE |
| SP-05-GEAS | 5 | 指示术 (Geas) | 惑控 | — | 强迫执行或禁止某行为 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-GEAS |
| SP-05-GREATER-RESTORATION | 5 | 高等复原术 (Greater Restoration) | 防护 | — | 解除高等负面状态 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-GREATER-RESTORATION |
| SP-05-HALLOW | 5 | 圣化 (Hallow) | 防护 | — | 60 尺半径永久圣化区域 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-HALLOW |
| SP-05-INSECT-PLAGUE | 5 | 虫群瘟疫 (Insect Plague) | 咒法 | 穿刺 | 4d10，体质豁免减半 | 300 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-05-INSECT-PLAGUE |
| SP-05-LEGEND-LORE | 5 | 传奇传说 (Legend Lore) | 预言 | — | 得知重要传说信息 | 自身 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-LEGEND-LORE |
| SP-05-MASS-CURE-WOUNDS | 5 | 群体治疗创伤 (Mass Cure Wounds) | 防护 | — | 治疗 3d8+感知调整值（最多 6 目标） | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-MASS-CURE-WOUNDS |
| SP-05-PLANAR-BINDING | 5 | 异界绑定 (Planar Binding) | 防护 | — | 绑定异界生物服务 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-PLANAR-BINDING |
| SP-05-RAISE-DEAD | 5 | 死者复活 (Raise Dead) | 死灵 | — | 死亡 10 天内复活（1 小时施法） | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-05-RAISE-DEAD |
| SP-05-SCRYING | 5 | 探知 (Scrying) | 预言 | — | 观察指定生物或地点 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-05-SCRYING |

> **牧师五环核心**：**火焰打击 (Flame Strike)** 是牧师的主力范围伤害（4d6 火焰 + 4d6 光耀，双伤害类型使其难以被单一抗性完全免疫）。

#### 4.9.7 牧师六环神术（本作最高环位）

| spell_id | 环位 | 神术名 | 学派 | 伤害类型 | 伤害/治疗 | 施法距离 | 专注 | 冷却 | ip_status | 详见 |
| --- | ------ | -------- | ------ | ---------- | ---------- | --------- | ------ | ------ | ------ | ------ |
| SP-06-BLADE-BARRIER | 6 | 剑刃屏障 (Blade Barrier) | 塑能 | 挥砍 | 6d10，敏捷豁免减半 | 90 尺 | 是 | 20 s | SRD | TAB-SPELLS.SP-06-BLADE-BARRIER |
| SP-06-FIND-THE-PATH | 6 | 寻找捷径 (Find the Path) | 预言 | — | 得知通往指定地点最短路径 | 自身 | 是 | 20 s | SRD | TAB-SPELLS.SP-06-FIND-THE-PATH |
| SP-06-FORBIDDANCE | 6 | 禁制术 (Forbiddance) | 防护 | 光耀 | 5d10 / 10d10，区域禁止传送 | 接触 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-FORBIDDANCE |
| SP-06-HARM | 6 | **伤害术 (Harm)** | 死灵 | 黯蚀 | **14d6**，体质豁免减半 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-HARM |
| SP-06-HEAL | 6 | **治疗术 (Heal)** | 塑能 | — | **治疗 70**，并解除目盲/耳聋/疾病 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-HEAL |
| SP-06-HEROES-FEAST | 6 | 英雄盛宴 (Heroes' Feast) | 咒法 | — | 12 目标免疫毒素恐惧、HP 上限 +2d10 | 30 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-HEROES-FEAST |
| SP-06-PLANAR-ALLY | 6 | 异界盟友 (Planar Ally) | 咒法 | — | 请求异界生物协助 | 60 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-PLANAR-ALLY |
| SP-06-CREATE-UNDEAD | 6 | 创造不死生物 (Create Undead) | 死灵 | — | 生成食尸鬼等高等亡灵 | 10 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-CREATE-UNDEAD |
| SP-06-WORD-OF-RECALL | 6 | 召回术 (Word of Recall) | 咒法 | — | 瞬移至预设圣所（最多 5 同伴） | 5 尺 | 否 | 20 s | SRD | TAB-SPELLS.SP-06-WORD-OF-RECALL |

> **牧师六环核心**：**治疗术 (Heal)** 固定治疗 70 HP（无骰子波动）+ 清除全部目盲/耳聋/疾病，是全游戏最强单体治疗；**伤害术 (Harm)** 的 14d6（均值 49）是最强单体黯蚀输出。**召回术**与 11-world 第 1.1 节「主世界」 NPC 聚落（教堂职能，待细化）"存档/重生点"机制天然契合，建议作为教堂复活功能的法术载体。

#### 4.9.8 牧师神术统计与职业平衡参考

> **v1.7 版权核查结论** [已验证]：对 第 4.9.1 节「牧师戏法」–第 4.9.7 节「牧师六环神术」 七张牧师表逐行核查版权列，**86 行全部为 ✅（SRD 5.2.1 收录），不存在 ⚠️ 或 ❓ 行**，因此本轮牧师神术**实际删除 0 条**。原「其中 ⚠️ 需授权」列按基线要求保留结构并置 0（便于后续若扩展牧师表时复用同一统计口径）。

| 环位 | 可用神术数量 | 其中 ✅ SRD 可用 | 本轮删除（原需授权/存疑） | 核心输出法术 | 核心治疗/防护法术 |
|------|------------|----------------|--------------------------|-------------|-----------------|
| 0（戏法） | 6 | 6 | 0 | 圣焰术 | 神导术、抵抗术 |
| 1 环 | 15 | 15 | 0 | 曳光弹、致伤术 | 治疗创伤、信仰护盾、圣所术 |
| 2 环 | 17 | 17 | 0 | 灵体武器 | 援助、次级复原术、守护纽带 |
| 3 环 | 17 | 17 | 0 | **精魂守卫** | 群体治疗真言、复生术 |
| 4 环 | 9 | 9 | 0 | 信仰守卫 | **防死结界**、放逐术 |
| 5 环 | 13 | 13 | 0 | **火焰打击**、虫群瘟疫 | 群体治疗创伤、高等复原术、死者复活 |
| 6 环 | 9 | 9 | 0 | **伤害术**、剑刃屏障 | **治疗术**、英雄盛宴、召回术 |
| **合计** | **86** | **86** | **0** | — | — |

> **重要结论**：**牧师全部可用神术（86 个）均收录于 SRD 5.2.1，版权列全为 ✅，无需任何授权即可使用**（仅需按 CC-BY-4.0 署名）。这对本作是极有利的条件——意味着如果后续选择牧师，其法术体系**零法务成本**即可完整实装。
>
> **牧师职业定位小结**（[参考DnD 5e] + 本作观察）：
> - **施法属性**：感知 (WIS)；**熟练豁免**：感知、魅力；**生命骰**：d8（固定值 5）；
> - **护甲熟练**：轻甲、中甲、盾（部分子职可获重甲）；
> - **能力特征**：兼具强力治疗（治疗术 70 / 群体治疗创伤）、强力单体输出（伤害术 14d6）、强力持续范围输出（精魂守卫 3d8/轮）与独特保命手段（防死结界）；
> - **v1.7 删除后的引用替换说明** [已定]：牧师表未受本轮删除影响（无 ⚠️/❓ 行）。牧师若需"恐惧/缴械/单体驱散"这类原先由非 SRD 法术提供的效果，一律改用下表 SRD 内替代，禁止引用已删条目：
>
> | 原需求（非 SRD 已删） | SRD 内替代 | 环位 |
> |---------------------|-----------|------|
> | 引发恐惧 (Cause Fear) 单体恐惧 | **恐惧术 (Fear)**（3 环，30 尺圆锥感知豁免）；单体型需求用**命令术 (Command)** 的"逃（Flee）"一词命令（1 环） | 3 / 1 |
> | 决斗强制 (Compelled Duel) 拉怪 | **妖火 (Faerie Fire)**（1 环，对其攻击取优势以引导集火）或**灵体武器 (Spiritual Weapon)**（2 环，占用敌人注意力） | 1 / 2 |
> | 活力光环 (Aura of Vitality) 光环内持续治疗 | **治疗真言 (Healing Word)**（1 环）+ **群体治疗真言 (Mass Healing Word)**（3 环）轮换，或**希望信标 (Beacon of Hope)**（3 环）放大治疗量 | 1 / 3 / 3 |
> | 纯洁光环 (Aura of Purity) 免疫疾病毒素 | **防护毒素 (Protection from Poison)**（2 环）+ **次级复原术 (Lesser Restoration)**（2 环）+ 高等复原术（5 环） | 2 / 5 |
> | 毁灭之浪 (Destructive Wave) 范围爆发 | **圣焰术 (Sacred Flame)** 戏法 + **火焰打击 (Flame Strike)**（5 环）作为爆发替代 | 0 / 5 |
> | 元素武器 (Elemental Weapon) 武器附元素 | **魔法武器 (Magic Weapon)**（2 环，+1）或**神恩 (Divine Favor)**（1 环，+1d4 光耀）、**至圣斩 (Divine Smite)**（1 环） | 2 / 1 |
> | 治疗精魂 (Healing Spirit) 可移动治疗 | **灵体武器**的"可移动友方单位"结构 + **治疗祷言 (Prayer of Healing)**（2 环，10 分钟施法） | 2 |
>
> - **本作规则下的特殊价值**：在"HP 归零即死、无濒死机制"的新规则下，牧师的**防死结界**与**复生术/死者复活**构成了本作唯一的生命保障链条，与 11-world 第 1.1 节「主世界」 NPC 聚落（教堂职能，待细化）复活功能、11-world 第 1.4 节「小世界玩法」 地牢生命险共同组成三层容错体系（**硬核模式下第三层整体禁用，详见 11-world 第 6.1 节「游戏结束与难度」**）。
