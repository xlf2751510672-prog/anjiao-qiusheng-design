# 30-SCHEMA · 内容数据表的列契约

> 状态：`v2.1`（2026-11-12 数据层欠账批：① 四处陈旧表述对齐既有 ADR〔`OPEN-0131` ❌作废注记撤除 / `OPEN-0005`·`0004`·`0006` 三号 ⚠ 撤除补结论 / 品质三档改四档〕② `spoils`↔`shelf_life` 驱动列声明〔食物以 `TAB-FOOD.shelf_life` 为唯一权威，`TAB-ITEMS.spoils` 周期段为派生镜像〕③ `TAB-EQUIPMENT` 补列五件〔`material_tier`/`cw`/`wp`/`sc`/`obtain`，`OPEN-0008` 执行〕。**既有列名零改动、零删列**）｜ `v2`（2026-11-10 `ADR-0026`：新增第八类表 `TAB-ASSETS` + `TAB-FACILITIES`/`TAB-ITEMS` 三处幽灵列对齐）｜ `30-DATA/` 下所有表的**唯一定义处**（宪法 R1）。表文件只填值，不得自造列、不得写设计理由。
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
| `weight_kg` | float | ✓ | 单件重量（kg）。依据 `INT-WEIGHT-CAP` 重量轨 ✅已定。原"份↔kg 换算待 `OPEN-0131`"注记撤除：该号已 ❌作废，食物全量改 g/kg，"份"单位不存在（`ADR-0013`） |
| `slots` | int | ✓ | 背包格位。归属已决归 `24-equip-item`（`OPEN-0005` ✅）；**体积轨首版不实装**（`ADR-0013`），本列**留空**、随 `OPEN-0133` 顺延定值，不猜值 |
| `stack_max` | int | ✓ | 堆叠上限（`0` = 不可堆叠） |
| `rarity` | enum | ✓ | `INT-RARITY-LADDER` **5 档** ✅已决（`OPEN-0004` → `ADR-0009`）；消费方只引用、不自建档位 |
| `quality_tier` | enum | 条件 | `INT-QUALITY-TIER` **四档**（普通 / 优良 / 精制 / 独特），可空（`OPEN-0066`）。原"三档"表述更正为四档（权威 = `INT-QUALITY-TIER` 定义体与 `24-equip-item 第 1.3 节`） |
| `base_value_gold` | float | ✓ | 基准价值，交易价格由 `25-economy` 计算 |
| `spoils` | bool + 周期 | ✓ | 是否腐坏及周期，依 `INT-SPOILAGE-MODEL`（`OPEN-0006` ✅ → `ADR-0012`）。**驱动列声明（`OPEN-0231`/`0232` ✅ → `ADR-0028` 第 11/12 条后收敛）**：`TAB-FOOD.shelf_life` 是**食物类物品腐坏周期的唯一权威列**（单位游戏日，依赖 `INT-GAME-DAY`）；本列对 `category=食物` 的行是其**派生镜像**（`spoils=true` ⇔ `shelf_life` 有值，周期段逐行相等），两列不一致时以 `TAB-FOOD.shelf_life` 为准；非食物物品（生皮等）以本列为唯一来源。`TAB-EQUIPMENT.spoils` 同此口径。仓储速率乘数不落本表，走 `INT-SPOILAGE-MODEL` 第③层（`21-building 第 4.2.2 节③`） |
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

`spell_id` · `name` · `level`（0–6）· `casting_time_s` · `range` · `duration` · `concentration`(bool) · `save_or_attack`（`INT-SPELL-DC`）· `damage`（表达式，交 `INT-DAMAGE-PIPELINE`）· `damage_type`（`INT-DAMAGE-TYPE`）· `vigor_cost` · `cooldown_s`（`INT-SPELL-COOLDOWN`）· `upcast_note`（★**恒空、永不填值**：升环机制已取消 `14-magic 第 4.6 节`，`OPEN-0240` 结 → `ADR-0030` D-15 保留列位加标注，零改动收敛）· `class_list[]` · `ip_status`（SRD / 需改名 / 已改名，对应 `OPEN-0017`）· `release_first`(bool)（★**首发实装标记**：`OPEN-0206` 结 → `ADR-0030` D-6，首发 50 条核心=true，其余 233 条=false；清单见 `31-spells-README`）

## TAB-FOOD · 食物与 buff 表（从食物系统 第 6 章 的 52 道迁入）

`food_id` · `name` · `tier`（工艺档位，`INT-CRAFT-MULT` 四档；**与 `TAB-RECIPES.tier` 的科技档 `INT-TIER` 是两轴，不得互填**）· `hunger_recover` · `sanity_recover` · `buff_id`（→ buff 定义）· `slots`（体积轨顺延，留空）· `weight_kg` · `shelf_life`（**食物腐坏周期唯一权威列**，单位游戏日，依赖 `INT-GAME-DAY`；`TAB-ITEMS.spoils` 周期段对食物行是其派生镜像，见 `TAB-ITEMS.spoils` 行声明）· `raw_risk` · `ingredients[]` · `facility_id` · `price_gold`

## TAB-EQUIPMENT · 装备表（武器/护甲/工具，待装备系统填）

`equip_id` · `slot`（穿戴部位，`OPEN-0097` ✅已决：**13 槽位维持**、颈槽与护符槽**拆开**（颈管保暖防护、护符管功能法术），护甲轻中重仍按 `INT-TIER` 分档；权威见 `52-OPEN` 与 `24-equip-item` 第 1.1 节「十三个槽位」`[已定]`〔2026-11-11 状态同步：原只挂 ⚠ 号未记结论〕）· `ac_bonus` · `damage_dice` · `properties[]`（引用 `13-combat` 术语）· `str_req` · `stealth_disadv` · `weight_kg` · `rarity` · `durability` · `spoils`（派生镜像口径同 `TAB-ITEMS.spoils` 行声明）· `material_tier` · `cw` · `wp` · `sc` · `obtain`（★本批补列五件，`OPEN-0008` 执行，依据见下方补列说明）

> **装备表补列说明（2026-11-12 · 数据层欠账批 · `OPEN-0008` 执行）**：四分册（`36a`/`36b`/`35`/`32`）整稿入位时已含下列五列的值，但列契约无对应列（第二层 B6 报告项）。本批按既有已定定义体补列，**不新造语义**：
> - `material_tier`（材质档 M0–M4）：定义体 `24-equip-item 第 1.4 节「材质五档」`（`[已定]`，含 AC 加值/耐久系数/保暖/SC 系数表）。
> - `cw`（保暖值，整数）：`INT-WARMTH`（`OPEN-0229` ✅ → `ADR-0028` 第 9 条），逐件值由装备给、合计走 `FORM-STACK-01`。
> - `wp`（防水值，整数）：`INT-WETNESS`（同上）。
> - `sc`（气息索敌参数，整数）：`INT-SC-TRAILEFFECT`（`ADR-0012`），数值定义 `24-equip-item 第 2.4 节`。
> - `obtain`（获取途径，枚举 `制作` / `战利品·商店`）：`OPEN-0185`~`0188` ✅已决（第五批 A5 制作收缩），逐件标注已在分册 A/B v1.1 落齐。
>
> 五列均为**既有已定值的列位补齐**（R6 先立项后引用已满足），第二层按 `63-table-mapping` 同批补字段映射；`TAB-ITEMS` 不加这五列（装备身份行走 `TAB-EQUIPMENT`，`TAB-ITEMS` 只管物品总索引）。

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

## 跨表引用完整性检查（已脚本化：`tools/check_refs.py`，2026-11-12 数据层欠账批 A8 首跑通过）

- [x] `TAB-ITEMS.source_refs` 与 `TAB-CREATURES.drops` 双向闭合（无孤儿物品、无表外掉落）〔2026-11-12：537 种掉落物品全注册；植物/家畜/特殊生物来源不经 drops，属合法〕
- [x] `TAB-RECIPES.inputs` 全部能在 `TAB-ITEMS` 找到〔211 处引用，0 未注册〕
- [x] `TAB-FOOD.ingredients` 全部是 `category=材料/食物` 的物品〔211 处引用，0 违例〕
- [x] `TAB-ASSETS.row_ref` 全部能在七类业务表找到（无孤儿资产行）；反向：任何业务行缺整组绑定即计入"未绑"清单〔B1 有意延后：表无行，1964 业务行全计"未绑"，灰盒先行〕
- [x] `TAB-ASSETS` 同一 `row_ref` + `kind` 无重复行（`R1`）〔表无行，空真〕
- [x] 任何列出现裸"格"字 → 违规（R7）〔0 命中；容量语境改"份"、占地语境改"占地格"，见生成脚本 fix_ge〕

> 复跑：`python3 tools/check_refs.py`（退出码 0=全过）。⛔ 接缝计数为信息项不判违例：`OPEN-0139`（掉落概率转骰式）565 处、`OPEN-0108`（建造饥饿）63 处、`未给`（源稿未给值，不猜）4181 处。
