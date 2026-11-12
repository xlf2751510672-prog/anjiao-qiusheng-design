# 31-spells · 法术数据表

> 状态：`[已拆分 · 阶段二完成]`（2026-11-12 数据层欠账批 A6：283 条主表行逐条补 `spell_id`、牧师视图 86 条补同 ID 引用、`ip_status` 列对齐、表内引用 ID 化）
> 源 = 母文档 v1.7 第 4.7 / 4.8 / 4.9 章（迁入时逐字复制，见各文件头部留痕）
> 列契约：`30-SCHEMA.md` 的 **TAB-SPELLS** 段 ｜ 规则本体归 `10-CORE/14-magic`

## 文件清单

| 文件 | 内容 | 实点条数 |
|---|---|---|
| `31-spells-cantrip.md` | 戏法总表（0 环）+ 戏法伤害成长表 | 26 |
| `31-spells-lv1-3.md` | 一/二/三环 | 154（57+56+41） |
| `31-spells-lv4-6.md` | 四/五/六环 | 103（34+38+31） |
| `31-spells-cleric.md` | 牧师神术 0–6 环**职业视图**（引用主表行 ID，不重复计入） | 86 |
| `31-spells-ip.md` | 65 条删除留痕（`ADR-0008`，恢复须走 ADR） | 65（留痕，非可用行） |

**主表合计 283 条**（26+154+103），牧师视图 86 条为同法术另一视角。

## ID 口径（A6 定稿）

1. **行 ID 格式 `SP-<环两位>-<英文名 slug>`**（如 `SP-01-MAGE-HAND`、`SP-03-FIREBALL`）：环位补零两位；英文名取 SRD 名，空格/连字符/斜杠归一为单连字符、去撇号、全大写（如 `Mirror Image → MIRROR-IMAGE`、`Blindness/Deafness → BLINDNESS-DEAFNESS`）。**ID 永不复用、永不重编号**（R3）；英文名已含去人名口径（`ADR-0008` / `31-spells-ip` 处置要点 2）。
2. **牧师视图不另发 ID**：`spell_id` 列与主表同值，「详见」列 = `TAB-SPELLS.<行 ID>`；导入时视图行不重复入表（`class_list` 含牧师即可表达）。
3. **`ip_status` 列**：283 条现存行全部 `SRD`（v1.7 二态口径：✅=SRD 5.2.1 收录；需授权/存疑条目已整批删除，留痕在 `31-spells-ip.md`）。`OPEN-0017` ✅已决＝改名清单作废（不保留、不改名、直接删除），故现存行无"需改名/已改名"值。
4. **伤害表达式**是 `INT-DAMAGE-PIPELINE` 的输入，不写结算过程（INV-02）；豁免/攻击判定走 `INT-SPELL-DC`。

## 已知留白（不猜值，A6 只处理已有行）

- `casting_time_s`（施法时间）：源表无此列。规则口径在 `14-magic 第 4.1 节`（即时施放 + 2 秒动作准备；长时施法在效果列标注），**逐行秒值待 B11 法术批次按规则派生**。
- `vigor_cost`（施法体力消耗）：源表无此列，`12-character` 有片段口径，逐行值待 B11。
- `upcast_note`（升环说明）：升环机制已取消（`14-magic 第 4.6 节`），本列对全部行**恒空、永不填值**；★2026-11-13（`OPEN-0240` 结 → `ADR-0030` D-15）保留列位加标注，零改动收敛（`30-SCHEMA` 已同步）。
- **法术表规模**（`OPEN-0206` ✅ 结 → `ADR-0030` D-6）：283 条 SRD 为全量数据保留；**首发实装 50 条高频核心**（`release_first=true`），其余 233 条 `release_first=false` 后期补。65 条版权删除缺口不另补新法术。首发清单见下方「首发实装清单」段。

## 首发实装清单（50 条核心）★2026-11-13（`OPEN-0206` 结 → `ADR-0030` D-6）

> 用户拍板「首发只做高频核心 40–60 条，其余后期再补」；助手自决取 **50 条**（戏法 10 + 1–3 环核心 30 + 牧师神术核心 10）。选取原则：覆盖各职业核心功能（输出/治疗/控制/机动/防护/生存），优先高频使用与生存咬合（光照/黑暗视觉/净水/造食/庇护）。`TAB-SPELLS.release_first` 列标记下列 50 条为 true，其余 false。**全部 `[初值]` 选取，玩测后可调整**。

**戏法 10 条**（0 环，全局 2 s 冷却）：

| spell_id | 名 | 功能类 |
|---|---|---|
| SP-00-FIRE-BOLT | 火焰箭 | 输出（火） |
| SP-00-RAY-OF-FROST | 冰霜射线 | 输出（寒+减速） |
| SP-00-ELDRITCH-BLAST | 魔能爆 | 输出（力场，邪术师核心） |
| SP-00-SACRED-FLAME | 圣焰术 | 输出（光耀，牧师，无视掩蔽） |
| SP-00-POISON-SPRAY | 毒气喷射 | 输出（毒素，近距） |
| SP-00-LIGHT | 光亮术 | 生存（光照，地牢核心） |
| SP-00-DANCING-LIGHTS | 舞光术 | 生存（移动光源） |
| SP-00-MAGE-HAND | 法师之手 | 机动（搬运/机关） |
| SP-00-MENDING | 修复术 | 生存（修复物品） |
| SP-00-GUIDANCE | 神导术 | 辅助（检定 +1d4） |

**1–3 环核心 30 条**：

| spell_id | 环 | 名 | 功能类 |
|---|---|---|---|
| SP-01-MAGIC-MISSILE | 1 | 魔法飞弹 | 输出（必中） |
| SP-01-BURNING-HANDS | 1 | 燃烧之手 | 输出（火锥） |
| SP-01-CHROMATIC-ORB | 1 | 七彩球 | 输出（自选类型） |
| SP-01-CURE-WOUNDS | 1 | 治疗创伤 | 治疗 |
| SP-01-HEALING-WORD | 1 | 治疗真言 | 治疗（远距） |
| SP-01-MAGE-ARMOR | 1 | 法师护甲 | 防护（无甲 AC） |
| SP-01-SHIELD | 1 | 护盾术 | 防护（触发 AC+5） |
| SP-01-SLEEP | 1 | 睡眠术 | 控制 |
| SP-01-ENTANGLE | 1 | 缠绕术 | 控制 |
| SP-01-FAERIE-FIRE | 1 | 妖火 | 辅助（攻击优势） |
| SP-01-EXPEDITIOUS-RETREAT | 1 | 疾风步 | 机动 |
| SP-01-FEATHER-FALL | 1 | 羽落术 | 生存（触发免摔） |
| SP-01-GOODBERRY | 1 | 善良浆果 | 生存（造食） |
| SP-01-CREATE-OR-DESTROY-WATER | 1 | 创造或摧毁水 | 生存（净水） |
| SP-01-DETECT-MAGIC | 1 | 侦测魔法 | 探索 |
| SP-02-MISTY-STEP | 2 | 迷踪步 | 机动（瞬移脱战） |
| SP-02-INVISIBILITY | 2 | 隐形术 | 机动/潜行 |
| SP-02-DARKVISION | 2 | 黑暗视觉 | 生存（地牢核心） |
| SP-02-MIRROR-IMAGE | 2 | 镜像术 | 防护 |
| SP-02-SCORCHING-RAY | 2 | 灼热射线 | 输出（火） |
| SP-02-SHATTER | 2 | 粉碎术 | 输出（雷鸣范围） |
| SP-02-HOLD-PERSON | 2 | 人类定身术 | 控制 |
| SP-02-WEB | 2 | 蛛网术 | 控制 |
| SP-02-LESSER-RESTORATION | 2 | 次级复原术 | 治疗（解状态） |
| SP-02-SPIRITUAL-WEAPON | 2 | 灵体武器 | 输出（牧师） |
| SP-03-FIREBALL | 3 | 火球术 | 输出（最高性价比范围） |
| SP-03-LIGHTNING-BOLT | 3 | 闪电束 | 输出（线状） |
| SP-03-HASTE | 3 | 加速术 | 辅助（核心 buff） |
| SP-03-COUNTERSPELL | 3 | 反制法术 | 防护（触发） |
| SP-03-DISPEL-MAGIC | 3 | 解除魔法 | 辅助（解魔） |

**牧师神术核心 10 条**（职业视图，引用主表同 ID）：

| spell_id | 环 | 名 | 功能类 |
|---|---|---|---|
| SP-01-BLESS | 1 | 祝福 | 辅助（攻击/豁免 +1d4） |
| SP-01-SANCTUARY | 1 | 圣所术 | 防护（避难） |
| SP-01-INFLICT-WOUNDS | 1 | 致伤术 | 输出（黯蚀近战） |
| SP-02-AID | 2 | 援助 | 治疗（HP 上限 +5） |
| SP-02-PRAYER-OF-HEALING | 2 | 治疗祷言 | 治疗（群体） |
| SP-02-SILENCE | 2 | 沉默术 | 控制（禁魔） |
| SP-03-REVIVIFY | 3 | 复生术 | 治疗（战时复活） |
| SP-03-SPIRIT-GUARDIANS | 3 | 精魂守卫 | 输出（牧师最强持续） |
| SP-03-MASS-HEALING-WORD | 3 | 群体治疗真言 | 治疗（群体） |
| SP-03-CREATE-FOOD-AND-WATER | 3 | 创造食物与水 | 生存（造食水） |

> **合计 50 条**（10+30+10）。牧师视图 10 条与主表同 ID（不重复计入 283）。`release_first` 列由生成脚本按本清单标记；后期补法术时把对应行改 true 即可。**首发不含 4–6 环**（高阶法术位稀缺、留作后期爆发资源，与 14-magic「低阶多高阶少」一致）。

## 迁入纪律（沿用）

1. **只搬值，不搬理由**：法术的设计说明留在 `14-magic`，本层只填 schema 列（R9）。
2. `ip_status` 列必填（SRD / 需改名 / 已改名），历史待决 `OPEN-0017` 已 ✅（改名清单作废）。
3. 伤害表达式一律写成引用 `INT-DAMAGE-PIPELINE` 的输入，不写结算过程（INV-02）。