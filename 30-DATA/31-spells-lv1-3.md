# 31-spells-lv1-3 · 法术总表 1–3 环（154 条）

> 状态：`[已迁入]` **阶段二 第二批**（2026-11-09）
> 来源：母文档 v1.7 第 4.8 章 章首导语 + 第 4.8.1–4.8.3 章（源行 820–1020），**逐字复制，零内容改写**
> 条数口径（源稿 第 8.7 章 统计）：1 环 57 · 2 环 56 · 3 环 41 = **154 条**，均为 SRD 5.2.1
│ 列契约：`30-SCHEMA.md` 的 `TAB-SPELLS` 段 ｜ 规则本体（豁免/专注/法术位/冷却/升环）归 `10-CORE/14-magic`
│ 版权口径唯一依据：`14-magic` 14-magic 第 4.1 节「法术机制」（只使用 SRD 5.2.1，CC-BY-4.0，需署名）；决策见 `ADR-0008`
│ 纪律：**只搬值不搬理由**（R9）· 不复述规则数值（R1）· 表内引用已 ID 化（R2，2026-11-12 数据层欠账批 A6）：首列 `spell_id` 为行 ID，牧师视图「详见」列改引行 ID

---

### 4.8 法术总表（1–6 环）[已定]

> **表头说明**：
>
> | 列名 | 含义 |
> |------|------|
> | 环位 | 1–6 环（12 级封顶，无 7–9 环） |
> | 法术名 | 中文名 + 英文原名 |
> | 伤害类型 | 采用 13-combat 第 3.4 节「伤害类型与抗性」 的 13 种标准命名；无伤害记「—」 |
> | 法术伤害 | 基础伤害骰（不含施法属性加成）；治疗记「治疗 X」 |
> | 效果 | 法术机制概述（按无成分、无动作经济改写） |
> | 施法距离 | 英尺（1 英尺 = 0.3048 米） |
> | 专注 | 是/否（规则见 14-magic 第 4.3 节「专注」） |
> | 冷却 | **单法术独立冷却 20 秒**（14-magic 第 4.5 节「法术冷却」）；施放后该法术自身进入 20 秒冷却，其他法术不受影响；另有 2 秒动作速度节流（见 14-magic 第 4.5 节「法术冷却」/14-magic 第 4.6 节「法术升环与施法节奏」） |
> | 版权 | **v1.7 二态图例**：✅ = SRD 5.2.1 收录（CC-BY-4.0，可用，需署名）；需授权 / 存疑条目 = **已删除，不在本表出现**（留痕见附录C） |
>
> **判定/豁免约定**：标注「法术攻击」= d20 + 熟练 + 施法属性调整值 ≥ 目标 AC；标注「X 豁免」= 目标掷 d20 + X 属性调整值 ≥ 施法者 DC（DC 公式见 14-magic 第 4.2 节「法术豁免」）。
>
> **已统一删除的字段**：成分（V/S/M）（14-magic 第 4.1 节「法术机制」 施法无需任何成分）、高环施法（14-magic 第 4.6 节「法术升环与施法节奏」 不采用升环机制）。
>
> **材料消耗说明**：原 DnD 需消耗金币材料的法术，**一律取消材料消耗**，仅保留施法时长，具体条目已在「效果」列标注「(材料消耗已取消)」。
>
> **标注说明**：标注「触发类」的法术 = 反应类法术（护盾术、反制法术、羽落术等），各自独立 20 秒冷却、无动作速度限制（13-combat 第 2.3 节「战斗机制」 / 14-magic 第 4.5 节「法术冷却」）。

---

#### 4.8.1 一环法术（1st Level）

| spell_id | 环位 | 法术名 | 伤害类型 | 法术伤害 | 效果 | 施法距离 | 专注 | 冷却 | ip_status | release_first |
| --- | ------ | -------- | ---------- | --------- | ------ | --------- | ------ | ------ | ------ |---|
| SP-01-ALARM | 1 | 警报 (Alarm) | — | — | 在门/窗/区域设置警报，触发时发出铃声或向你发送心灵提示 | 30 尺 | 否 | 20 s | SRD | false |
| SP-01-ANIMAL-FRIENDSHIP | 1 | 动物友谊 (Animal Friendship) | — | — | 野兽需感知豁免，失败则被你魅惑 | 30 尺 | 否 | 20 s | SRD | false |
| SP-01-BANE | 1 | 灾祸 (Bane) | — | — | 最多 3 个生物的魅力豁免，失败则其攻击检定与豁免检定 −1d4 | 30 尺 | 是 | 20 s | SRD | false |
| SP-01-BLESS | 1 | 祝福 (Bless) | — | — | 最多 3 个生物的攻击检定与豁免检定 +1d4 | 30 尺 | 是 | 20 s | SRD | true |
| SP-01-BURNING-HANDS | 1 | 燃烧之手 (Burning Hands) | 火焰 | 3d6 | 15 尺圆锥内火焰，敏捷豁免减半 | 自身(15尺圆锥) | 否 | 20 s | SRD | true |
| SP-01-CHARM-PERSON | 1 | 魅惑人类 (Charm Person) | — | — | 人形生物感知豁免，失败则视你为友（战斗结束后察觉） | 30 尺 | 否 | 20 s | SRD | false |
| SP-01-CHROMATIC-ORB | 1 | 七彩球 (Chromatic Orb) | 自选(酸/寒/火/闪电/毒素/雷鸣) | 3d8 | 投掷能量球，**法术攻击** | 90 尺 | 否 | 20 s | SRD | true |
| SP-01-COLOR-SPRAY | 1 | 七彩喷射 (Color Spray) | — | — | 15 尺圆锥内按 HP 从低到高累计 6d10 点 HP 的生物目盲 | 自身(15尺圆锥) | 否 | 20 s | SRD | false |
| SP-01-COMMAND | 1 | 命令术 (Command) | — | — | 下达一词命令（去/倒/落/逃/停），感知豁免 | 60 尺 | 否 | 20 s | SRD | false |
| SP-01-COMPREHEND-LANGUAGES | 1 | 通晓语言 (Comprehend Languages) | — | — | 理解任意语言的含义 | 自身 | 否 | 20 s | SRD | false |
| SP-01-CREATE-OR-DESTROY-WATER | 1 | 创造或摧毁水 (Create or Destroy Water) | — | — | 创造最多 10 加仑净水，或摧毁等量现有水（**与 22-food 第 91.1 节「食物模块」的饮水供给关联**） | 30 尺 | 否 | 20 s | SRD | true |
| SP-01-CURE-WOUNDS | 1 | 治疗创伤 (Cure Wounds) | — | 治疗 1d8+施法属性 | 恢复目标 HP | 接触 | 否 | 20 s | SRD | true |
| SP-01-DETECT-EVIL-AND-GOOD | 1 | 侦测善恶 (Detect Evil and Good) | — | — | 感知 30 尺内的异界生物/亡灵及其位置 | 自身 | 是 | 20 s | SRD | false |
| SP-01-DETECT-MAGIC | 1 | 侦测魔法 (Detect Magic) | — | — | 感知 30 尺内魔法的存在与学派 | 自身 | 是 | 20 s | SRD | true |
| SP-01-DETECT-POISON-AND-DISEASE | 1 | 侦测毒素与疾病 (Detect Poison and Disease) | — | — | 感知 30 尺内的毒素、有毒生物与疾病 | 自身 | 是 | 20 s | SRD | false |
| SP-01-DISGUISE-SELF | 1 | 易容术 (Disguise Self) | — | — | 改变自身外观（身高 ±1 尺、体型、服饰） | 自身 | 否 | 20 s | SRD | false |
| SP-01-DISSONANT-WHISPERS | 1 | 不谐低语 (Dissonant Whispers) | 心灵 | 3d6 | 感知豁免减半；失败者必须立即远离你 | 60 尺 | 否 | 20 s | SRD | false |
| SP-01-DIVINE-FAVOR | 1 | 神恩 (Divine Favor) | 光耀 | +1d4（附加） | 你的武器攻击额外造成 1d4 光耀伤害 | 自身 | 是 | 20 s | SRD | false |
| SP-01-DIVINE-SMITE | 1 | 至圣斩 (Divine Smite) | 光耀 | 2d8（对亡灵/邪魔 3d8） | 武器攻击命中时追加光耀伤害 | 自身 | 否 | 20 s | SRD | false |
| SP-01-ENSNARING-STRIKE | 1 | 束缚打击 (Ensnaring Strike) | 穿刺 | 1d6 / 每次触发 | 武器攻击命中后目标被藤蔓缠绕（力量豁免挣脱），每轮受 1d6 | 自身 | 是 | 20 s | SRD | false |
| SP-01-ENTANGLE | 1 | 缠绕术 (Entangle) | — | — | 20 尺方形内植被缠绕，力量豁免否则受困 | 90 尺 | 是 | 20 s | SRD | true |
| SP-01-EXPEDITIOUS-RETREAT | 1 | 疾风步 (Expeditious Retreat) | — | — | 移动速度 +30 英尺 | 自身 | 是 | 20 s | SRD | true |
| SP-01-FAERIE-FIRE | 1 | 妖火 (Faerie Fire) | — | — | 20 尺立方内生物敏捷豁免，失败则被勾画轮廓（对其攻击有优势，且无法受益于隐形） | 60 尺 | 是 | 20 s | SRD | true |
| SP-01-FALSE-LIFE | 1 | 虚假生命 (False Life) | — | — | 获得 1d4+4 点临时 HP | 自身 | 否 | 20 s | SRD | false |
| SP-01-FEATHER-FALL | 1 | 羽落术 (Feather Fall) | — | — | 使最多 5 个下落目标减速至 60 英尺/轮，落地不受伤（**触发类**，见 13-combat 第 2.3 节「战斗机制」） | 60 尺 | 否 | 20 s | SRD | true |
| SP-01-FIND-FAMILIAR | 1 | 召唤魔宠 (Find Familiar) | — | — | 召唤一个魔宠（小动物形态），可与其共享感官 | 10 尺 | 否 | 20 s | SRD | false |
| SP-01-FLOATING-DISK | 1 | 浮空圆盘 (Floating Disk) | — | — | 生成 3 尺直径的力场圆盘，可承载 500 磅并跟随你 | 30 尺 | 否 | 20 s | SRD | false |
| SP-01-FOG-CLOUD | 1 | 云雾术 (Fog Cloud) | — | — | 20 尺球形浓雾，内部重度遮蔽 | 120 尺 | 是 | 20 s | SRD | false |
| SP-01-GOODBERRY | 1 | 善良浆果 (Goodberry) | — | 治疗 1（每颗） | 生成 10 颗浆果，每颗恢复 1 HP 并提供一天所需营养（**与 22-food 第 91.1 节「食物模块」强关联**） | 接触 | 否 | 20 s | SRD | true |
| SP-01-GREASE | 1 | 油腻术 (Grease) | — | — | 10 尺方形地面变滑，敏捷豁免否则倒地 | 60 尺 | 否 | 20 s | SRD | false |
| SP-01-GUIDING-BOLT | 1 | 曳光弹 (Guiding Bolt) | 光耀 | 4d6 | **法术攻击**；命中后对该目标的下一次攻击获得优势 | 120 尺 | 否 | 20 s | SRD | false |
| SP-01-HEALING-WORD | 1 | 治疗真言 (Healing Word) | — | 治疗 1d4+施法属性 | 远距离恢复目标 HP | 60 尺 | 否 | 20 s | SRD | true |
| SP-01-HELLISH-REBUKE | 1 | 地狱斥责 (Hellish Rebuke) | 火焰 | 2d10 | 被攻击后对攻击者爆发火焰，敏捷豁免减半（**触发类**，见 13-combat 第 2.3 节「战斗机制」） | 60 尺 | 否 | 20 s | SRD | false |
| SP-01-HEROISM | 1 | 英勇术 (Heroism) | — | — | 目标免疫恐惧，每次触发获得 临时 HP = 施法属性调整值 | 接触 | 是 | 20 s | SRD | false |
| SP-01-HEX | 1 | 妖术 (Hex) | 黯蚀 | +1d6（附加） | 你的攻击对该目标额外造成 1d6 黯蚀；可转移一次 | 90 尺 | 是 | 20 s | SRD | false |
| SP-01-HIDEOUS-LAUGHTER | 1 | 狂笑术 (Hideous Laughter) | — | — | 感知豁免，失败则倒地狂笑无法行动；一段时间后可重豁 | 30 尺 | 是 | 20 s | SRD | false |
| SP-01-HUNTERS-MARK | 1 | 猎人印记 (Hunter's Mark) | — | +1d6（附加） | 你的武器攻击对该目标额外造成 1d6 伤害 | 90 尺 | 是 | 20 s | SRD | false |
| SP-01-ICE-KNIFE | 1 | 冰刃术 (Ice Knife) | 穿刺 + 寒冷 | 1d10 + 2d6 | **法术攻击**造成穿刺伤害；随后 5 尺范围爆发，敏捷豁免否则受 2d6 寒冷 | 60 尺 | 否 | 20 s | SRD | false |
| SP-01-IDENTIFY | 1 | 鉴定术 (Identify) | — | — | 得知物品的魔法属性与需何种法术解除 | 接触 | 否 | 20 s | SRD | false |
| SP-01-ILLUSORY-SCRIPT | 1 | 幻术文字 (Illusory Script) | — | — | 书写只对指定读者可见的文字，他人看到伪装内容 | 接触 | 否 | 20 s | SRD | false |
| SP-01-INFLICT-WOUNDS | 1 | 致伤术 (Inflict Wounds) | 黯蚀 | 3d10 | 近战**法术攻击**，命中造成黯蚀伤害 | 接触 | 否 | 20 s | SRD | true |
| SP-01-JUMP | 1 | 跳跃术 (Jump) | — | — | 目标跳跃距离 ×3 | 接触 | 否 | 20 s | SRD | false |
| SP-01-LONGSTRIDER | 1 | 长步术 (Longstrider) | — | — | 移动速度 +10 英尺 | 接触 | 否 | 20 s | SRD | false |
| SP-01-MAGE-ARMOR | 1 | 法师护甲 (Mage Armor) | — | — | 未着甲目标 AC = **13 + 敏捷调整值**（见 13-combat 第 3.3 节「护甲与装备」 相关说明） | 接触 | 否 | 20 s | SRD | true |
| SP-01-MAGIC-MISSILE | 1 | 魔法飞弹 (Magic Missile) | 力场 | (1d4+1) × 3 枚 | 三枚飞弹**必中**，可分配给不同目标 | 120 尺 | 否 | 20 s | SRD | true |
| SP-01-PROTECTION-FROM-EVIL-AND-GOOD | 1 | 防护邪恶 (Protection from Evil and Good) | — | — | 目标对异界生物/亡灵的攻击有劣势，且免疫魅惑/占据 | 接触 | 是 | 20 s | SRD | false |
| SP-01-PURIFY-FOOD-AND-DRINK | 1 | 净化食物 (Purify Food and Drink) | — | — | 净化 5 尺半径内的非魔法食物与水（**与 22-food 第 91.1 节「食物模块」关联**） | 10 尺 | 否 | 20 s | SRD | false |
| SP-01-SANCTUARY | 1 | 圣所术 (Sanctuary) | — | — | 目标受到保护：欲攻击它者需通过感知豁免，失败则必须改换目标或直接放弃攻击（**与 11-world 第 1.1 节「主世界」 NPC 聚落（教堂职能，待细化）避难所职能对应**） | 30 尺 | 否 | 20 s | SRD | true |
| SP-01-RAY-OF-SICKNESS | 1 | 致病射线 (Ray of Sickness) | 毒素 | 2d8 | **法术攻击**；命中后目标需体质豁免，失败则中毒 | 60 尺 | 否 | 20 s | SRD | false |
| SP-01-SEARING-SMITE | 1 | 灼热斩 (Searing Smite) | 火焰 | 1d6 + 1d6/轮 | 武器攻击命中时追加 1d6 火焰，目标敏捷豁免否则每轮再受 1d6 | 自身 | 是 | 20 s | SRD | false |
| SP-01-SHIELD | 1 | 护盾术 (Shield) | — | — | 受到攻击时 AC +5 至下一轮开始（**触发类**，见 13-combat 第 2.3 节「战斗机制」） | 自身 | 否 | 20 s | SRD | true |
| SP-01-SHIELD-OF-FAITH | 1 | 信仰护盾 (Shield of Faith) | — | — | 目标 AC +2 | 60 尺 | 是 | 20 s | SRD | false |
| SP-01-SILENT-IMAGE | 1 | 无声幻影 (Silent Image) | — | — | 生成 15 尺立方的无声影像 | 60 尺 | 是 | 20 s | SRD | false |
| SP-01-SLEEP | 1 | 睡眠术 (Sleep) | — | — | 按 HP 从低到高累计 5d8 点 HP 的生物陷入沉睡（亡灵免疫） | 90 尺 | 否 | 20 s | SRD | true |
| SP-01-SPEAK-WITH-ANIMALS | 1 | 动物交谈 (Speak with Animals) | — | — | 与野兽进行有限交流 | 自身 | 否 | 20 s | SRD | false |
| SP-01-THUNDERWAVE | 1 | 雷鸣波 (Thunderwave) | 雷鸣 | 2d8 | 15 尺立方，体质豁免减半；失败者被推离 10 尺 | 自身(15尺立方) | 否 | 20 s | SRD | false |
| SP-01-UNSEEN-SERVANT | 1 | 无形仆役 (Unseen Servant) | — | — | 生成隐形仆役执行简单任务 | 60 尺 | 否 | 20 s | SRD | false |

---

#### 4.8.2 二环法术（2nd Level）

| spell_id | 环位 | 法术名 | 伤害类型 | 法术伤害 | 效果 | 施法距离 | 专注 | 冷却 | ip_status | release_first |
| --- | ------ | -------- | ---------- | --------- | ------ | --------- | ------ | ------ | ------ |---|
| SP-02-ACID-ARROW | 2 | 强酸箭 (Acid Arrow) | 酸蚀 | 4d4（未命中 2d4） | **法术攻击**；命中造成 4d4，未命中仍造成 2d4 | 90 尺 | 否 | 20 s | SRD | false |
| SP-02-AID | 2 | 援助 (Aid) | — | HP 上限 +5 | 最多 3 个目标的 HP 上限与当前 HP 各 +5 | 30 尺 | 否 | 20 s | SRD | true |
| SP-02-ALTER-SELF | 2 | 变身术 (Alter Self) | — | — | 变形（水生形态/改变外观/天然武器 1d6） | 自身 | 是 | 20 s | SRD | false |
| SP-02-ANIMAL-MESSENGER | 2 | 动物信使 (Animal Messenger) | — | — | 驱使小动物传递讯息 | 30 尺 | 否 | 20 s | SRD | false |
| SP-02-ARCANE-LOCK | 2 | 秘法锁 (Arcane Lock) | — | — | 永久锁闭门/箱，需指定密码开锁（**材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-02-ARCANISTS-MAGIC-AURA | 2 | 法师魔法灵光 (Arcanist's Magic Aura) | — | — | 伪装物品的魔法灵光（隐藏/伪造/无差别） | 接触 | 否 | 20 s | SRD | false |
| SP-02-AUGURY | 2 | 占卜 (Augury) | — | — | 就 30 分钟内的行动获得吉/凶/吉凶并存/无关的预兆 | 自身 | 否 | 20 s | SRD | false |
| SP-02-BARKSKIN | 2 | 树皮术 (Barkskin) | — | — | 目标 AC 不低于 16 | 接触 | 是 | 20 s | SRD | false |
| SP-02-BLINDNESS-DEAFNESS | 2 | 目盲/耳聋 (Blindness/Deafness) | — | — | 体质豁免，失败则目盲或耳聋（可重豁） | 30 尺 | 否 | 20 s | SRD | false |
| SP-02-BLUR | 2 | 朦胧术 (Blur) | — | — | 对你的攻击检定有劣势 | 自身 | 是 | 20 s | SRD | false |
| SP-02-CALM-EMOTIONS | 2 | 安定心神 (Calm Emotions) | — | — | 压制群体敌意或魅惑效果，魅力豁免 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-CONTINUAL-FLAME | 2 | 持续火焰 (Continual Flame) | — | — | 物体永久发出无热火焰（可作永久光源，**与 21-building 第 4 节「设施总表」 照明类建造关联**） | 接触 | 否 | 20 s | SRD | false |
| SP-02-DARKNESS | 2 | 黑暗术 (Darkness) | — | — | 15 尺球形魔法黑暗，黑暗视觉无法穿透 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-DARKVISION | 2 | 黑暗视觉 (Darkvision) | — | — | 目标获得 60 尺黑暗视觉（**与 11-world 第 1.3 节「小世界」 地牢探险强关联**） | 接触 | 否 | 20 s | SRD | true |
| SP-02-DETECT-THOUGHTS | 2 | 侦测思想 (Detect Thoughts) | — | — | 读取表层思维，智力豁免抵抗深层读取 | 自身 | 是 | 20 s | SRD | false |
| SP-02-DRAGONS-BREATH | 2 | 龙息术 (Dragon's Breath) | 自选(酸/寒/火/闪电/毒素) | 3d6 | 赋予目标吐息能力，15 尺圆锥，敏捷豁免减半 | 接触 | 是 | 20 s | SRD | false |
| SP-02-ENHANCE-ABILITY | 2 | 强化属性 (Enhance Ability) | — | — | 目标指定属性检定获得优势，且获得对应额外效果 | 接触 | 是 | 20 s | SRD | false |
| SP-02-ENLARGE-REDUCE | 2 | 放大/缩小 (Enlarge/Reduce) | — | — | 目标体型放大（伤害骰 +1d4）或缩小（伤害骰 −1d4） | 30 尺 | 是 | 20 s | SRD | false |
| SP-02-FIND-STEED | 2 | 召唤坐骑 (Find Steed) | — | — | 召唤一匹忠诚坐骑 | 30 尺 | 否 | 20 s | SRD | false |
| SP-02-FIND-TRAPS | 2 | 寻找陷阱 (Find Traps) | — | — | 感知 120 尺内陷阱的存在、位置与类型 | 120 尺 | 否 | 20 s | SRD | false |
| SP-02-FLAME-BLADE | 2 | 火焰刀 (Flame Blade) | 火焰 | 2d6 | 生成火焰刀刃，以法术攻击进行近战攻击 | 自身 | 是 | 20 s | SRD | false |
| SP-02-FLAMING-SPHERE | 2 | 燃烧球 (Flaming Sphere) | 火焰 | 2d6 | 生成 5 尺火焰球，可移动并撞击目标，敏捷豁免减半 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-GENTLE-REPOSE | 2 | 温和安息 (Gentle Repose) | — | — | 遗体停止腐化，延长复活类法术的有效时限 | 接触 | 否 | 20 s | SRD | false |
| SP-02-GUST-OF-WIND | 2 | 狂风术 (Gust of Wind) | — | — | 60 尺线状强风，力量豁免否则被推离 15 尺；吹散雾气 | 自身(60尺线) | 是 | 20 s | SRD | false |
| SP-02-HEAT-METAL | 2 | 灼热金属 (Heat Metal) | 火焰 | 2d8 | 金属物体发热，接触者体质豁免否则受伤并被迫丢弃；可重复触发 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-HOLD-PERSON | 2 | 人类定身术 (Hold Person) | — | — | 人形生物感知豁免，失败则麻痹（可重豁） | 60 尺 | 是 | 20 s | SRD | true |
| SP-02-INVISIBILITY | 2 | 隐形术 (Invisibility) | — | — | 目标隐形，攻击或施法时结束 | 接触 | 是 | 20 s | SRD | true |
| SP-02-KNOCK | 2 | 敲击术 (Knock) | — | — | 开启上锁/卡住/魔法封住的门、箱或锁具 | 60 尺 | 否 | 20 s | SRD | false |
| SP-02-LESSER-RESTORATION | 2 | 次级复原术 (Lesser Restoration) | — | — | 解除一个疾病或状态（目盲/耳聋/麻痹/中毒） | 接触 | 否 | 20 s | SRD | true |
| SP-02-LEVITATE | 2 | 悬浮术 (Levitate) | — | — | 目标垂直悬浮，体质豁免抵抗 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-LOCATE-ANIMALS-OR-PLANTS | 2 | 定位动植物 (Locate Animals or Plants) | — | — | 得知指定种类动植物在 5 英里内的方向与数量 | 自身 | 否 | 20 s | SRD | false |
| SP-02-LOCATE-OBJECT | 2 | 定位物件 (Locate Object) | — | — | 感知 1000 尺内指定物件的方向 | 自身 | 是 | 20 s | SRD | false |
| SP-02-MAGIC-MOUTH | 2 | 魔法嘴 (Magic Mouth) | — | — | 在物体上预设触发讯息 | 30 尺 | 否 | 20 s | SRD | false |
| SP-02-MAGIC-WEAPON | 2 | 魔法武器 (Magic Weapon) | — | — | 武器变为魔法武器，攻击与伤害 +1 | 接触 | 是 | 20 s | SRD | false |
| SP-02-MIND-SPIKE | 2 | 心灵尖刺 (Mind Spike) | 心灵 | 3d8 | 感知豁免减半；失败者位置对你可见，无法隐形 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-MIRROR-IMAGE | 2 | 镜像术 (Mirror Image) | — | — | 生成 3 个幻影分身，转移攻击命中 | 自身 | 否 | 20 s | SRD | true |
| SP-02-MISTY-STEP | 2 | 迷踪步 (Misty Step) | — | — | 短距瞬移 30 尺（**脱离战斗核心手段**） | 自身 | 否 | 20 s | SRD | true |
| SP-02-MOONBEAM | 2 | 月火术 (Moonbeam) | 光耀 | 2d10 | 5 尺半径 40 尺高光柱，进入者敏捷豁免减半；变形生物受额外惩罚 | 120 尺 | 是 | 20 s | SRD | false |
| SP-02-PASS-WITHOUT-TRACE | 2 | 无踪步 (Pass without Trace) | — | — | 自身及同伴隐匿检定 +10，且不留痕迹 | 自身 | 是 | 20 s | SRD | false |
| SP-02-PHANTASMAL-FORCE | 2 | 幻影之力 (Phantasmal Force) | 心灵 | 1d6 / 轮 | 智力豁免，失败则深信一个幻影真实存在并持续受伤 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-PRAYER-OF-HEALING | 2 | 治疗祷言 (Prayer of Healing) | — | 治疗 2d8+施法属性 | 最多 6 个目标恢复 HP（**施法时长 10 分钟**） | 30 尺 | 否 | 20 s | SRD | true |
| SP-02-PROTECTION-FROM-POISON | 2 | 防护毒素 (Protection from Poison) | — | — | 中和目标体内毒素，并对其毒素豁免给予优势 | 接触 | 否 | 20 s | SRD | false |
| SP-02-RAY-OF-ENFEEBLEMENT | 2 | 衰弱射线 (Ray of Enfeeblement) | — | — | **法术攻击**；命中后目标力量伤害减半，体质豁免结束 | 60 尺 | 是 | 20 s | SRD | false |
| SP-02-ROPE-TRICK | 2 | 绳索诡计 (Rope Trick) | — | — | 绳索升入异界空间，形成可容纳 8 个生物的藏身庇护所 | 接触 | 否 | 20 s | SRD | false |
| SP-02-SCORCHING-RAY | 2 | 灼热射线 (Scorching Ray) | 火焰 | 2d6 × 3 束 | 三束火焰射线，**每束单独法术攻击**，可分配目标 | 120 尺 | 否 | 20 s | SRD | true |
| SP-02-SEE-INVISIBILITY | 2 | 识破隐形 (See Invisibility) | — | — | 看见隐形生物与物体，并能看穿以太位面 | 自身 | 否 | 20 s | SRD | false |
| SP-02-SHATTER | 2 | 粉碎术 (Shatter) | 雷鸣 | 3d8 | 10 尺球形声波，体质豁免减半；对无机物与非魔法物品有优势 | 60 尺 | 否 | 20 s | SRD | true |
| SP-02-SHINING-SMITE | 2 | 闪耀斩 (Shining Smite) | 光耀 | 2d6 | 武器攻击命中时追加光耀伤害，目标敏捷豁免否则目盲 | 自身 | 是 | 20 s | SRD | false |
| SP-02-SILENCE | 2 | 沉默术 (Silence) | — | — | 20 尺球形范围内**直接禁止施法（禁魔效果）**；在沉默术作用范围内无法施放任何法术（v1.6 改版，详见 14-magic 第 4.1 节「法术机制」） | 120 尺 | 是 | 20 s | SRD | true |
| SP-02-SPIDER-CLIMB | 2 | 蛛行术 (Spider Climb) | — | — | 目标可在墙面与天花板行走 | 接触 | 是 | 20 s | SRD | false |
| SP-02-SPIKE-GROWTH | 2 | 尖刺生长 (Spike Growth) | 穿刺 | 2d4 | 20 尺半径地面生出尖刺，移动其中者每移动 5 尺受伤 | 150 尺 | 是 | 20 s | SRD | false |
| SP-02-SPIRITUAL-WEAPON | 2 | 灵体武器 (Spiritual Weapon) | 力场 | 1d8+施法属性 | 生成灵体武器进行**法术攻击**，可移动并重击（原"附赠动作攻击"已改为按冷却独立触发） | 60 尺 | 否 | 20 s | SRD | true |
| SP-02-SUGGESTION | 2 | 暗示术 (Suggestion) | — | — | 以合理措辞暗示目标执行一项行为，感知豁免 | 30 尺 | 是 | 20 s | SRD | false |
| SP-02-WARDING-BOND | 2 | 守护纽带 (Warding Bond) | — | — | 与目标建立联结：目标 AC 与豁免 +1、伤害抗性；其受伤你也承受等量伤害 | 接触 | 否 | 20 s | SRD | false |
| SP-02-WEB | 2 | 蛛网术 (Web) | — | — | 20 尺立方充满黏网，力量豁免否则受困 | 60 尺 | 是 | 20 s | SRD | true |
| SP-02-ZONE-OF-TRUTH | 2 | 真言领域 (Zone of Truth) | — | — | 15 尺球形内无法说谎，魅力豁免 | 60 尺 | 否 | 20 s | SRD | false |

---

#### 4.8.3 三环法术（3rd Level）

| spell_id | 环位 | 法术名 | 伤害类型 | 法术伤害 | 效果 | 施法距离 | 专注 | 冷却 | ip_status | release_first |
| --- | ------ | -------- | ---------- | --------- | ------ | --------- | ------ | ------ | ------ |---|
| SP-03-ANIMATE-DEAD | 3 | 操纵死灵 (Animate Dead) | — | — | 将尸体变为骷髅/僵尸仆从（**需定期重新施法维持控制**） | 10 尺 | 否 | 20 s | SRD | false |
| SP-03-BEACON-OF-HOPE | 3 | 希望信标 (Beacon of Hope) | — | — | 最多任意个目标：感知豁免获得优势、治疗量最大化 | 30 尺 | 是 | 20 s | SRD | false |
| SP-03-BESTOW-CURSE | 3 | 降咒 (Bestow Curse) | — | — | 施加四种诅咒之一（属性劣势 / 攻击浪费 / 每轮 1d8 黯蚀 / 恐惧麻痹），感知豁免 | 接触 | 是 | 20 s | SRD | false |
| SP-03-BLINK | 3 | 闪现术 (Blink) | — | — | 每次触发有 50% 概率转移至以太位面，规避伤害 | 自身 | 否 | 20 s | SRD | false |
| SP-03-CALL-LIGHTNING | 3 | 召唤闪电 (Call Lightning) | 闪电 | 3d10 | 从云层召下闪电，敏捷豁免减半；可每轮重复触发 | 120 尺 | 是 | 20 s | SRD | false |
| SP-03-CLAIRVOYANCE | 3 | 千里眼 (Clairvoyance) | — | — | 在熟悉地点生成隐形传感器进行观察或聆听 | 1 英里 | 是 | 20 s | SRD | false |
| SP-03-COUNTERSPELL | 3 | 反制法术 (Counterspell) | — | — | 抵消一个正在施放的 3 环及以下法术；更高环位需属性检定（**触发类**，见 13-combat 第 2.3 节「战斗机制」；因无 V/S 成分、缺少可观察的施法前摇，需为其设计视觉/特效提示，否则玩家无法判断触发时机） | 60 尺 | 否 | 20 s | SRD | true |
| SP-03-CREATE-FOOD-AND-WATER | 3 | 创造食物与水 (Create Food and Water) | — | — | 创造可供 15 人食用一天的食物与 30 加仑水（**与 22-food 第 91.1 节「食物模块」强关联**） | 30 尺 | 否 | 20 s | SRD | true |
| SP-03-DAYLIGHT | 3 | 昼明术 (Daylight) | — | — | 60 尺球形明亮光照，可驱散 3 环及以下魔法黑暗 | 60 尺 | 否 | 20 s | SRD | false |
| SP-03-DISPEL-MAGIC | 3 | 解除魔法 (Dispel Magic) | — | — | 结束目标身上 3 环及以下法术；更高环位需属性检定 | 120 尺 | 否 | 20 s | SRD | true |
| SP-03-FEAR | 3 | 恐惧术 (Fear) | — | — | 30 尺圆锥内生物感知豁免，失败则恐慌并逃离，且掉落手持物品 | 自身(30尺圆锥) | 是 | 20 s | SRD | false |
| SP-03-FIREBALL | 3 | 火球术 (Fireball) | 火焰 | **8d6** | 20 尺球形爆炸，敏捷豁免减半；点燃易燃物（**全游戏最高性价比范围伤害，需重点平衡**） | 150 尺 | 否 | 20 s | SRD | true |
| SP-03-FLY | 3 | 飞行术 (Fly) | — | — | 目标获得 60 尺飞行速度 | 接触 | 是 | 20 s | SRD | false |
| SP-03-GASEOUS-FORM | 3 | 气化形体 (Gaseous Form) | — | — | 目标化为雾状气体，飞行速度 10 尺、伤害抗性 | 接触 | 是 | 20 s | SRD | false |
| SP-03-GLYPH-OF-WARDING | 3 | 守护印记 (Glyph of Warding) | 自选 | 5d8（爆炸型）或存储法术 | 在物体/表面刻印触发式印记（**施法时长 1 小时；材料消耗已取消**） | 接触 | 否 | 20 s | SRD | false |
| SP-03-HASTE | 3 | 加速术 (Haste) | — | — | 目标 AC +2、敏捷豁免优势、移动速度 ×2，**另加移速 +30%、AC +1（v1.6 新增）**；加速期间**武器攻击间隔降低、戏法冷却减半（2 s→1 s）、法术与反应冷却 −75%（20 s→5 s），三者同时生效**（13-combat 第 2.3 节「战斗机制」）；动作速度不缩短（v1.6 定案） | 30 尺 | 是 | 20 s | SRD | true |
| SP-03-HYPNOTIC-PATTERN | 3 | 催眠图纹 (Hypnotic Pattern) | — | — | 30 尺立方内生物感知豁免，失败则被魅惑且失能 | 120 尺 | 是 | 20 s | SRD | false |
| SP-03-LIGHTNING-BOLT | 3 | 闪电束 (Lightning Bolt) | 闪电 | **8d6** | 100 尺线状闪电，敏捷豁免减半 | 自身(100尺线) | 否 | 20 s | SRD | true |
| SP-03-MAGIC-CIRCLE | 3 | 魔法法阵 (Magic Circle) | — | — | 生成 10 尺半径法阵，禁制指定类型生物穿越并对其攻击有劣势 | 10 尺 | 否 | 20 s | SRD | false |
| SP-03-MAJOR-IMAGE | 3 | 强效幻影 (Major Image) | — | — | 生成 20 尺立方的完整幻象（含声音、气味、温度） | 120 尺 | 是 | 20 s | SRD | false |
| SP-03-MASS-HEALING-WORD | 3 | 群体治疗真言 (Mass Healing Word) | — | 治疗 1d4+施法属性 | 最多 6 个目标恢复 HP | 60 尺 | 否 | 20 s | SRD | true |
| SP-03-MELD-INTO-STONE | 3 | 融身入石 (Meld into Stone) | — | — | 自身与装备融入石材，隐藏并侦测周围 | 接触 | 否 | 20 s | SRD | false |
| SP-03-NONDETECTION | 3 | 回避侦测 (Nondetection) | — | — | 目标无法被预言系法术或魔法侦测定位 | 接触 | 否 | 20 s | SRD | false |
| SP-03-PHANTOM-STEED | 3 | 幻影坐骑 (Phantom Steed) | — | — | 生成一匹幽灵坐骑，速度 100 英尺 | 30 尺 | 否 | 20 s | SRD | false |
| SP-03-PLANT-GROWTH | 3 | 植物生长 (Plant Growth) | — | — | 使区域内植物疯长（阻碍移动），或使农田作物增产（**与 21-building 第 4 节「设施总表」 农业类建造关联**） | 150 尺 | 否 | 20 s | SRD | false |
| SP-03-PROTECTION-FROM-ENERGY | 3 | 防护能量 (Protection from Energy) | — | — | 目标对指定能量类型（酸/寒/火/闪电/雷鸣）获得抗性，吸收上限 60 点 | 接触 | 是 | 20 s | SRD | false |
| SP-03-REMOVE-CURSE | 3 | 移除诅咒 (Remove Curse) | — | — | 解除目标身上所有诅咒 | 接触 | 否 | 20 s | SRD | false |
| SP-03-REVIVIFY | 3 | 复生术 (Revivify) | — | — | 使死亡 1 分钟内的生物以 1 HP 复活（**材料消耗已取消**；HP 归零即死下此为唯一战时复活手段，与 11-world 第 6.1 节「游戏结束与难度」 第二层生命险互补） | 接触 | 否 | 20 s | SRD | true |
| SP-03-SENDING | 3 | 传讯术 (Sending) | — | — | 向熟悉生物传送 25 字以内的讯息，可跨位面 | 无限 | 否 | 20 s | SRD | false |
| SP-03-SLEET-STORM | 3 | 冰雹风暴 (Sleet Storm) | 钝击 | 2d8 | 40 尺圆柱 20 尺高冰雹区，敏捷豁免减半；地面湿滑 | 150 尺 | 是 | 20 s | SRD | false |
| SP-03-SLOW | 3 | 缓慢术 (Slow) | — | — | 最多 6 个目标：AC 与敏捷豁免 −2、移动速度减半（原"限制动作次数"改为**攻击间隔 +50%**） | 120 尺 | 是 | 20 s | SRD | false |
| SP-03-SPEAK-WITH-DEAD | 3 | 与亡者交谈 (Speak with Dead) | — | — | 使尸体回答最多 5 个问题 | 10 尺 | 否 | 20 s | SRD | false |
| SP-03-SPEAK-WITH-PLANTS | 3 | 与植物交谈 (Speak with Plants) | — | — | 与植物交流，或使区域内植物便于通行 | 自身(30尺) | 否 | 20 s | SRD | false |
| SP-03-SPIRIT-GUARDIANS | 3 | 精魂守卫 (Spirit Guardians) | 光耀 / 黯蚀 | 3d8 | 自身 15 尺半径精魂环绕，进入者感知豁免减半（**牧师最强持续输出，见 31-spells-cleric 第 4.9 节「牧师神术总表」**） | 自身(15尺) | 是 | 20 s | SRD | true |
| SP-03-STINKING-CLOUD | 3 | 臭云术 (Stinking Cloud) | — | — | 20 尺球形恶臭云，体质豁免否则陷入中毒且无法行动 | 90 尺 | 是 | 20 s | SRD | false |
| SP-03-TINY-HUT | 3 | 小型庇护所 (Tiny Hut) | — | — | 生成 10 尺半径半球形庇护所，外部生物无法进入（**施法时长 1 分钟**；**与 11-world 第 1.4 节「小世界玩法」 地牢临时营地强关联**） | 自身(10尺半球) | 否 | 20 s | SRD | false |
| SP-03-TONGUES | 3 | 通晓语言（高阶）(Tongues) | — | — | 目标理解并使用任意语言 | 接触 | 否 | 20 s | SRD | false |
| SP-03-VAMPIRIC-TOUCH | 3 | 吸血之触 (Vampiric Touch) | 黯蚀 | 3d6 | 近战**法术攻击**，造成伤害并回复等量一半 HP；可每轮持续 | 自身 | 是 | 20 s | SRD | false |
| SP-03-WATER-BREATHING | 3 | 水下呼吸 (Water Breathing) | — | — | 最多 10 个目标可在水下呼吸 | 30 尺 | 否 | 20 s | SRD | false |
| SP-03-WATER-WALK | 3 | 水面行走 (Water Walk) | — | — | 最多 10 个目标可在液面行走 | 30 尺 | 否 | 20 s | SRD | false |
| SP-03-WIND-WALL | 3 | 风墙术 (Wind Wall) | 钝击 | 3d8 | 生成阻挡气体与远程弹体的风墙，体质豁免减半 | 120 尺 | 是 | 20 s | SRD | false |
