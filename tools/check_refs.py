#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_refs.py · 跨表引用完整性检查（30-SCHEMA 末尾 checklist 的脚本化，A8）
用法：python3 tools/check_refs.py
退出码：0=全过；1=有违例（明细打印）。
检查项（对应 30-SCHEMA「待补：跨表引用完整性检查」六项）：
  1. TAB-ITEMS.source_refs ↔ TAB-CREATURES.drops 双向闭合
  2. TAB-RECIPES.inputs 全部能在 TAB-ITEMS 找到
  3. TAB-FOOD.ingredients 全部是 category=材料/食物 的物品
  4. TAB-ASSETS.row_ref 全部能在七类业务表找到；反向列出"未绑"清单
  5. TAB-ASSETS 同 row_ref+kind 无重复行
  6. 任何列出现裸"格"字 → 违规（R7；占地格/背包格/格键等复合词豁免）
另附：行 ID 唯一性、⛔ 接缝计数（信息项，不判违例）。
"""
import re, os, sys, glob, collections

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a): return os.path.join(ROOT,*a)

def tables(paths):
    """读取 md 表 → {表名: [dict行]}；表名取文件首行标题里的 TAB-* 或文件名。"""
    out={}
    for path in paths:
        txt=open(path,encoding='utf-8').read()
        ls=txt.split('\n')
        header=None; rows=[]
        for l in ls:
            if not l.startswith('|'): header=None; continue
            c=[x.strip() for x in l.split('|')[1:-1]]
            if not c: continue
            if set(''.join(c).replace(' ',''))<=set('-:'): continue
            if header is None:
                header=c; continue
            if len(c)==len(header):
                rows.append(dict(zip(header,c)))
        key=os.path.basename(path)
        out[key]=rows
    return out

def load(prefix):
    return tables(sorted(glob.glob(P('30-DATA',prefix))))

def main():
    viol=[]
    items={}
    for f,rows in load('33-items-*.md').items():
        for r in rows:
            iid=r.get('item_id','')
            if iid in items: viol.append(f'[ID重复] TAB-ITEMS {iid} ({f})')
            items[iid]=r
    creatures={}
    for f,rows in load('37-creatures-*.md').items():
        for r in rows:
            cid=r.get('creature_id','')
            if cid in creatures: viol.append(f'[ID重复] TAB-CREATURES {cid} ({f})')
            creatures[cid]=r
    facilities={}
    for f,rows in load('34-facilities*.md').items():
        for r in rows: facilities[r.get('facility_id','')]=r
    recipes={}
    for f,rows in load('38-recipes*.md').items():
        for r in rows:
            if r.get('recipe_id','').startswith('REC-'): recipes[r['recipe_id']]=r
    foods={}
    for f,rows in load('39-food*.md').items():
        for r in rows: foods[r.get('food_id','')]=r
    equips={}
    for f,rows in load('40-equipment*.md').items():
        for r in rows: equips[r.get('equip_id','')]=r
    spells={}
    for f,rows in load('31-spells-*.md').items():
        for r in rows:
            sid=r.get('spell_id','')
            if sid.startswith('SP-'): spells[sid]=r
    print(f'行数: ITEMS {len(items)} / CREATURES {len(creatures)} / FACILITIES {len(facilities)} / RECIPES {len(recipes)} / FOOD {len(foods)} / EQUIP {len(equips)} / SPELLS {len(spells)}')

    # 1) source_refs ↔ drops 双向闭合
    drop_ids=set()
    for cid,r in creatures.items():
        for m in re.finditer(r'\{(IT-[^,}]+),',r.get('drops','')):
            drop_ids.add(m.group(1))
            if m.group(1) not in items:
                viol.append(f'[1] drops 引用未注册物品 {m.group(1)} ({cid})')
    for iid,r in items.items():
        for src in r.get('source_refs','').split(';'):
            src=src.strip()
            if src.startswith('CRE-') and src not in creatures:
                viol.append(f'[1] source_refs 引用未注册生物 {src} ({iid})')
    orphan=drop_ids-set(items.keys())
    if orphan: viol.append(f'[1] 掉落物品无 ITEMS 行: {sorted(orphan)[:10]}')
    # 反向：有 CRE 来源但不出现在任何 drops（信息项：植物/家畜来源合法）
    n_cre_src=sum(1 for r in items.values() if any(s.startswith('CRE-') for s in r.get('source_refs','').split(';')))
    print(f'[1] 掉落引用物品 {len(drop_ids)} 种；ITEMS 含 CRE 来源 {n_cre_src} 行（植物/家畜/特殊生物来源不经过 drops，属合法）')

    # 2) RECIPES.inputs → ITEMS
    n_in=0; miss=0
    for rid,r in recipes.items():
        for m in re.finditer(r'\{(IT-[^×}]+)×',r.get('inputs','')):
            n_in+=1
            if m.group(1) not in items:
                miss+=1; viol.append(f'[2] 配方输入未注册 {m.group(1)} ({rid})')
        if '⛔未注册' in r.get('inputs',''):
            viol.append(f'[2] 配方含未注册输入 ({rid})')
    print(f'[2] 配方输入引用 {n_in} 处，未注册 {miss}')

    # 3) FOOD.ingredients category
    n_fi=0; bad=0
    for fid,r in foods.items():
        for m in re.finditer(r'\{(IT-[^×}]+)×',r.get('ingredients','')):
            n_fi+=1
            it=items.get(m.group(1))
            if it is None:
                bad+=1; viol.append(f'[3] 食物原料未注册 {m.group(1)} ({fid})')
            elif it.get('category') not in ('材料','食物'):
                bad+=1; viol.append(f'[3] 食物原料类别非材料/食物: {m.group(1)}={it.get("category")} ({fid})')
    print(f'[3] 食物原料引用 {n_fi} 处，违例 {bad}')

    # 4/5) TAB-ASSETS（B1 有意延后：表无行时只报信息）
    allids=set(items)|set(creatures)|set(facilities)|set(recipes)|set(foods)|set(equips)|set(spells)
    assets=load('TAB-ASSETS*.md') if glob.glob(P('30-DATA','TAB-ASSETS*.md')) else {}
    nrows=sum(len(v) for v in assets.values())
    if nrows==0:
        print('[4/5] TAB-ASSETS 无绑定行（B1 有意延后，灰盒先行）；全部业务行计入"未绑"清单 =',len(allids))
    else:
        seen=set()
        for f,rows in assets.items():
            for r in rows:
                ref=r.get('row_ref',''); kind=r.get('kind','')
                if ref not in allids: viol.append(f'[4] 资产行引用未注册业务行 {ref}')
                k=(ref,kind)
                if k in seen: viol.append(f'[5] 资产行重复 {k}')
                seen.add(k)

    # 6) 裸"格"字（复合词豁免）
    OK_GE=re.compile(r'占地格|背包格|格键|格位|格子|格数|风格|规格|格式|价格|严格|性格|格斗| grids?')
    n_ge=0
    for path in sorted(glob.glob(P('30-DATA','3[3-9]-*.md'))+glob.glob(P('30-DATA','4[01]-*.md'))):
        for i,l in enumerate(open(path,encoding='utf-8'),1):
            if not l.startswith('|'): continue
            for m in re.finditer(r'格',l):
                s=max(0,m.start()-2); ctx=l[s:m.end()+2]
                if not OK_GE.search(ctx):
                    n_ge+=1
                    if n_ge<=10: viol.append(f'[6] 裸"格"字 {os.path.basename(path)}:{i} …{ctx}…')
    print(f'[6] 裸"格"字命中 {n_ge}（复合词豁免后）')

    # 信息项：⛔ 接缝计数
    seam=collections.Counter()
    for path in glob.glob(P('30-DATA','3[3-9]-*.md'))+glob.glob(P('30-DATA','4[01]-*.md')):
        t=open(path,encoding='utf-8').read()
        for m in re.finditer(r'⛔(OPEN-\d+|未给)',t):
            seam[m.group(1)]+=1
    print('[信息] ⛔ 接缝分布:',dict(seam))

    if viol:
        print(f'\n违例 {len(viol)} 条:')
        for v in viol[:60]: print(' ',v)
        if len(viol)>60: print(f'  …其余 {len(viol)-60} 条')
        sys.exit(1)
    print('\n全部通过 ✓')
    sys.exit(0)

if __name__=='__main__':
    main()