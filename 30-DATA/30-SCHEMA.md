# 30-SCHEMA · 内容数据表的列契约

> 状态：`v1` ｜ `30-DATA/` 下所有表的**唯一定义处**（宪法 R1）。表文件只填值，不得自造列、不得写设计理由。
> 用途：这三份东西直接决定 qoder 能否把文档读成 DataTable/CSV。列名一旦定稿即冻结，改名须走 ADR + 存档版本号（INV-07）。

## 通用约定

- 文件格式：Markdown 表（人类读）+ 后续可导出 CSV（引擎吃）。每行第一列必须是**行 ID**，稳定不复用。
- 所有"引用其他表"的列，填行 ID，不填名称。
- 所有重量列单位 = **kg**；体积列单位 = **格 `INT-SLOT`**；时间列一律 **实时秒**，跨日周期用"游戏日"并声明依赖 `INT-GAME-DAY`。
- 数值若为主观起始值，该行末尾加 `[初值]`；未经玩测不得标 `[已定]`（R4）。

---

## TAB-ITEMS · 物品与材料总表（★装备系统的主表）

| 列 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `item_id` | string | ✓ | 行 ID，如 `MAT-LEATHER-T1`、`EQ-SWORD-LONG` |
| `name` | string | ✓ | 中文名 |
| `category` | enum | ✓ | `材料` `半成品` `工具` `武器` `护甲` `附件` `食物` `其他` |
| `weight_kg` | float | ✓ | 单件重量（kg）。依据 `INT-WEIGHT-CAP` 重量轨 ✅已定；份↔kg 换算待 `OPEN-0131` |
| `slots` | int | ✓ | 背包格位。⚠ 依赖 `OPEN-0005` |
| `stack_max` | int | ✓ | 堆叠上限（`0` = 不可堆叠） |
| `rarity` | enum | ✓ | `INT-RARITY-LADDER`。⚠ 依赖 `OPEN-0004` |
| `quality_tier` | enum | 条件 | `INT-QUALITY-TIER` 三档，可空（`OPEN-0066`） |
| `base_value_gold` | float | ✓ | 基准价值，交易价格由 `25-economy` 计算 |
| `spoils` | bool + 周期 | ✓ | 是否腐坏及周期，依赖 `INT-SPOILAGE-MODEL`（`OPEN-0006`） |
| `source_refs` | list | ✓ | 来源行 ID（`TAB-CREATURES` / `TAB-FACILITIES` 产出） |
| `use_refs` | list | ✓ | 用途行 ID（配方、锻造、料理输入） |
| `durability` | int | 条件 | 仅装备/工具填，是否复用 L1 待 `OPEN-0096` |
| `tags` | list | | 检索标签，如 `易燃` `金属` `有机` |

## TAB-RECIPES · 配方表（建造 + 烹饪合并）

`recipe_id` · `product_item_id` · `inputs[]`（`item_id × qty`）· `facility_id`（→ `TAB-FACILITIES`）· `drive`（`INT-DRIVE` 五类）· `work_s`（工时秒）· `vigor_cost`（体力）· `hunger_cost`（额外饥饿，依赖 `OPEN-0108`）· `craft_mult`（`INT-CRAFT-MULT`）· `tier`（`INT-TIER`）· `unlock_req` · `output_per_cycle`

## TAB-FACILITIES · 设施八要素表

严格按建造系统八列：`facility_id` · `footprint`（`INT-FOOTPRINT`）· `build_cost[]` · `work_s` · `drive` · `inputs[]` · `cycle_s` · `outputs[]` · `wear_layer`（L1/L2/L3）· 附加 `exposure_delta` · `category`（`INT-FOOTPRINT` 与 `21-building` 第 91.1.1 节「设施分类」 六类）。

## TAB-CREATURES · 生物表

`creature_id` · `name` · `biome` · `danger`（Ⅰ–Ⅴ，依 `INT-ZONE-DIFFICULTY` ✅）· `size`（`INT-BODY-SIZE`）· `hp` · `ac` · `damage_dice` · `hostility`（`INT-HOSTILITY`）· `yield_total_kg`（依 `INT-WEIGHT-CAP` 重量轨 ✅）· `drops[]`（`TAB-ITEMS` 行 ID + 数量 + 概率，概率列走 `INT-DIE-ROLL`）· `respawn_days`（依 `INT-GAME-DAY` ✅48 min）· `notes`

## TAB-SPELLS · 法术表（从母文档 第 4.7/4.8/4.9 章 迁入，620 行）

`spell_id` · `name` · `level`（0–6）· `casting_time_s` · `range` · `duration` · `concentration`(bool) · `save_or_attack`（`INT-SPELL-DC`）· `damage`（表达式，交 `INT-DAMAGE-PIPELINE`）· `damage_type`（`INT-DAMAGE-TYPE`）· `vigor_cost` · `cooldown_s`（`INT-SPELL-COOLDOWN`）· `upcast_note` · `class_list[]` · `ip_status`（SRD / 需改名 / 已改名，对应 `OPEN-0017`）

## TAB-FOOD · 食物与 buff 表（从食物系统 第 6 章 的 52 道迁入）

`food_id` · `name` · `tier`（工艺档位）· `hunger_recover` · `sanity_recover` · `buff_id`（→ buff 定义）· `slots` · `weight_kg` · `shelf_life` · `raw_risk` · `ingredients[]` · `facility_id` · `price_gold`

## TAB-EQUIPMENT · 装备表（武器/护甲/工具，待装备系统填）

`equip_id` · `slot`（穿戴部位，`OPEN-0097`）· `ac_bonus` · `damage_dice` · `properties[]`（引用 `13-combat` 术语）· `str_req` · `stealth_disadv` · `weight_kg` · `rarity` · `durability` · `spoils`

---

## 待补：跨表引用完整性检查（迁移后自动跑）

- [ ] `TAB-ITEMS.source_refs` 与 `TAB-CREATURES.drops` 双向闭合（无孤儿物品、无表外掉落）
- [ ] `TAB-RECIPES.inputs` 全部能在 `TAB-ITEMS` 找到
- [ ] `TAB-FOOD.ingredients` 全部是 `category=材料/食物` 的物品
- [ ] 任何列出现裸"格"字 → 违规（R7）
