# 30-SCHEMA · 内容数据表的列契约

> 状态：`v2`（2026-11-10 `ADR-0026`：新增第八类表 `TAB-ASSETS` + `TAB-FACILITIES`/`TAB-ITEMS` 三处幽灵列对齐；`v1` 的七类业务表列名未改）｜ `30-DATA/` 下所有表的**唯一定义处**（宪法 R1）。表文件只填值，不得自造列、不得写设计理由。
> 用途：这些列契约直接决定 qoder 能否把文档读成 DataTable/CSV。列名一旦定稿即冻结，改名须走 ADR + 存档版本号（INV-07）。

## 通用约定

- 文件格式：Markdown 表（人类读）+ 后续可导出 CSV（引擎吃）。每行第一列必须是**行 ID**，稳定不复用。
- 所有"引用其他表"的列，填行 ID，不填名称。
- **呈现资产一律经 `asset_id`（`TAB-ASSETS`）引用，本库七类业务表禁止写引擎路径字面量**（`ADR-0026`，执行 `OPEN-0218` 选项 A）。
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
| `durability` | int | 条件 | 仅装备/工具填。**装备本体耐久自成一层、不复用建造 L1**（`OPEN-0096` ✅已决 / `ADR-0006` 结论 3）；分档与损耗事件唯一见 `24-equip-item 第 3 节「耐久与维修」` |
| `tags` | list | | 检索标签，如 `易燃` `金属` `有机` |

## TAB-RECIPES · 配方表（建造 + 烹饪合并）

`recipe_id` · `product_item_id` · `inputs[]`（`item_id × qty`）· `facility_id`（→ `TAB-FACILITIES`）· `drive`（`INT-DRIVE` 五类）· `work_s`（工时秒）· `vigor_cost`（体力）· `hunger_cost`（额外饥饿，依赖 `OPEN-0108`）· `craft_mult`（`INT-CRAFT-MULT`）· `tier`（`INT-TIER`）· `unlock_req` · `output_per_cycle`

## TAB-FACILITIES · 设施八要素表

严格按建造系统八列：`facility_id` · `footprint`（`INT-FOOTPRINT`）· `build_cost[]` · `work_s` · `drive` · `inputs[]` · `cycle_s` · `outputs[]` · 附加 `wear_layer`（取值域 **`L2` / `L3` 两档**，依 `INT-DURA-MODEL` 两层；**`L1` 结构耐久已取消** = `ADR-0006`，此值永不填）· 附加 `category`（`INT-FOOTPRINT` 与 `21-building` 第 91.1.1 节「设施分类」 六类）· ~~附加 `exposure_delta`~~ `[作废→基地压力由 INT-FACTION-DIPLOMACY 承担]`（`INT-EXPOSURE` 已 ❌作废；列名留痕不删，`INV-09`/`R10`，**永不据此实现**）

## TAB-CREATURES · 生物表

`creature_id` · `name` · `biome` · `danger`（Ⅰ–Ⅴ，依 `INT-ZONE-DIFFICULTY` ✅）· `size`（`INT-BODY-SIZE`）· `hp` · `ac` · `damage_dice` · `hostility`（`INT-HOSTILITY`）· `yield_total_kg`（依 `INT-WEIGHT-CAP` 重量轨 ✅）· `drops[]`（`TAB-ITEMS` 行 ID + 数量 + 概率，概率列走 `INT-DIE-ROLL`）· `respawn_days`（依 `INT-GAME-DAY` ✅48 min）· `notes`

## TAB-SPELLS · 法术表（从母文档 第 4.7/4.8/4.9 章 迁入，620 行）

`spell_id` · `name` · `level`（0–6）· `casting_time_s` · `range` · `duration` · `concentration`(bool) · `save_or_attack`（`INT-SPELL-DC`）· `damage`（表达式，交 `INT-DAMAGE-PIPELINE`）· `damage_type`（`INT-DAMAGE-TYPE`）· `vigor_cost` · `cooldown_s`（`INT-SPELL-COOLDOWN`）· `upcast_note` · `class_list[]` · `ip_status`（SRD / 需改名 / 已改名，对应 `OPEN-0017`）

## TAB-FOOD · 食物与 buff 表（从食物系统 第 6 章 的 52 道迁入）

`food_id` · `name` · `tier`（工艺档位）· `hunger_recover` · `sanity_recover` · `buff_id`（→ buff 定义）· `slots` · `weight_kg` · `shelf_life` · `raw_risk` · `ingredients[]` · `facility_id` · `price_gold`

## TAB-EQUIPMENT · 装备表（武器/护甲/工具，待装备系统填）

`equip_id` · `slot`（穿戴部位，`OPEN-0097` ✅已决：**13 槽位维持**、颈槽与护符槽**拆开**（颈管保暖防护、护符管功能法术），护甲轻中重仍按 `INT-TIER` 分档；权威见 `52-OPEN` 与 `24-equip-item` 第 1.1 节「十三个槽位」`[已定]`〔2026-11-11 状态同步：原只挂 ⚠ 号未记结论〕）· `ac_bonus` · `damage_dice` · `properties[]`（引用 `13-combat` 术语）· `str_req` · `stealth_disadv` · `weight_kg` · `rarity` · `durability` · `spoils`

## TAB-ASSETS · 呈现资产绑定表（★第八类表，`ADR-0026` 执行 `OPEN-0218` 选项 A）

> 一行 = **一个业务行 × 一个呈现槽**。七类业务表**不加任何列**，呈现关系全部落本表；"哪一行还没替换"＝本表 `status` 列可 grep 的答案。

| 列 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `asset_id` | string | ✓ | 行 ID，格式 `ASSET_<域>_<row_ref>_<槽>`，如 `ASSET_ITEM_EQ-SWORD-LONG_MESH`；`域` ∈ `ITEM` `RECIPE` `FACILITY` `CREATURE` `SPELL` `FOOD` `EQUIP` |
| `row_ref` | string | ✓ | 被绑定的业务表行 ID（`TAB-ITEMS` / `TAB-RECIPES` / `TAB-FACILITIES` / `TAB-CREATURES` / `TAB-SPELLS` / `TAB-FOOD` / `TAB-EQUIPMENT` 的首列值，不填名称） |
| `kind` | enum | ✓ | 呈现槽四值：`Mesh`（三维模型）`Icon`（图标）`Sound`（音效）`Vfx`（特效） |
| `placeholder` | string | ✓ | 灰盒占位标识（引擎默认基础形状 / 纯色图标，语义名而非磁盘路径）。**空 = 该槽尚未指定占位**，实装按兜底规则给引擎默认方块，不得报错 |
| `final` | string | 条件 | 正式资产标识（语义名）；空 = 仍在用占位。与 `placeholder` 同值时视为未替换 |
| `status` | enum | ✓ | `未绑`（`row_ref` 无本表行）`灰盒`（只有 `placeholder`）`已替换`（`final` 已填且过验收）`退回`（`final` 未过验收，继续使用 `placeholder`） |

- **一行内容最多四条本表行**（每槽一条），缺槽不报错；同一 `row_ref` 同一 `kind` **只准一行**（重复即 `R1` 违规）。
- 本表**不进存档**：`final` 换图、补模型一律不触发存档迁移（`schema_version` 只由第四层数据形状变更时递增）。
- 验收细则（外来资产能否把 `status` 改 `已替换`）**不归本库定义**，属工程侧第二层 `ADR-S-0007` 的收货清单；本表只记结果。

---

## 待补：跨表引用完整性检查（迁移后自动跑）

- [ ] `TAB-ITEMS.source_refs` 与 `TAB-CREATURES.drops` 双向闭合（无孤儿物品、无表外掉落）
- [ ] `TAB-RECIPES.inputs` 全部能在 `TAB-ITEMS` 找到
- [ ] `TAB-FOOD.ingredients` 全部是 `category=材料/食物` 的物品
- [ ] `TAB-ASSETS.row_ref` 全部能在七类业务表找到（无孤儿资产行）；反向：任何业务行缺整组绑定即计入"未绑"清单
- [ ] `TAB-ASSETS` 同一 `row_ref` + `kind` 无重复行（`R1`）
- [ ] 任何列出现裸"格"字 → 违规（R7）
