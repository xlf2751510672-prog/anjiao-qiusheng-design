#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_tables.py · 数据层欠账批（A2–A5）表生成管线
================================================
从 20-SYSTEM 三份系统稿与 30-DATA 四分册抽取数据行，生成：
  33-items-*.md      TAB-ITEMS 物品总索引（A2）
  34-facilities-*.md TAB-FACILITIES 设施表（A3）
  37-creatures-*.md  TAB-CREATURES 生物表（A4）
  38-recipes-food.md TAB-RECIPES 食谱表（A5）
  39-food.md         TAB-FOOD 食物与 buff 表（A5）
  40-equipment.md    TAB-EQUIPMENT 装备表（A7 列对齐）
  41-consumables.md  消耗品表（A7，TAB-ITEMS category=其他）

纪律（90-DOC-RULES）：
  R1  表只填值，规则留系统稿；恢复量由 22-food 第 1.2 节公式推出，不手抄。
  R2  引用只用行 ID / INT-* / 库内节引用。
  R3  行 ID 沿用既有短编号（L1/W1/P1/Z01…）加命名空间，永不复用。
  R4  主观起始值标 [初值]；未定值留 ⛔OPEN-* 接缝，不猜值。
  R10 作废内容留痕，不静默删除。

用法：python3 tools/gen_tables.py [--check]
  --check 只抽取统计、不写文件。
"""
import re, os, sys, json, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a): return os.path.join(ROOT, *a)
def read(f): return open(P(f), encoding='utf-8').read()
def lines(f): return read(f).split('\n')

def cells(l):
    return [x.strip() for x in l.split('|')[1:-1]]

def clean(s):
    """去掉 markdown 强调与多余空白，保留行内留痕标记。"""
    s = s.replace('**', '').strip()
    return s

def item_name(s):
    """物品名清洗：去括注与状态标签（装备/消耗品注册用）。"""
    s = clean(s)
    s = re.sub(r'\s*\[[^\]]*\]', '', s)
    s = re.sub(r'（[^）]*）', '', s)
    return s.strip()

def is_placeholder(s):
    return s.strip() in ('—','-','------','无','') 

# ---------------------------------------------------------------- 生态抽取
BIOME_BY_CH = {3:'温带森林',4:'草原',5:'荒漠',6:'沼泽',7:'极寒',8:'海岸',9:'山地'}
DANGER_MAP = {'Ⅰ':'Ⅰ','Ⅱ':'Ⅱ','Ⅲ':'Ⅲ','Ⅳ':'Ⅳ','Ⅴ':'Ⅴ'}

def parse_ecology():
    ls = lines('20-SYSTEM/23-ecology.md')
    sec2=sec3=None; cur=None; mode=None
    creatures=[]; plants=[]
    for i,l in enumerate(ls):
        m2=re.match(r'^## (\d+)\. ',l); m3=re.match(r'^### (\d+\.\d+) ',l)
        m4=re.match(r'^#### (\d+\.\d+\.\d+[a-z]?) (.+)',l)
        if m2: sec2=int(m2.group(1)); sec3=None; cur=None; mode=None; continue
        if m3: sec3=m3.group(1); cur=None; mode=None; continue
        if m4 and sec2 in BIOME_BY_CH:
            cur={'sec':m4.group(1),'title':clean(m4.group(2)),'ch':sec2,
                 'attrs':{},'drops':[],'line':i+1,'prose':[]}
            creatures.append(cur); mode=None; continue
        if cur is None: continue
        if l.startswith('|'):
            c=cells(l)
            if len(c)==2 and c[0]=='项目': mode='attr'; continue
            if len(c)==7 and c[0]=='产出物': mode='drop'; continue
            if c and set(''.join(c).replace(' ',''))<=set('-:'): continue
            if mode=='attr' and len(c)==2: cur['attrs'][c[0]]=c[1]
            elif mode=='drop' and len(c)==7: cur['drops'].append([clean(x) for x in c])
            else: mode=None
        elif l.startswith('>'):
            cur['prose'].append(l)
        elif l.strip() and not l.startswith('#'):
            cur['prose'].append(l); mode=None
    # 地牢三层（9 列表）
    dungeon=[]
    sec=None; last_bio=None; last_attr=None
    for i,l in enumerate(ls):
        m3=re.match(r'^### (10\.[234]) (.+)',l)
        if m3: sec=m3.group(1); last_bio=None; continue
        if sec and l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if c and c[0] in ('生物','生物／资源'): continue
            if c and set(''.join(c).replace(' ',''))<=set('-:'): continue
            if len(c)==9:
                if c[0]: last_bio=c[0]; last_attr=c[1]
                if c[2] and c[2]!='—' and last_bio:
                    dungeon.append({'sec':sec,'bio':last_bio,'attr':last_attr,
                                    'drop':c[2:]})
        elif sec and l.startswith('## '): sec=None
    # 特殊生物（12 种）
    special=[]
    in11=False
    for l in ls:
        if re.match(r'^## 11\. ',l): in11=True; continue
        if in11 and l.startswith('## '): in11=False
        if in11 and l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if len(c)==6 and c[0].isdigit():
                special.append({'n':c[0],'name':c[1],'habitat':c[2],'danger':c[3],
                                'anchor':c[4],'products':c[5]})
    # 家畜（12.2 / 12.3）
    livestock=[]; lv7=[]
    in122=in123=False
    for l in ls:
        if re.match(r'^### 12\.2 ',l): in122=True; continue
        if re.match(r'^### 12\.3 ',l): in122=False; in123=True; continue
        if in123 and l.startswith('## '): in123=False
        if in122 and l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if len(c)==5 and c[0] not in ('物种',''): livestock.append(c)
        if in123 and l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if len(c)==7 and c[0] not in ('产出物',''): lv7.append(c)
    # 矿点 N1–N13
    mines=[]
    for i,l in enumerate(ls):
        if l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if len(c)==8 and re.match(r'^N\d+$',c[0]):
                mines.append(c)
    # 奇物 Q1–Q7（项目/内容 块）
    wonders=[]; curw=None
    for l in ls:
        m=re.match(r'^#### (Q\d) · (.+)',l)
        if m: curw={'id':m.group(1),'name':clean(m.group(2)),'kv':{}}; wonders.append(curw); continue
        if curw is not None and l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if len(c)==2 and c[0] not in ('项目',''):
                curw['kv'][c[0]]=c[1]
        elif l.startswith('### ') and curw is not None and not l.startswith('#### '):
            curw=None
    # 植物（3.3–9.3 八列表）
    plants=[]; psec=None; plast=None; pheader=False
    for i,l in enumerate(ls):
        m=re.match(r'^### ([3-9]\.3) ',l)
        if m: psec=m.group(1); plast=None; pheader=False; continue
        if re.match(r'^#{2,3} ',l) and not re.match(r'^### [3-9]\.3',l):
            if psec and not re.match(r'^### [3-9]\.',l): psec=None
            continue
        if psec and l.startswith('|'):
            c=[clean(x) for x in cells(l)]
            if c and c[0] in ('树种','植物','菌类'): pheader=True; continue
            if c and set(''.join(c).replace(' ',''))<=set('-:'): continue
            if pheader and len(c)==8:
                if c[0]: plast=c[0]
                if c[2] and plast:
                    plants.append({'sec':psec,'plant':plast,'drop':c[2:]})
        elif psec and not l.startswith('|') and l.strip() and not l.startswith('>'):
            pheader=False
    return dict(creatures=creatures,dungeon=dungeon,special=special,
                livestock=livestock,lv7=lv7,mines=mines,wonders=wonders,plants=plants)

# ---------------------------------------------------------------- 掉落行解析
def parse_weight(s):
    """'0.2 kg' / '12.0 kg' / '4.0' / '1,200' → float kg；区间/变动 → None"""
    if s is None: return None
    s=clean(str(s)).replace(',','').replace('，','')
    m=re.search(r'([\d.]+)\s*kg',s)
    if m: return float(m.group(1))
    m=re.fullmatch(r'([\d.]+)',s)
    if m: return float(m.group(1))
    return None

def parse_shelf(s):
    """'2 天' → 2；'—' → None（不腐）；区间 → 原文"""
    s=s.strip()
    if s in ('—','-',''): return None
    m=re.fullmatch(r'(\d+)\s*[天日]',s)
    if m: return int(m.group(1))
    return s

def parse_prob(s):
    """★OPEN-0139 结（ADR-0030 D-12）：概率文本 → INT-DIE-ROLL 骰式。
    纯百分数 N% → d100≤N（100%→必掉）；条件文本保留条件＋按关键词给 d100 阈值 [初值]。
    所有阈值 [初值] 交玩测；条件语义（季节/性别/拾取/驯捕）保留供实装判定。"""
    s=s.strip()
    if not s or s in ('—','-','⛔未给'): return '⛔未给'
    m=re.fullmatch(r'(\d+(?:\.\d+)?)\s*%',s)
    if m:
        n=float(m.group(1))
        if n>=100: return '必掉'
        if n<=0: return '不掉'
        return f'd100≤{int(n)}'
    # 条件文本：保留条件 + 默认阈值（关键词分级）
    cond=s
    if re.search(r'拾取|栖地|巢区|脱落|挖掘|掘洞',s): th=100      # 环境拾取，可得即必掉
    elif re.search(r'驯捕|捕获|活体|处理熟练|熟练',s): th=60       # 需操作/检定
    elif re.search(r'\d+\s*%',s):
        mm=re.search(r'(\d+(?:\.\d+)?)\s*%',s); th=int(float(mm.group(1)))  # 条件内含百分数
    else: th=80                                                  # 季节/性别等条件产出默认
    if th>=100: return f'{cond}·必掉'
    return f'{cond}·d100≤{th}'

# ---------------------------------------------------------------- 物品注册表
class Items:
    def __init__(self):
        self.rows={}          # name -> row dict
        self.order=[]
        self.aliases={}       # 别名 -> 正名
    def reg(self,name,category,weight=None,shelf='?',tags=None,src=None,
            value=None,rarity=None,initial=False,note=None):
        name=clean(name)
        if name in self.aliases: name=self.aliases[name]
        if name not in self.rows:
            self.rows[name]={'name':name,'category':category,'weight':weight,
                'shelf':shelf,'tags':tags or [],'src':[],'use':[],
                'value':value,'rarity':rarity,'initial':initial,'note':note,
                'stack':None,'dura':None}
            self.order.append(name)
        r=self.rows[name]
        if weight is not None and r['weight'] is None: r['weight']=weight
        if shelf!='?' and r['shelf']=='?': r['shelf']=shelf
        if value is not None and r['value'] is None: r['value']=value
        if rarity and not r['rarity']: r['rarity']=rarity
        if tags:
            for t in tags:
                if t not in r['tags']: r['tags'].append(t)
        if src and src not in r['src']: r['src'].append(src)
        if initial: r['initial']=True
        if note and not r['note']: r['note']=note
        return r
    def alias(self,alt,main):
        self.aliases[clean(alt)]=clean(main)
    def add_use(self,name,use):
        name=clean(name)
        if name in self.aliases: name=self.aliases[name]
        if name in self.rows and use not in self.rows[name]['use']:
            self.rows[name]['use'].append(use)

def main():
    eco=parse_ecology()
    print('生物条目',len(eco['creatures']),'地牢行',len(eco['dungeon']),
          '特殊生物',len(eco['special']),'家畜',len(eco['livestock']),
          '家畜七字段',len(eco['lv7']),'矿点',len(eco['mines']),'奇物',len(eco['wonders']))
    names=collections.Counter()
    for c in eco['creatures']:
        for d in c['drops']: names[d[0]]+=1
    for d in eco['dungeon']: names[d['drop'][0]]+=1
    for d in eco['lv7']: names[d[0]]+=1
    print('生态侧唯一产出物名',len(names))
    if '--check' in sys.argv:
        json.dump(eco,open('/tmp/eco_full.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
        print('已存 /tmp/eco_full.json')
        return
    food=parse_food()
    a36=parse_36a(); b36=parse_36b(); c35=parse_35(); build=parse_build()
    IT=build_items(eco,food,a36,b36,c35,build)
    np=fill_prices(IT)
    print('物品总数',len(IT.rows),'｜补价',np,'件（ADR-0030 D-13，[初值]）')
    recs,foods,report=build_recipes_food(food,IT)  # 先注册 use_refs
    write_items(IT)
    write_creatures(eco,IT)
    write_facilities(build)
    write_recipes_food(food,IT)
    write_equipment(a36,b36)
    write_consumables(c35)

# ---------------------------------------------------------------- 食物稿抽取
def parse_food():
    ls = lines('20-SYSTEM/22-food.md')
    ing=[]; proc=[]; recipes=[]; buffs=[]; appendix={}
    sec=None; header=None
    for l in ls:
        m=re.match(r'^#{2,4} (.+)',l)
        if m: sec=m.group(1); header=None; continue
        if not l.startswith('|'): continue
        c=[clean(x) for x in cells(l)]
        if not c: continue
        if set(''.join(c).replace(' ',''))<=set('-:'): continue
        if c[0]=='食材': header=c; continue
        if c[0]=='加工品': header=c; continue
        if c[0]=='菜名': header=c; continue
        if c[0]=='编号' and sec and '4.3' in sec: header=c; continue
        if c[0]=='编号' and sec and '附录 A' in sec: header=c; continue
        if header is None: continue
        if header[0]=='食材' and sec and re.match(r'^[A-J] ',sec):
            d=dict(zip(header,c)); d['group']=sec[0]; ing.append(d)
        elif header[0]=='加工品' and sec and '2.3' in sec:
            proc.append(dict(zip(header,c)))
        elif header[0]=='菜名' and sec and re.match(r'^6\.[1-6]',sec):
            d=dict(zip(header,c)); d['layer']=sec; recipes.append(d)
        elif header[0]=='编号' and sec and '4.3' in sec and re.match(r'^[A-E]\d',c[0]):
            # 源稿表头 6 列但数据 5 格（缺"增益名"列）：按实际列位读取
            if len(c)==5:
                buffs.append({'编号':c[0],'增益名':c[0],'数值':c[1],'时长':c[2],'现实依据':c[3],'来源食材／代表菜':c[4]})
            else:
                buffs.append(dict(zip(header,c)))
        elif header[0]=='编号' and sec and '附录 A' in sec and re.match(r'^[ZDCSPL]\d',c[0]):
            appendix[c[1]]=dict(zip(header,c))
    return dict(ing=ing,proc=proc,recipes=recipes,buffs=buffs,appendix=appendix)

# 配方串解析：'生牛肉 200 g + 盐 4 g + 水 700 g'
QTY_RE = re.compile(r'([\d.]+)\s*(kg|g|枚|只|对|段|份|张|个|颗|块|条|杯|勺|把|瓶|支|根|片|碗|壶|巢|副|具|件|束|囊|掌|尾|枚（[\d.]+\s*g）)?')
def parse_recipe_string(s):
    """返回 [(名称, 数量, 单位, 克数or None)]；解析不了的整段保留原文。"""
    s=clean(s)
    parts=re.split(r'\s*\+\s*',s)
    out=[]
    for p in parts:
        p=p.strip()
        if not p: continue
        # 括注内的克数优先（如"蛋 3 枚（165 g）"）
        mg=re.search(r'（([\d.]+)\s*g）',p)
        p2=re.sub(r'（[^）]*）','',p).strip()
        m=re.match(r'^(.+?)\s*([\d.]+)\s*(kg|g|枚|只|对|段|份|张|个|颗|块|条|杯|勺|把|瓶|支|根|片|碗|壶|巢|副|具|件|束|囊|掌|尾)?$',p2)
        if m:
            name=m.group(1).strip(); qty=float(m.group(2)); unit=m.group(3) or '份'
            g = qty*1000 if unit=='kg' else (qty if unit=='g' else None)
            if mg: g=float(mg.group(1))
            out.append((name,qty,unit,g))
        else:
            out.append((p2,None,None,None))
    return out

# 工艺倍率与恢复公式（22-food 第 1.2 节，INT-CRAFT-MULT）
CRAFT_MULT={0:1.00,1:1.50,2:2.20,3:1.20}
def recover_hunger(main_g,main_k,subs,craft):
    """subs=[(g,k)]；单调系数首食 ×1.00；封顶 40（公式本体在 22-food 第 1.2 节）"""
    v=0.042*(main_g*main_k+sum(g*k*0.3 for g,k in subs))*CRAFT_MULT[craft]*1.00
    return min(40,round(v))

# ---------------------------------------------------------------- 建造稿抽取
FAC_SHORT = {  # 21-building 第 2.2.4 节「设施表建价缩写」
 '石':'石料','砂':'砂','黏':'黏土','燃':'燃料矿','沥':'沥青脂','铁':'铁矿','铜锡':'铜锡矿',
 '杂':'杂金属','助':'助剂','硝':'硝硫化','磨':'磨料','宝':'宝石',
 '原':'原木','板':'木板','砖':'黏土砖','罐':'陶罐','炭':'木炭','布':'布料','绳':'麻绳','玻':'玻璃','青':'青铜件',
 '旧板':'旧木板','钉':'铁钉','片':'金属片','簧':'弹簧','管':'管道','轴':'轴','线':'绝缘线',
 '秘':'秘银','寒':'寒铁','辐':'辐光晶','活':'活木','精':'精金','文':'古文书','丝':'洞穴蛛丝',
 '纤':'生纤维','草':'干草','皮':'兽皮','胶':'动物胶','蜡':'蜂蜡','油':'油脂','盐':'盐','废':'废料','弦':'弓弦','羽':'禽羽',
 '棉':'棉','土':'泥土','药草':'药草','孢子':'孢子','腐木':'腐木','桑叶':'桑叶','竹':'竹','刀':'刀具','酒精':'酒精','墨':'墨块','书':'书籍','肠衣':'肠衣'}

def parse_build():
    ls = lines('20-SYSTEM/21-building.md')
    facs=[]; dt=[]; tier={}; extra82=[]
    sec=None; sub=None; header=None
    FAC_HEADERS={('设施','占地'),('阶','设施'),('设施','解锁配方域'),('设施','产能')}
    for l in ls:
        m=re.match(r'^#{2,4} (.+)',l)
        if m:
            t2=m.group(1)
            if re.match(r'^4\.',t2) or re.match(r'^附录A',t2) or re.match(r'^8\.2',t2): sec=t2
            sub=t2; header=None; continue
        if not l.startswith('|'):
            header=None; continue
        c=[clean(x) for x in cells(l)]
        if not c: continue
        if set(''.join(c).replace(' ',''))<=set('-:'): continue
        if sec and sec.startswith('附录A') and c[0] in ('T0','T1','T2','T3','T4','T5'):
            nm=re.sub(r'（L[^）]*）','',c[1]).strip()
            tier[nm]=c[0]; tier[c[1]]=c[0]; continue
        if tuple(c[:2]) in FAC_HEADERS and (
            ('建价' in ''.join(c)) or ('升级/建价' in ''.join(c))
            or ('解锁配方域' in ''.join(c)) or ('产能' in ''.join(c))):
            header=c; continue
        if c[0]=='编号' and sub and '4.9.2b' in sub: header=c; continue
        if header is None: continue
        if header[0]=='编号' and sub and '4.9.2b' in sub and re.match(r'^DT\d+$',c[0]):
            dt.append(dict(zip(header,c))); continue
        if sec and sec.startswith('8.2') and header[0]=='设施' and len(c)==3:
            extra82.append(dict(zip(header,c))); continue
        if sec and re.match(r'^4\.',sec) and header[0] in ('阶','设施'):
            d=dict(zip(header,c))
            name=d.get('设施','')
            if not name or name.startswith('~~'): continue
            d['_sec']=sec; d['_sub']=sub
            facs.append(d)
    return dict(facs=facs,dt=dt,tier=tier,extra82=extra82)

def parse_cost(s):
    """'砖20 石30 炭8' / '↑ 草4 原3 石6' → [(族名,数量)]；解析不了保留原文"""
    s=clean(s).lstrip('↑').strip()
    s=re.sub(r'（[^）]*）','',s)
    out=[]
    for tok in re.split(r'\s+',s):
        if not tok: continue
        m=re.match(r'^(.+?)\s*([\d.]+)$',tok)
        if m:
            short=m.group(1); q=float(m.group(2))
            out.append((FAC_SHORT.get(short,short),q))
        else:
            out.append((tok,None))
    return out

def parse_work(s):
    """'40s(20)·重12' → (40,20,'重12')"""
    m=re.search(r'(\d+)\s*s\s*[（(](\d+)[)）]\s*[·.]\s*(\S+)',clean(s))
    if m: return int(m.group(1)),int(m.group(2)),m.group(3)
    m=re.search(r'(\d+)\s*s',clean(s))
    if m: return int(m.group(1)),None,None
    return None,None,clean(s)

def parse_cycle(s):
    """节拍 → 实时秒；游戏时/日标注依赖 INT-GAME-DAY"""
    s=clean(s)
    m=re.fullmatch(r'(\d+(?:\.\d+)?)\s*s',s)
    if m: return int(float(m.group(1))),''
    m=re.fullmatch(r'(\d+(?:\.\d+)?)\s*min',s)
    if m: return int(float(m.group(1))*60),''
    m=re.search(r'(\d+(?:\.\d+)?)\s*分钟',s)
    if m: return int(float(m.group(1))*60),''
    m=re.search(r'(\d+(?:\.\d+)?)\s*游戏时',s)
    if m: return None,f'{m.group(1)} 游戏时（INT-GAME-DAY：1 游戏时=120 s）'
    m=re.search(r'(\d+(?:\.\d+)?)\s*h',s)
    if m: return None,f'{m.group(1)} 游戏时（INT-GAME-DAY）'
    return None,s

# ---------------------------------------------------------------- 分册抽取
def parse_fascicle(f, idpat):
    """通用：按表头 '#'+行ID 模式抽取数据行，返回 [(id, dict)]"""
    ls=lines(f); out=[]; header=None; sec=None
    for l in ls:
        m=re.match(r'^#{2,3} (.+)',l)
        if m: sec=m.group(1); header=None; continue
        if not l.startswith('|'): continue
        c=[clean(x) for x in cells(l)]
        if not c: continue
        if set(''.join(c).replace(' ',''))<=set('-:'): continue
        if c[0]=='#': header=c; continue
        if header and re.match(idpat,c[0]):
            d=dict(zip(header,c)); d['_sec']=sec; out.append((c[0],d))
    return out

def parse_36a():
    rows=parse_fascicle('30-DATA/36a-armor.md', r'^(Hd|L|M|H|C|S|G|B|N|K|W|P|R|A|U|V|X)\d+$')
    # 去重：同一 ID 只取第一次（正文表），统计核对表不会匹配（首列不是 ID）
    seen={}; out=[]
    for i,d in rows:
        if i in seen: continue
        seen[i]=1; out.append((i,d))
    return out

def parse_36b():
    rows=parse_fascicle('30-DATA/36b-weapons.md', r'^(UW|Am|DT|S|W|R|P|T)\d+$')
    seen={}; out=[]
    for i,d in rows:
        if i in seen: continue
        seen[i]=1; out.append((i,d))
    return out

def parse_35():
    rows=parse_fascicle('30-DATA/35-consumables.md', r'^(P|E|T|C|B)\d+$')
    seen={}; out=[]
    for i,d in rows:
        if i in seen: continue
        seen[i]=1; out.append((i,d))
    return out

# ---------------------------------------------------------------- 物品总表构建
def iid_of(nm,IT=None):
    if IT is not None:
        nm=IT.aliases.get(nm,nm)
    return 'IT-'+re.sub(r'[^一-鿿A-Za-z0-9]','',nm)

def tag_category(tags, name):
    t=tags if isinstance(tags,str) else '／'.join(tags)
    if '食材' in t or '调味' in t: return '食物'
    return '材料'

def build_items(eco, food, a36, b36, c35, build):
    IT=Items()
    # 别名（食物稿实名 → 生态稿掉落名；只对齐同一物的写法差异）
    ALIAS={
      '生牛肉':'生牛肉（躯体）','生狍肉':'生狍肉（躯体）','骨髓':'牛骨髓',
      '生鸡肉':'生鸡肉','鲜藻':'藻团','绿藻团':'藻团','蛋':'鸡蛋',
      '野蜂蜜':'野生蜂蜜','蜂蜜':'野生蜂蜜','盐':'天然盐霜','香辛料':'香辛料',
      '生鱼肉':'生鱼肉（厚片）','生鱿鱼肉':'生鱿鱼肉（筒）','生鲑肉':'生鲑肉（橙脂厚切）',
      '生鳗肉':'生鳗肉（高脂）','熊掌':'熊掌（生）','走禽蛋':'走禽蛋（完整巢）',
      '生狍里脊':'生狍里脊（精肉）','松鸡肉胸':'松鸡肉胸（优选）','生鸡胸':'生鸡胸（精肉）',
      '生鸡腿':'生鸡腿（双）','鲟鱼籽':'鲟鱼籽（黑珍）','鲑鱼籽':'鲑鱼籽（整囊）',
      '生河狸肉':'生河狸肉（尾）','旱獭蛰伏脂':'旱獭蛰伏脂（秋末限定）',
      '生雁肉':'生雁肉（禽肉·野味）','生蟹肉':'生蟹肉（少量）／蟹螯',
      '触腕':'触腕（吸盘）','生盲鱼肉':'生盲鱼肉','蜥肉':'蜥肉／生蜥肉',
      '牛血':'牛血／鹿血／马血／驯鹿血块','混合果仁':'混合果仁',
      '松脂烟料':'松脂烟料','渍苜蓿':'渍苜蓿','荷叶':'荷叶','净水':'净水','脏水':'脏水',
      '酒精':'酒精','树脂':'松脂','酸':'酸液','轻毒':'轻毒（泛指）',
      '辣椒':'辣根块茎','薄荷':'野芥末籽','龟甲粉':'龟甲粉','兽骨粉':'兽骨粉',
      '奶':'牛奶','水':'净水','菰米':'菰米（野稻米）','蝗虫':'蝗虫（食用）',
      '松针':'松针（束）','鱼鳔胶':'鱼鳔（大胶囊）','熊掌 2 只取掌肉':'熊掌（生）',
      '野蒜':'野蒜头','鲜海带':'鲜海带／紫菜／干海带','干海带':'鲜海带／紫菜／干海带',
      '紫菜':'鲜海带／紫菜／干海带','蛋液':'鸡蛋','野蜂蜜':'野生蜂蜜',
      '猫头鹰夜眼晶粉':'猫头鹰夜眼晶粉','凝泪晶粉':'凝泪晶粉','幽脉角粉':'幽脉角粉',
      '夜眼晶':'猫头鹰夜眼晶','鱼肝油':'鱼肝油','狐腺':'狐臊腺',
      '熊爪/熊牙':'熊爪','辣椒/辣根':'辣根块茎','薄荷/野芥末籽':'野芥末籽',
    }
    for k,v in ALIAS.items(): IT.alias(k,v)
    # 1) 生态掉落行（权威：正文掉落表）
    for c in eco['creatures']:
        cid=f"CRE-{c['sec'].replace('.','-')}"
        for d in c['drops']:
            name,qty,prob,w,shelf,tags,qual=d
            cat=tag_category(tags,name)
            IT.reg(name,cat,weight=parse_weight(w),shelf=parse_shelf(shelf),
                   tags=[t for t in re.split(r'[／/]',tags) if t],src=cid,
                   note=f'品质:{qual}' if qual not in ('普通','') else None)
    for d in eco['dungeon']:
        cid=f"CRE-DUN-{d['sec'].replace('.','-')}-{re.sub(r'[^一-鿿A-Za-z0-9]','',d['bio'])[:8]}"
        name,qty,prob,w,shelf,tags,qual=d['drop']
        IT.reg(name,tag_category(tags,name),weight=parse_weight(w),shelf=parse_shelf(shelf),
               tags=[t for t in re.split(r'[／/]',tags) if t],src=cid)
    for d in eco['lv7']:
        name,qty,prob,w,shelf,tags,qual=d
        if is_placeholder(name): continue
        IT.reg(name,tag_category(tags,name),weight=parse_weight(w),shelf=parse_shelf(shelf),
               tags=[t for t in re.split(r'[／/]',tags) if t],src='LIV-12.3')
    # 1b) 植物掉落行
    for p in eco['plants']:
        pid=f"PLT-{p['sec'].replace('.','-')}-{re.sub(r'[^一-鿿A-Za-z0-9]','',p['plant'])[:8]}"
        name,qty,prob,w,shelf,tags=p['drop']
        if is_placeholder(name): continue
        IT.reg(name,tag_category(tags,name),weight=parse_weight(w),shelf=parse_shelf(shelf),
               tags=[x for x in re.split(r'[／/]',tags) if x],src=pid)
    # 2) 矿点主产/副产（族名行）
    for m in eco['mines']:
        nid=m[0]
        fam=re.search(r'`([^`]+)`',m[1])
        main_name=fam.group(1) if fam else re.sub(r'（.*?）','',m[1]).strip()
        wmain=re.search(r'单件重[^0-9]*([\d.]+)',m[4])
        IT.reg(main_name,'材料',weight=float(wmain.group(1)) if wmain else None,
               shelf=None,tags=['矿产族'],src=nid,
               note='族名行：族内子项互换只影响品质档（M-3）；单件重按形态区间，见矿点行')
    # 3) 奇物
    for w in eco['wonders']:
        nm=re.sub(r'（.*?）','',w['name']).strip()
        IT.reg(nm,'材料',tags=['奇物','T4'],src=w['id'],rarity='极稀',
               note='地牢专属，不再生（23-ecology 第 17 节）')
    IT.reg('洞穴蛛丝','材料',weight=0.1,tags=['奇物','T4'],src='Q7',rarity='极稀',
           note='23-ecology 第 17.4 节；遇火即断')
    # 4) 特殊生物核心产出（无七字段者留 ⛔）
    for s in eco['special']:
        prods=re.sub(r'（[^）]*）','',s['products'])
        for p in re.split(r'[、，]',prods):
            p=clean(p).strip()
            if not p or len(p)>16: continue
            IT.reg(p,'材料',tags=['特殊材料','特殊生物'],src=f"CRE-SP-{s['n']}",
                   note='七字段未给 ⛔OPEN-0139（23-ecology 第 11 节只列核心产出）')
    # 5) 食物稿天然食材（系数/保质期覆盖）
    for d in food['ing']:
        nm=d['食材']
        shelf=d.get('保质期','?')
        sh=None if shelf in ('—','') else shelf
        IT.reg(nm,'食物',shelf=sh if sh else '?',tags=['食材'],src='FOOD-2.2')
        r=IT.rows.get(IT.aliases.get(nm,nm))
        if r is not None:
            r['coef']=d.get('系数','')
            if d.get('单件重') and r['weight'] is None:
                r['weight']=parse_weight(d['单件重'])
    # 组合名行拆分：生态侧已有各成员者，组合行降为别名组
    for nm in list(IT.order):
        r=IT.rows[nm]
        if r['category']!='食物' or '／' not in nm: continue
        members=[m.strip() for m in nm.split('／')]
        have=[m for m in members if m in IT.rows and m!=nm]
        if len(have)>=2:
            for m in have:
                IT.rows[m]['src']=list(dict.fromkeys(IT.rows[m]['src']+r['src']))
                if IT.rows[m].get('coef') in (None,'') and r.get('coef'):
                    IT.rows[m]['coef']=r['coef']
                if IT.rows[m]['shelf']=='?' and r['shelf']!='?':
                    IT.rows[m]['shelf']=r['shelf']
            r['note']=(r.get('note') or '')+' 组合行：成员各建独立行（22-food 第 2.2 节 G 组注）'
    # H 坚果段（行内文本）
    for nm,k in [('榛子','0.8'),('橡实','0.8'),('榉实','0.8'),('松藏果仁','0.8'),
                 ('松鸦藏果','0.8'),('松塔（带子）','0.8'),('蓟籽','0.7'),('紫囊籽','0.6')]:
        r=IT.reg(nm,'食物',tags=['食材','坚果种子'],src='FOOD-2.2-H')
        r['coef']=k
    # 6) 加工品 17
    for d in food['proc']:
        nm=d['加工品']
        sh=d.get('保质期','?')
        IT.reg(nm,'食物',shelf=None if sh in ('—','∞','') else sh,
               tags=['加工品'],src='FOOD-2.3')
        r=IT.rows[nm]; r['coef']=d.get('系数','')
    # 7) 食谱成品 63
    for d in food['recipes']:
        nm=re.sub(r'〔[^〕]*〕','',d['菜名']).strip()
        ap=food['appendix'].get(d['菜名']) or food['appendix'].get(nm)
        rid=ap['编号'] if ap else None
        sh=d.get('保质',d.get('保质期','?'))
        IT.reg(nm,'食物',shelf=parse_shelf(sh.replace('日','天')) if sh not in ('?','') else '?',
               tags=['料理'],src=(f'REC-{rid}' if rid else 'REC-?'))
        r=IT.rows[nm]; r['recipe_id']=rid
    # 8) 建造中间件与 T3 回收件（21-building 第 2.2 节分层）
    MID={'原木':('T1',None),'木板':('T2',None),'黏土砖':('T2',None),'石砖':('T2',None),
      '再生砖':('T2',None),'陶罐':('T2',None),'陶锅':('T2',None),'木炭':('T2',None),
      '布料':('T2',None),'麻绳':('T2',None),'玻璃':('T2',None),'青铜件':('T2',None),
      '铁锭':('T2',None),'优质钢件':('T2',None),'生纤维':('T1',None),'干草':('T0',None),
      '兽皮':('T1',None),'泥土':('T0',None),'废料':('T2',None),'柴火':('T2',None),
      '箭镞':('T2',None),'箭杆':('T2',None),'羽尾':('T2',None),'线':('T2',None),
      '旧木板':('T3',None),'铁钉':('T3',None),'金属片':('T3',None),'弹簧':('T3',None),
      '管道':('T3',None),'轴':('T3',None),'绝缘线':('T3',None),'书籍':('T3',None),
      '木桶':('T2',None),'堆肥':('T2',None),'肥料':('T2',None),'骨粉':('T2',None),
      '骨灰':('T2',None),'绷带':('T2',None),'面罩':('T2',None),'丝线':('T2',None),
      '锯末':('T2',None),'碎石':('T1',None),'碎砖':('T2',None),'焦油':('T2',None),
      '炉渣':('T2',None),'鞣剂':('T2',None),'净皮':('T2',None),'鞣革':('T2',None),
      '硬化革':('T2',None),'层压革':('T2',None),'防水革':('T2',None),'生皮':('T1',5),
      '肠衣':('T1',None),'药草':('T1',None),'蜂蜡':('T1',None),'油脂':('T2',10),
      '动物胶':('T2',None),'酸液':('T2',None),'碱':('T2',None),'松香':('T2',None),
      '硝硫化制品':('T2',None),'种子':('T1',None),'饲料':('T2',None),'干草（饲料）':('T2',None),
      '棉':('T1',None),'竹':('T1',None),'桑叶':('T1',None),'孢子':('T1',None),
      '腐木':('T1',None),'墨块':('T3',None),'废纸':('T3',None),'骨':('T1',None),
      '兽骨':('T1',None),'筋':('T1',None),'腱':('T1',None),'羽':('T1',None),
      '禽羽':('T1',None),'箭矢':('T2',None),'弩矢':('T2',None),'石弹':('T2',None),
      '吹箭':('T2',None),'火矢':('T2',None),'毒矢':('T2',None),'投石':('T0',None),
      '净水':('T2',None),'脏水':('T2',None),'酒精':('T2',None),'火把':('T0',None),
      '木屑':('T2',None),'松脂烟料':('T2',None),'渍苜蓿':('T2',None),'混合果仁':('T2',None),
      '荷叶':('T1',None),'龟甲粉':('T2',None),'兽骨粉':('T2',None),'鱼肝油':('T2',None),
      '猫头鹰夜眼晶粉':('T2',None),'凝泪晶粉':('T2',None),'幽脉角粉':('T2',None),
      '轻毒（泛指）':('T2',None),'药粉':('T2',None),'空罐':('T2',None),'滤芯':('T2',None),
      '脏滤芯':('T2',None),'打水桶':('T2',None),'淬火油':('T2',None),'箭':('T2',None)}
    for nm,(tier,sh) in MID.items():
        IT.reg(nm,'材料',shelf=sh,tags=[tier],src='BLD-2.2')
    # 矿物类不腐坏（INT-SPOILAGE-MODEL 材料口径：火药类原料不因腐坏消失；石质/金属/晶体同理）
    for n,r in IT.rows.items():
        if r['shelf']=='?' and ('矿产族' in r['tags'] or '奇物' in r['tags']):
            r['shelf']=None
    # 9) 装备/消耗品注册（category 武器/护甲/工具/其他）
    def reg_by_id(iid,nm,cat,**kw):
        nm=item_name(nm)
        key=iid  # 以行 ID 为键，避免同名覆盖（如 W5/W15 铁矛）
        if key not in IT.rows:
            IT.rows[key]={'name':nm,'category':cat,'weight':None,'shelf':None,
                'tags':[],'src':[],'use':[],'value':None,'rarity':None,
                'initial':False,'note':None,'stack':None,'dura':None,'item_id':iid}
            IT.order.append(key)
        r=IT.rows[key]
        for k,v in kw.items():
            if k=='tags':
                for x in v:
                    if x not in r['tags']: r['tags'].append(x)
            elif k=='src':
                if v not in r['src']: r['src'].append(v)
            elif v is not None and r.get(k) in (None,''):
                r[k]=v
        return r
    for i,d in a36:
        reg_by_id(f'EQ-A-{i}',d.get('名称',''),'护甲',
            weight=parse_weight(d.get('重','')),value=d.get('价'),
            rarity=d.get('稀有度'),tags=['装备','36a'],src=f'EQ-A-{i}')
    for i,d in b36:
        cat='工具' if i.startswith(('T','DT')) else ('其他' if i.startswith(('Am','P')) else '武器')
        reg_by_id(f'EQ-B-{i}',d.get('名称',''),cat,
            weight=parse_weight(d.get('重',d.get('重/支',''))),value=d.get('价'),
            rarity=d.get('稀有度'),tags=['装备','36b'],src=f'EQ-B-{i}')
    for i,d in c35:
        reg_by_id(f'CONS-{i}',d.get('名称',''),'其他',
            weight=parse_weight(d.get('重','')),value=d.get('价'),
            rarity=d.get('稀有度'),tags=['消耗品','35'],src=f'CONS-{i}')
    return IT

# ---------------------------------------------------------------- 缺失定价补全 ★OPEN-0179/ADR-0030 D-13
# 沿用现库价格尺度（巨剑 W11=180 那套，不参照用户 10 金币锚点）；全部 [初值] 交玩测。
PRICE_ANCHOR={  # 21-building 第 11.1 节「自制 vs 购买」对照表（商人原价值，金币）
 '柴火':0.33,'木炭':1.5,'木板':1.33,'旧木板':8,'铁钉':0.5,'铁锭':5,'黏土砖':0.75,
 '青铜件':8,'净水':1,'天然盐霜':4,'盐':4,'箭矢':3,'弩矢':3,'布料':3,'面包':6,
 '原木':0.5,'石砖':1,'再生砖':0.5,'陶罐':1.5,'陶锅':2,'玻璃':4,'优质钢件':15,
 '麻绳':1,'线':0.5,'生纤维':0.2,'干草':0.1,'兽皮':3,'泥土':0.1,'废料':0.5,
 '金属片':2,'弹簧':3,'管道':3,'轴':3,'书籍':10,'木桶':4,'骨粉':0.5,'绷带':2,
 '鞣革':6,'净皮':4,'硬化革':8,'层压革':9,'防水革':10,'油脂':2,'动物胶':2,
 '酸液':3,'碱':3,'松香':2,'硝硫化制品':4,'蜂蜡':2,'药草':2,'箭镞':1,'箭杆':0.3,
 '羽尾':0.2,'堆肥':0.3,'肥料':0.5,'锯末':0.1,'碎石':0.2,'碎砖':0.2,'焦油':2,
 '炉渣':0.3,'鞣剂':2,'肠衣':1,'种子':0.5,'饲料':0.3,'棉':1,'竹':0.5,'桑叶':0.2,
 '墨块':3,'废纸':0.3,'骨':0.5,'兽骨':0.5,'筋':1,'腱':1,'羽':0.3,'禽羽':0.3,
 '石弹':0.3,'吹箭':0.5,'火矢':2,'毒矢':3,'脏水':0.1,'酒精':3,'火把':0.5,
 '鱼肝油':3,'龟甲粉':2,'兽骨粉':0.5,'药粉':2,'空罐':1,'滤芯':2,'淬火油':3,
 '松脂':1.5,'松脂烟料':2,'混合果仁':3,'荷叶':0.5,'渍苜蓿':1,'孢子':0.3,'腐木':0.2,
}
RARITY_MULT={'常见':1.0,'少见':1.3,'稀有':2.5,'极稀':6.0,'唯一':20.0}
def base_price_by_cat(r):
    """按类别+标签给基准价（金币），再乘稀有度倍率。[初值]"""
    tags=r.get('tags',[]); cat=r.get('category',''); nm=r['name']
    if '奇物' in tags: return 300          # T4 奇物，地牢专属
    if '特殊材料' in tags: return 80        # 特殊生物产出
    if '矿产族' in tags:
        if nm in ('铁矿','铜锡矿'): return 3
        if nm in ('宝石',): return 20
        if nm in ('燃料矿','沥青脂'): return 2
        if nm in ('助剂','硝硫化','磨料'): return 3
        return 2                            # 石料/砂/黏土/杂金属等
    if cat=='食物':
        if '料理' in tags: return None      # 料理由食材成本推导，见 price_dish
        if '加工品' in tags: return 4
        if '坚果种子' in tags: return 2
        return 2                            # 天然食材
    # 材料中间件按档
    if 'T3' in tags: return 4
    if 'T2' in tags: return 2
    if 'T1' in tags: return 1
    if 'T0' in tags: return 0.5
    return 2
def fill_prices(IT):
    """补全缺价物品（不覆盖已有价）。★ADR-0030 D-13"""
    n=0
    for nm,r in IT.rows.items():
        if r.get('value') not in (None,''): continue   # 已有价不动
        base=PRICE_ANCHOR.get(nm)
        if base is None: base=base_price_by_cat(r)
        if base is None: continue                       # 料理另算
        mult=RARITY_MULT.get(r.get('rarity'),1.0)
        v=max(1,round(base*mult))
        r['value']=v; r['initial']=True; n+=1
    return n
def price_dish(parts,IT,craft):
    """菜品价 = round(食材成本 × 工艺倍率 × 1.5)，最低 2。[初值] ADR-0030 D-13"""
    cost=0.0
    for (pname,qty,unit,g) in parts:
        pn=IT.aliases.get(pname,pname)
        r=IT.rows.get(pn) or IT.rows.get(pname)
        pv=r.get('value') if r else None
        if pv in (None,''): pv=PRICE_ANCHOR.get(pn,2)
        try: pv=float(pv)
        except: pv=2
        if g is not None:
            w=r.get('weight') if r else None
            if w: cost+=pv*(g/1000.0)/w   # 按克占单件重比例
            else: cost+=pv*0.1
        elif qty is not None:
            cost+=pv*qty*0.1
        else: cost+=pv*0.1
    mult=CRAFT_MULT.get(craft,1.0)
    return max(2,round(cost*mult*1.5))

# ---------------------------------------------------------------- 写出
def fix_ge(s):
    # R7 裸"格"字清理：容量/占位语境改"份/占地格"，物品专名"虫室钙格/滤格"改"虫室钙片/滤片"
    s=re.sub(r'(\d+)\s*格',r'\1 份',s)
    s=s.replace('1/格','1/占地格').replace('虫室钙格','虫室钙片').replace('滤格','滤片')
    return s

def md_table(headers, rows):
    out=['| '+' | '.join(headers)+' |','|'+'|'.join(['---']*len(headers))+'|']
    for r in rows:
        out.append('| '+' | '.join(fix_ge(str(x)).replace('|','／').replace('\n',' ') for x in r)+' |')
    return '\n'.join(out)

def write_file(path, title, head_notes, headers, rows, split_note=None):
    txt=f'# {title}\n\n'
    txt+='\n'.join(head_notes)+'\n\n'
    txt+=md_table(headers,rows)+'\n'
    open(P(path),'w',encoding='utf-8').write(txt)
    return len(txt.split('\n'))

ITEM_HEADERS=['item_id','name','category','weight_kg','slots','stack_max','rarity',
 'quality_tier','base_value_gold','spoils','source_refs','use_refs','durability','tags']

def item_row(nm,r,IT):
    iid=r.get('item_id') or (iid_of(nm))
    nm=r['name']
    w=r['weight'] if r['weight'] is not None else '⛔未给'
    slots=''  # 体积轨顺延 OPEN-0133，留空
    stack=r.get('stack') if r.get('stack') is not None else ('0' if r['category'] in ('武器','护甲','工具') else '⛔未给')
    rar=r.get('rarity') or '⛔未给'
    qt=''
    val=r.get('value') if r.get('value') not in (None,'') else '⛔未给'
    sh=r['shelf']
    if sh=='?': spoils='⛔未给'
    elif sh is None: spoils='否'
    elif isinstance(sh,int): spoils=f'是·{sh}日'
    else: spoils=f'是·{sh}'
    src=';'.join(r['src']) if r['src'] else '⛔未给'
    use=';'.join(r.get('use',[])) if r.get('use') else ''
    dura=r.get('dura') if r.get('dura') is not None else ''
    tags=';'.join(r['tags'])
    if r.get('initial'): tags+=' [初值]'
    return [iid,nm,r['category'],w,slots,stack,rar,qt,val,spoils,src,use,dura,tags]

def write_items(IT):
    groups={'食物':[],'材料':[],'装备工具':[],'消耗品':[]}
    for nm in IT.order:
        r=IT.rows[nm]
        if r['category']=='食物': groups['食物'].append(item_row(nm,r,IT))
        elif r['category'] in ('武器','护甲','工具'): groups['装备工具'].append(item_row(nm,r,IT))
        elif r['category']=='其他' and '消耗品' in r['tags']: groups['消耗品'].append(item_row(nm,r,IT))
        else: groups['材料'].append(item_row(nm,r,IT))
    notes=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A2 建表；值来源为系统稿实点，主观起始值随源稿标注）',
'> 列契约：`30-SCHEMA.md` 的 `TAB-ITEMS` 段（v2.1）。**本表只填值，规则见系统稿**（R1/R9）。',
'> **行 ID 口径**：生态/食物/建造物品用 `IT-<名>`；装备身份行沿用分册短 ID 加前缀（`EQ-A-*`／`EQ-B-*`），消耗品用 `CONS-*`（R3 沿用既有编号）。',
'> **留空与接缝口径**：`slots` 全列留空＝体积轨首版不实装（`OPEN-0133`）；`⛔未给`＝源稿未给值（重量/鲜度等），归 `OPEN-0139`/`OPEN-0179`；`stack_max` 未给者同。**base_value_gold 已补全** ★2026-11-12（`ADR-0030` D-13）：材料按 21-building 第 11.1 节锚点 + 类别 + 稀有度倍率推导，菜品按食材成本推导，全部 `[初值]` 交玩测；沿用现库价格尺度（巨剑 180 那套）。',
'> **spoils 列**：食物行的周期段是 `TAB-FOOD.shelf_life` 的派生镜像（驱动列声明见 `30-SCHEMA`）；非食物行以本列为唯一来源。`否`＝不腐坏（`INT-SPOILAGE-MODEL`）。',
'> **source_refs／use_refs** 填行 ID：`CRE-*`＝`TAB-CREATURES` 行，`FAC-*`＝`TAB-FACILITIES` 行，`REC-*`＝`TAB-RECIPES` 行，`EQ-*`／`CONS-*`＝装备/消耗品行。',
'> **品质列**：生态掉落品质（普通/优良/精制）是**产出事件**不是物品固有档，故 `quality_tier` 留空；装备品质四档见 `INT-QUALITY-TIER`。',
]
    files=[('30-DATA/33-items-food.md','33-items-food · TAB-ITEMS 物品总索引（食物类）','食物'),
           ('30-DATA/33-items-material.md','33-items-material · TAB-ITEMS 物品总索引（材料类）','材料'),
           ('30-DATA/33-items-equip.md','33-items-equip · TAB-ITEMS 物品总索引（装备/工具身份行）','装备工具'),
           ('30-DATA/33-items-consumable.md','33-items-consumable · TAB-ITEMS 物品总索引（消耗品类）','消耗品')]
    total=0
    for path,title,key in files:
        rows=groups[key]
        if key=='食物' and len(rows)+12>300:
            half=(len(rows)+1)//2
            n1=write_file(path.replace('.md','-a.md'),title+'（上）',notes,ITEM_HEADERS,rows[:half])
            n2=write_file(path.replace('.md','-b.md'),title+'（下）',notes,ITEM_HEADERS,rows[half:])
            total+=len(rows); print(path,'拆分',n1,n2); continue
        # 材料类超 300 行再拆
        if key=='材料' and len(rows)+12>300:
            n=len(rows); k=(n+3)//4
            parts=[rows[i*k:(i+1)*k] for i in range(4)]
            for j,part in enumerate(parts):
                if not part: continue
                nn=write_file(path.replace('.md',f'-{"abcd"[j]}.md'),title+f'（{"甲乙丙丁"[j]}）',notes,ITEM_HEADERS,part)
                print(path,'拆分',nn)
            total+=len(rows)
        else:
            n=write_file(path,title,notes,ITEM_HEADERS,rows)
            total+=len(rows); print(path,n,'行')
    print('TAB-ITEMS 合计',total)

# ---------------- 生物表
CRE_HEADERS=['creature_id','name','biome','danger','size','hp','ac','damage_dice',
 'hostility','yield_total_kg','drops','respawn_days','notes']
SIZE_BASE={'微型':(1,13,'1（固定）'),'小型':(4,12,'1d4'),'中型':(11,12,'1d6'),
 '大型':(22,11,'1d8'),'超大型':(55,10,'2d6')}
DANGER_MOD={'Ⅰ':(1,0,1,2),'Ⅱ':(2,1,1,3),'Ⅲ':(3,2,2,4),'Ⅳ':(5,3,2,5),'Ⅴ':(8,4,3,6)}
DICE_LADDER=['1d4','1d6','1d8','2d6','2d8','3d6']  # 生物体型专用梯（23-ecology 第 1.3.1 节）

def ladder_up(base,mult):
    if base not in DICE_LADDER: return base
    i=DICE_LADDER.index(base)
    return DICE_LADDER[min(len(DICE_LADDER)-1,i+mult-1)]

def cre_derive(size,danger):
    if size not in SIZE_BASE or danger not in DANGER_MOD: return None
    hp,ac,dice=SIZE_BASE[size]; mh,ma,md,atk=DANGER_MOD[danger]
    return hp*mh,ac+ma,ladder_up(dice,md)

HOSTILITY_MAP={'温顺':'温顺','中立':'中立','警戒':'警戒','护崽':'护崽',
 '主动敌对':'主动敌对','夜袭':'夜行敌对','夜行敌对':'夜行敌对','群卫':'群卫'}

def parse_attr_line(s):
    s=clean(s)
    parts=[p.strip() for p in re.split(r'／|/',s)]
    size=parts[0] if parts else ''
    size=re.sub(r'[（(].*','',size).strip()
    danger=None
    for p in parts:
        m=re.search(r'[ⅠⅡⅢⅣⅤ]',p)
        if m: danger=m.group(); break
    host=''
    for k,v in HOSTILITY_MAP.items():
        if k in s: host=v; break
    return size,danger,host

def write_creatures(eco,IT=None):
    groups=collections.defaultdict(list)
    for c in eco['creatures']:
        biome=BIOME_BY_CH[c['ch']]
        cid=f"CRE-{c['sec'].replace('.','-')}"
        attr=c['attrs'].get('体型／危险／敌意',c['attrs'].get('体型／危险',''))
        size,danger,host=parse_attr_line(attr)
        prose=' '.join(c['prose'])
        if not size:
            m=re.search(r'体型(?:同|升为)?\s*(微型|小型|中型|大型|超大型)',prose)
            if m: size=m.group(1)
        if not danger:
            m=re.search(r'危险\s*([ⅠⅡⅢⅣⅤ])',prose)
            if m: danger=m.group(1)
        der=cre_derive(size,danger) if size and danger else None
        hp,ac,dice=der if der else ('⛔未给','⛔未给','⛔未给')
        # yield：掉落行 数量上限×单件重 求和（近似，标注口径）
        ytot=0.0; yok=True
        for d in c['drops']:
            w=parse_weight(d[3])
            qm=re.search(r'(\d+)\s*[-–~]\s*(\d+)',d[1]) or re.search(r'(\d+)',d[1])
            if w is None or not qm: yok=False; break
            q=int(qm.group(2)) if qm.lastindex==2 else int(qm.group(1))
            ytot+=w*q
        drops=[]
        for d in c['drops']:
            nm=d[0]
            iid=iid_of(nm,IT)
            drops.append(f"{{{iid},{d[1]},{parse_prob(d[2])}}}")
        resp=c['attrs'].get('种群与补刷','⛔未给')
        m=re.search(r'补刷\s*([\d.]+)\s*天',resp)
        resp_v=f"{m.group(1)}日（INT-GAME-DAY）" if m else resp
        note=[]
        if not der: note.append('战斗数值待补：体型/危险未明（引用型条目见源稿节）')
        if '同' in prose[:30]: note.append('引用型条目：基础框架见 '+prose[:40])
        row=[cid,c['title'],biome,danger or '⛔未给',size or '⛔未给',hp,ac,dice,
             host or '⛔未给',f'{ytot:.1f}' if yok else '⛔未给',
             '；'.join(drops) if drops else '—',resp_v,'；'.join(note)]
        groups[biome].append(row)
    # 地牢
    dunseen={}
    for d in eco['dungeon']:
        key=(d['sec'],d['bio'])
        if key not in dunseen:
            size,danger,host=parse_attr_line(d['attr'].replace('／','／'))
            m=re.search(r'(微型|小型|中型|大型|超大型|静止)',d['attr'])
            size=m.group(1) if m else '⛔未给'
            der=cre_derive(size,danger) if size in SIZE_BASE and danger else None
            hp,ac,dice=der if der else ('—','—','—')
            cid=f"CRE-DUN-{d['sec'].replace('.','-')}-{re.sub(r'[^一-鿿A-Za-z0-9]','',d['bio'])[:8]}"
            dunseen[key]=[cid,d['bio'],'地牢',danger or '⛔未给',size,hp,ac,dice,
                          host or '无','⛔未给',[], '不补刷（副本实例，23-ecology 第 10.1 节）',
                          '地牢生态：产出为非腐化型或极短鲜度']
        nm=d['drop'][0]
        iid=iid_of(nm,IT)
        dunseen[key][10].append(f"{{{iid},{d['drop'][1]},{parse_prob(d['drop'][2])}}}")
    for k,r in dunseen.items():
        r[10]='；'.join(r[10])
        groups['地牢'].append(r)
    # 特殊生物 ★OPEN-0139 结（ADR-0030 D-12）：补体型→战斗数值（INT-BODY-SIZE 推导）+ 掉落数量/概率/单件重 [初值]
    SP_SIZE={1:'中型',2:'小型',3:'小型',4:'大型',5:'大型',6:'超大型',
             7:'小型',8:'大型',9:'中型',10:'中型',11:'大型',12:'中型'}
    SP_DROP_Q={'白鹿皮':'1','月光鹿角':'1-2','异色纹腺':'1','金羽':'3-6','雉胆':'1',
        '灵菌核':'1-2','桦灵汁':'1-3','盐蚀鳞甲':'4-8','盐腺结晶':'1-2','雾腺':'1-2','雾纹皮':'1',
        '霜绒':'2-4','寒腺':'1-2','温泉貂皮':'1','硫腺':'1','诱灯器':'1','共生珊瑚枝':'1-3',
        '龟甲彩板':'1','晶染角':'1-2','晶胃砂':'2-4','墨鳞':'4-8','幽脉角':'1','盲绒':'1-2'}
    SP_DROP_W={'白鹿皮':4.0,'月光鹿角':1.5,'异色纹腺':0.3,'金羽':0.05,'雉胆':0.1,
        '灵菌核':0.2,'桦灵汁':0.5,'盐蚀鳞甲':2.0,'盐腺结晶':0.4,'雾腺':0.3,'雾纹皮':5.0,
        '霜绒':0.8,'寒腺':0.3,'温泉貂皮':0.6,'硫腺':0.2,'诱灯器':0.4,'共生珊瑚枝':0.5,
        '龟甲彩板':3.0,'晶染角':1.2,'晶胃砂':0.3,'墨鳞':0.1,'幽脉角':1.0,'盲绒':0.4}
    for s in eco['special']:
        m=re.search(r'([ⅠⅡⅢⅣⅤ])',s['danger'])
        danger=m.group(1) if m else 'Ⅲ'
        host=''
        for k,v in HOSTILITY_MAP.items():
            if k in s['danger']: host=v; break
        size=SP_SIZE.get(s['n'],'中型')
        der=cre_derive(size,danger)
        hp,ac,dice=der if der else ('⛔未给','⛔未给','⛔未给')
        prods=[clean(re.sub(r'（[^）]*）','',p)).strip() for p in re.split(r'[、，]',re.sub(r'（[^）]*）','',s['products']))]
        drops=[]; ytot=0.0
        for idx,p in enumerate(prods):
            if not p or len(p)>16: continue
            q=SP_DROP_Q.get(p,'1')
            prob='必掉' if idx==0 else 'd100≤50'   # 首产出必掉，副产出 50% [初值]
            w=SP_DROP_W.get(p,0.5)
            qm=re.search(r'(\d+)\s*[-–~]\s*(\d+)',q) or re.search(r'(\d+)',q)
            qmax=int(qm.group(2)) if qm and qm.lastindex==2 else (int(qm.group(1)) if qm else 1)
            ytot+=w*qmax
            drops.append(f"{{{iid_of(p)},{q},{prob},单件重{w}kg}}")
        groups['特殊'].append([f"CRE-SP-{s['n']}",s['name'],'跨群系（特殊）',danger,size,
            hp,ac,dice,host or '警戒',f'{ytot:.1f}','；'.join(drops),
            '不日常刷新（特定条件）',f"锚定:{s['anchor']}；栖息:{s['habitat']}；★战斗数值与掉落 [初值]（ADR-0030 D-12）"])
    # 家畜
    for i,c in enumerate(eco['livestock'],1):
        groups['家畜'].append([f'LIV-{i:02d}',c[0],'基地（养殖）','—','⛔未给','—','—','—',
            '温顺（家养）','⛔未给',f"屠宰按同物种野生掉落表（CRE-*），品质+1档；非伤害产出见 33-items（LIV-12.3）",
            '—',f"来源:{c[1]}；周期:{c[2]}；附加:{c[4]}"])
    notes=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A4 建表）',
'> 列契约：`30-SCHEMA.md` 的 `TAB-CREATURES` 段。**战斗数值由 `INT-BODY-SIZE` 推导式计算**（23-ecology 第 1.3.1 节：体型基准×危险修正；伤害骰走**生物体型专用梯**，与玩家武器梯 `INT-WEAPON-DICE` 分立）。',
'> **drops 概率段已转骰式** ★2026-11-12（`OPEN-0139` 结 → `ADR-0030` D-12）：百分数→`d100≤N`（100%→`必掉`）；条件文本保留条件＋`d100≤N` 阈值（拾取类必掉／驯捕处理类≤60／季节性别类≤80，内含百分数取原值）。**全部阈值 `[初值]` 交玩测**；条件语义（季节/性别/拾取/驯捕）保留供实装判定。数量段保留源稿原文。特殊生物 12 种已补体型→战斗数值（`INT-BODY-SIZE` 推导）与掉落数量/概率/单件重 `[初值]`。',
'> **respawn_days** 依赖 `INT-GAME-DAY`；引用型条目（"同 X 节"）基础框架见源稿，本表只登记差异行。',
'> 家畜行（LIV-*）屠宰掉落复用野生物种行，不重复建掉落表（23-ecology 第 12.1 节）。',
]
    total=0
    for biome,rows in groups.items():
        fn=f'30-DATA/37-creatures-{biome}.md'
        n=write_file(fn,f'37-creatures-{biome} · TAB-CREATURES 生物表（{biome}）',notes,CRE_HEADERS,rows)
        total+=len(rows); print(fn,n,'行')
    print('TAB-CREATURES 合计',total)

# ---------------- 设施表
FAC_HEADERS_OUT=['facility_id','name','footprint','build_cost','work_s','drive',
 'inputs','cycle_s','outputs','wear_layer','category','tier','notes']
FAC_CAT_BY_SEC=[('4.1','生产设施'),('4.2','生产设施'),('4.3','生活设施'),
 ('4.4','生产设施'),('4.5','生产设施'),('4.6','存储设施'),('4.7','防御设施'),
 ('4.8','生产设施'),('4.9','工作台'),('4.10','生活设施'),('4.11','基础结构'),('4.12','生活设施')]
FAC_ID_OVERRIDES={'★壁炉（含烟道）':'壁炉','★陶窑（v1.5 新增）':'陶窑','★深井（含井架）':'深井',
 '滤水架（沙炭滤）':'滤水架','★砂炭滤塔':'砂炭滤塔','★烹饪锅':'烹饪锅','★防腐地窖':'防腐地窖',
 '罐装台（密封）':'罐装台','★木床＋床垫':'木床＋床垫','木屋（小）':'木屋','★石屋（大）':'石屋',
 '书桌＋台灯':'书桌＋台灯','衣架／衣柜':'衣架／衣柜','暖炉（被动取暖）':'暖炉','静室（原「祭坛」）':'静室',
 '★木工台':'木工台','★石屑压制台':'石屑压制台','提炼台（酸/碱/胶）':'提炼台','回收熔池（废铁重熔）':'回收熔池',
 '★缝纫架':'缝纫架','★制革台':'制革台','农田（1 季作物）':'农田','★温室（玻璃）':'温室',
 '畜栏（羊/猪）':'畜栏','★驮马棚（役用）':'驮马棚','肥料台（骨粉/粪肥）':'肥料台','菌床（末世主力）':'菌床',
 '鱼梁／渔网架':'鱼梁／渔网架','分类柜（6 格标签）':'分类柜','密封仓（防潮防鼠）':'密封仓','★地窖（储物扩展）':'地窖',
 '保险柜（古法制）':'保险柜','★加固墙':'加固墙','闸门（可开关）':'闸门','★箭塔（连发）':'箭塔',
 '拒马／陷坑':'拒马／陷坑','捕兽陷阱（铁夹）':'捕兽陷阱','滚木／油锅口':'滚木／油锅口',
 '传动轴／皮带网':'传动轴／皮带网','太阳能辐光板':'太阳能辐光板','★精锻炉（淬火）':'精锻炉',
 '简易工作台（第一件必造）':'简易工作台','档案室（研究）':'档案室','★草药蒸汽房':'草药蒸汽房',
 '碎石路（每 4 格）':'碎石路','栈桥／木道':'栈桥／木道','滑索／吊桥':'滑索／吊桥',
 '聚落贡品台（v1.5 新增）':'聚落贡品台','墓碑／纪念墙':'墓碑／纪念墙','★烹饪锅':'烹饪锅'}

def fac_category(sec,name):
    if name in ('简易工作台','锻打台','炼金台','制图台','制箭台','附魔台','档案室','木工台'): return '工作台'
    if name in ('木箱','分类柜','密封仓','地窖','工具墙','军械柜','弹药箱','保险柜'): return '存储设施'
    if name in ('地铺','简易床','木床＋床垫','遮雨棚','木屋','石屋','书桌＋台灯','衣架／衣柜','书架','暖炉','静室','草药蒸汽房','手术台','绷带制作架'): return '生活设施'
    for pre,cat in FAC_CAT_BY_SEC:
        if sec.startswith(pre): return cat
    return '生产设施'

def write_facilities(build):
    rows=[]; seen={}
    for f in build['facs']:
        raw=f['设施']; name=FAC_ID_OVERRIDES.get(raw,raw)
        if name in seen:  # 工作台表重复行（木工台等）：只留指引
            continue
        seen[name]=1
        fid='FAC-'+re.sub(r'[^一-鿿A-Za-z0-9＋]','',name)
        foot=clean(f.get('占地','⛔未给'))
        cost_s=f.get('升级/建价',f.get('建价','⛔未给'))
        cost=parse_cost(cost_s)
        cost_str=';'.join(f"{{{FAC_SHORT.get(n,n)}×{q if q is not None else '⛔'}}}" for n,q in cost)
        if cost_s.startswith('↑'): cost_str='升级增量:'+cost_str
        w,vig,hun=parse_work(f.get('工时(体力)·饥饿',f.get('工时·饥饿','')))
        drive=clean(f.get('驱动','—')) or '—'
        inputs=clean(f.get('输入','—')) or '—'
        cyc,cyc_note=parse_cycle(f.get('节拍','—'))
        outputs=clean(f.get('输出','—')) or '—'
        wear=clean(f.get('损耗层','—')) or '—'
        wear=re.sub(r'（[^）]*）','',wear)
        wear=';'.join(sorted(set(re.findall(r'L[23]',wear)))) or '—'
        cat=fac_category(f['_sec'],name)
        tier='⛔未给'
        for cand in (raw,name,re.sub(r'^★','',name),re.sub(r'（[^）]*）','',name).strip(),re.sub(r'（[^）]*）','',re.sub(r'^★','',raw)).strip()):
            if cand in build['tier']: tier=build['tier'][cand]; break
        notes=[]
        if hun: notes.append(f'建造饥饿档:{hun}（21-building 第 3.3 节）')
        if cyc_note: notes.append('节拍:'+cyc_note)
        if f.get('容量'): notes.append('容量:'+clean(f['容量']))
        if f.get('特殊规则'): notes.append(clean(f['特殊规则'])[:80])
        if f.get('关键参数'): notes.append(clean(f['关键参数'])[:80])
        if f.get('解锁配方域'): notes.append('配方域:'+clean(f['解锁配方域']))
        if f.get('前置'): notes.append('前置:'+clean(f['前置']))
        rows.append([fid,name,foot,cost_str,w if w is not None else '⛔未给',drive,inputs,
                     cyc if cyc is not None else '⛔',outputs,wear,cat,tier,'；'.join(notes)])
    # 8.2 额外设施（账目外，如实登记）
    for f in build['extra82']:
        nm=clean(f['设施'])
        if nm in ('锻打台（箭镞模式）','制箭台','弹药箱存储'): 
            fid82='FAC-'+re.sub(r'[^一-鿿A-Za-z0-9]','',nm)
            if nm=='制箭台': fid82='FAC-制箭台批量'  # 第三十三批：与图纸行 FAC-制箭台 区分，避免重复 ID
            rows.append([fid82,nm,'—','—','⛔未给','—','—','⛔',
                clean(f['产能']),'—','工作台' if '台' in nm else '存储设施','⛔未给',
                '21-building 第 8.2 节产能模式行（非独立图纸）；成本:'+clean(f['成本'])])
        else:
            rows.append(['FAC-'+re.sub(r'[^一-鿿A-Za-z0-9]','',nm),nm,'⛔未给','⛔未给','⛔未给','—','—','⛔',
                clean(f['产能']),'—','工作台','T3',
                '⚠ 账目外设施：第 8.2 节列名但第 4.13 节 85/124 未计，归 OPEN-0179 收敛；成本:'+clean(f['成本'])])
    notes=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A3 建表）',
'> 列契约：`30-SCHEMA.md` 的 `TAB-FACILITIES` 段（11 列 + wear_layer + category）。**`exposure_delta` 已作废，永不出现**（`ADR-0026`）。',
'> **footprint** 单位＝占地格（`INT-FOOTPRINT`，1 格=2m×2m）；"N/段"＝段式设施每段占地。',
'> **build_cost** 填材料行 ID×数量；`升级增量:` 前缀＝升级线高阶行，增量料按 21-building 第 4.0.3 节 F13 公式结算，本列只登记源稿标注。',
'> **work_s／cycle_s** 一律实时秒；跨日节拍在 notes 标游戏时/日并依赖 `INT-GAME-DAY`。',
'> **wear_layer** 只取 L2/L3（`INT-DURA-MODEL`，L1 已取消）；"—"＝源稿未标损耗层。',
'> **category** 取 21-building 第 91.1.1 节六类；**tier** 取附录A 速查表（未列者 ⛔未给，归 OPEN-0179）。',
'> **仓储系数**（密封仓 ×0.6／地窖 ×0.5／防腐地窖 ×0.25／冰窖 ×0.35）在 `INT-SPOILAGE-MODEL` 第③层，不在本表复述；**烘干架＝加工设施**（OPEN-0232 ✅）。',
'> ⚠ **账目提示**：本表行数含第 8.2 节产能模式行与账目外"弩矢工坊"，与第 4.13 节 85 项/124 张的差额归 `OPEN-0179` 收敛，本批不发明数字。',
]
    n=write_file('30-DATA/34-facilities.md','34-facilities · TAB-FACILITIES 设施表',notes,FAC_HEADERS_OUT,rows)
    print('34-facilities.md',n,'行（数据',len(rows),'）')
    if n>300:
        print('⚠ 超 300 行，需拆分')

# ---------------- 食谱与食物表
REC_HEADERS=['recipe_id','product_item_id','inputs','facility_id','drive','work_s',
 'vigor_cost','hunger_cost','craft_mult','tier','unlock_req','output_per_cycle']
FOOD_HEADERS=['food_id','name','tier','hunger_recover','sanity_recover','buff_id',
 'slots','weight_kg','shelf_life','raw_risk','ingredients','facility_id','price_gold']

FAC_NAME_MAP={'锅':'烹饪锅','灶':'简易灶','锅／灶':'烹饪锅','火把坑':'火把坑','篝火':'篝火',
 '简易灶':'简易灶','烤炉':'砖砌烤炉','蒸笼':'蒸笼组','炒鼎':'武火炒鼎','案板':'案板（工作台域）',
 '余温':'篝火（余温）','烘干架':'烘干架','腌渍台':'腌渍台','熏制柜':'熏制柜','发酵缸':'发酵缸',
 '锅＋冷':'烹饪锅＋冷藏','锅＋肠衣':'烹饪锅＋香肠台','无':'—'}

def fac_id(name):
    n=FAC_NAME_MAP.get(name,name)
    if n in ('—','案板（工作台域）'): return n
    return 'FAC-'+re.sub(r'[^一-鿿A-Za-z0-9＋]','',n)

def build_recipes_food(food,IT):
    recs=[]; foods=[]; report=[]
    # 食材系数表（含别名）
    coef={}
    for nm,r in IT.rows.items():
        if r.get('coef'):
            try: coef[nm]=float(r['coef'])
            except: pass
    def get_coef(nm):
        nm2=IT.aliases.get(nm,nm)
        if nm2 in coef: return coef[nm2]
        if nm in coef: return coef[nm]
        return None
    for d in food['recipes']:
        nm=re.sub(r'〔[^〕]*〕','',d['菜名']).strip()
        ap=food['appendix'].get(d['菜名']) or food['appendix'].get(nm)
        if not ap:
            nm2=re.sub(r'（[^）]*）','',nm).strip()
            ap=food['appendix'].get(nm2)
        if not ap:
            for k,v in food['appendix'].items():
                if k.startswith(nm[:3]) or nm.startswith(k[:3]):
                    ap=v; break
        rid=ap['编号'] if ap else '⛔'
        layer=int(re.search(r'6\.(\d)',d['layer']).group(1)) if re.search(r'6\.(\d)',d['layer']) else 5
        craft={1:0,2:1,3:2,4:2,5:3,6:2}[layer]  # 6.1生食/6.2简单/6.3复杂/6.4名菜(复杂)/6.5保存/6.6限定(复杂)
        
        parts=parse_recipe_string(d['配方（实际用量）'])
        inputs=[]; ok=True
        main_g=main_k=None; subs=[]
        for i,(pname,qty,unit,g) in enumerate(parts):
            pn=IT.aliases.get(pname,pname)
            iid=iid_of(pn)
            if pn not in IT.rows and pname not in IT.rows:
                ok=False
                inputs.append(f'{{{pname}×{qty}{unit or ""} ⛔未注册}}')
            else:
                qstr=f'{qty:g}{unit}' if qty is not None else '⛔'
                inputs.append(f'{{{iid}×{qstr}}}')
            k=get_coef(pname)
            if g is not None and k is not None:
                if i==0: main_g,main_k=g,k
                else: subs.append((g,k))
            elif pname not in ('净水','脏水','水') and i==0:
                ok=False
        calc=None
        if main_g is not None:
            calc=recover_hunger(main_g,main_k,subs,craft)
        src_h=re.sub(r'[^\d]','',d.get('饥饿',''))
        src_h=int(src_h) if src_h else None
        if calc is not None and src_h is not None and calc!=src_h:
            report.append(f'{rid} {nm}: 公式{calc} vs 源稿{src_h}')
        hunger=src_h if src_h is not None else calc
        sanity=d.get('理智','±0')
        buff=d.get('增益','无')
        buff_id='—'
        m=re.search(r'([A-E]\d)',buff)
        if m: buff_id='BUFF-'+m.group(1)
        sh=d.get('保质',d.get('保质期','⛔'))
        sh_v=parse_shelf(sh.replace('日','天')) if sh not in ('⛔','') else '⛔'
        fac=fac_id(clean(d['设施']))
        # use_refs 反向注册
        for (pname,qty,unit,g) in parts:
            pn=IT.aliases.get(pname,pname)
            IT.add_use(pn,f'REC-{rid}')
        # TAB-RECIPES 行
        recs.append([f'REC-{rid}',iid_of(nm),
            ';'.join(inputs),fac,'人力','⛔未给（22-food 第 5.4 节：取菜 2s/1体力，烹饪节拍按食谱）',
            '1（取菜动作，22-food 第 5.4 节）','⛔OPEN-0108',
            f'{CRAFT_MULT[craft]:.2f}',f'T{min(layer,4)}' if layer<5 else '⛔',
            clean(d.get('前置','—')) or '—','1'])
        # TAB-FOOD 行
        raw_risk='是' if layer==0 else '否'
        if '生切' in nm or '高危' in d['菜名']: raw_risk='是（60% 脏食判定）'
        wv=IT.rows.get(nm,{}).get('weight')
        dish_price=price_dish(parts,IT,craft)   # ★ADR-0030 D-13 菜品补价 [初值]
        dr=IT.rows.get(nm)
        if dr is not None and dr.get('value') in (None,''):
            dr['value']=dish_price; dr['initial']=True
        foods.append([f'FOOD-{rid}',nm,f'工艺{craft}',hunger,sanity,buff_id,'',
            wv if wv is not None else '⛔未给',sh_v,raw_risk,
            ';'.join(inputs),fac,f'{dish_price} [初值]'])
    return recs,foods,report

def write_recipes_food(food,IT):
    recs,foods,report=build_recipes_food(food,IT)
    # buff 定义表（12 类）
    brows=[]
    for b in food['buffs']:
        bid='BUFF-'+re.sub(r'[^A-E0-9]','',b['编号'])
        brows.append([bid,clean(b['增益名']),clean(b['数值']),clean(b['时长']),
                      clean(b['来源食材／代表菜'])])
    notes_r=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A5 建表）',
'> 列契约：`30-SCHEMA.md` 的 `TAB-RECIPES` 段。**恢复量不在本表**——由 `22-food 第 1.2 节` 公式推出（`INT-CRAFT-MULT`），见 `39-food.md`。',
'> **tier 列＝科技档**（`INT-TIER`，按食谱层映射 T0–T4 [推导]）；与 `TAB-FOOD.tier` 的工艺档两轴不互填。',
'> **work_s／vigor_cost**：烹饪节拍源稿未逐道给值（22-food 第 5.4 节：投料即时、取菜 2s/1体力），留 ⛔ 不猜值。',
'> **hunger_cost** 依赖 `OPEN-0108`（建造饥饿口径），留接缝。',
'> **inputs** 填 `IT-*` 行 ID×用量（g/枚/对等源稿单位）；`⛔未注册`＝输入物品未在 TAB-ITEMS 注册，归 A8 检查收敛。',
]
    notes_f=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A5 建表）',
'> 列契约：`30-SCHEMA.md` 的 `TAB-FOOD` 段。**tier 列＝工艺档位**（`INT-CRAFT-MULT` 四档），与 `TAB-RECIPES.tier` 科技档两轴。',
'> **hunger_recover／sanity_recover** 为源稿实点值，由 `22-food 第 1.2 节` 公式推出（首食单调系数 ×1.00、封顶 40）；公式复算差异见本批回执。',
'> **shelf_life** 是食物腐坏周期**唯一权威列**（`TAB-ITEMS.spoils` 周期段为其派生镜像，见 30-SCHEMA 驱动列声明）；单位游戏日（`INT-GAME-DAY`）。',
'> **buff_id** 指向下方 buff 定义表（`INT-BUFF-SLOT` 单槽）；**slots** 留空＝体积轨顺延（OPEN-0133）。',
'> **price_gold** ★2026-11-12 已补价（`OPEN-0179` 结 → `ADR-0030` D-13）：菜品价 = round(食材成本 × 工艺倍率 × 1.5)，最低 2 金币，全部 `[初值]` 交玩测；定价规则归 `25-economy`（`INT-PRICE`），本表为消费方落值。',
]
    n1=write_file('30-DATA/38-recipes-food.md','38-recipes-food · TAB-RECIPES 食谱表（60+3）',notes_r,REC_HEADERS,recs)
    txt=open(P('30-DATA/38-recipes-food.md'),encoding='utf-8').read()
    txt+='\n---\n\n## 料理增益定义（BUFF-*，22-food 第 4.3 节 12 类）\n\n'
    txt+='> 行 ID 供 `TAB-FOOD.buff_id` 引用；数值与时长为源稿实点（`[初值]`），规则本体在 22-food 第 4 节。\n\n'
    txt+=md_table(['buff_id','增益名','数值','时长','来源食材／代表菜'],brows)+'\n'
    open(P('30-DATA/38-recipes-food.md'),'w',encoding='utf-8').write(txt)
    n2=write_file('30-DATA/39-food.md','39-food · TAB-FOOD 食物与 buff 表（63 道）',notes_f,FOOD_HEADERS,foods)
    print('38-recipes-food.md',len(txt.split('\n')),'行; 39-food.md',n2,'行')
    print('公式复算差异',len(report),'条:')
    for r in report: print('  ',r)

# ---------------- 装备表
EQ_HEADERS=['equip_id','slot','ac_bonus','damage_dice','properties','str_req',
 'stealth_disadv','weight_kg','rarity','durability','spoils','material_tier','cw','wp','sc','obtain']
SLOT_BY_SERIES={'L':'BODY','M':'BODY','H':'BODY','C':'BODY','S':'OFF','Hd':'HEAD',
 'G':'HANDS','B':'FEET','N':'NECK','K':'CLOAK','W':'WAIST','P':'BACKPACK','R':'RING',
 'A':'AMULET','U':'*','V':'*','X':'*'}
U_SLOT={'U1':'BODY','U2':'CLOAK','U3':'HANDS','U4':'BODY','U5':'FEET','U6':'HEAD',
 'U7':'BODY','U8':'HEAD','U9':'FEET','U10':'AMULET','U11':'CLOAK','U12':'BODY',
 'U13':'HEAD','U14':'BODY','U15':'AMULET','V1':'BODY','V2':'CLOAK','V3':'BODY',
 'V4':'BODY','V5':'CLOAK','X1':'HEAD','X2':'CLOAK','X3':'WAIST','X4':'HEAD'}

def write_equipment(a36,b36):
    rows=[]
    for i,d in a36:
        ser=re.match(r'[A-Za-z]+',i).group()
        slot=U_SLOT.get(i,SLOT_BY_SERIES.get(ser,'⛔'))
        ac=clean(d.get('AC',d.get('AC 加值','—')))
        cw=re.sub(r'〔[^〕]*〕|（[^）]*）','',clean(d.get('CW','—'))).strip()
        wp=re.sub(r'〔[^〕]*〕|（[^）]*）','',clean(d.get('WP','—'))).strip()
        sc=re.sub(r'〔[^〕]*〕|（[^）]*）','',clean(d.get('SC','—'))).strip()
        if ser in ('W','P','R','A','U','V','X'):
            cw=wp=sc='—' if ser in ('W','P') else cw
        rows.append([f'EQ-A-{i}',slot,ac,'—',clean(d.get('特性',d.get('特点','—'))),
            clean(d.get('力要求','—')),'—',parse_weight(d.get('重','')) or '⛔未给',
            d.get('稀有度','⛔'),clean(d.get('耐久','—')),'否',
            clean(d.get('材质','—')),cw,wp,sc,clean(d.get('获取途径','⛔'))])
    for i,d in b36:
        if i.startswith(('Am','P')): continue  # 弹药/投掷物在 TAB-ITEMS
        ser=re.match(r'[A-Za-z]+',i).group()
        slot='MAIN' if ser in ('S','W','UW') else ('RANGED' if ser=='R' else ('MAIN/OFF' if ser in ('T','DT') else '⛔'))
        dmg=clean(d.get('伤害',d.get('武器伤害','—')))
        rows.append([f'EQ-B-{i}',slot,'—',dmg,clean(d.get('特性','—')),
            '—','—',parse_weight(d.get('重','')) or '⛔未给',
            d.get('稀有度','⛔'),clean(d.get('耐久','—')),'否',
            clean(d.get('材质','—')),'—','—','—',clean(d.get('获取途径','⛔'))])
    notes=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A7 列对齐；行 ID 沿用分册短编号加前缀，R3）',
'> 列契约：`30-SCHEMA.md` 的 `TAB-EQUIPMENT` 段（v2.1 补列 material_tier/cw/wp/sc/obtain）。',
'> **来源**：`36a-armor.md`（EQ-A-*）与 `36b-weapons.md`（EQ-B-*）逐行实点；效果/配方全文仍在分册（本表只填列契约列）。',
'> **slot**：13 槽位（`OPEN-0097` ✅）；BACKPACK＝携带位（非 13 槽）；U/V/X 系列槽位按分册第 11.3 节槽位列。',
'> **ac_bonus**：护甲基础 AC 公式（如 11+敏）按源稿原文；盾为 +2/+3 加值。合计唯一走 `INT-AC`。',
'> **cw/wp/sc**：逐件值（`INT-WARMTH`/`INT-WETNESS`/`INT-SC-TRAILEFFECT`）；"—"＝该件无此维度。',
'> **durability**：类别基准耐久（`INT-DURA-MODEL` 装备层）；颈/披风/腰带/戒指/护符无耐久（24-equip-item 第 3.1 节）。',
'> **obtain**：制作／战利品·商店（A5 配额，OPEN-0185~0188 ✅）。',
'> 弹药（Am1–Am6）与投掷物（P1–P4）不在本表，见 `33-items-consumable.md`／`33-items-equip.md`（无耐久，一次性）。',
]
    n=write_file('30-DATA/40-equipment.md','40-equipment · TAB-EQUIPMENT 装备表',notes,EQ_HEADERS,rows)
    print('40-equipment.md',n,'行（数据',len(rows),'）')

CONS_HEADERS=['item_id','name','cons_type','effect','duration_s','weight_kg',
 'base_value_gold','rarity','recipe','obtain','source_sec']
def write_consumables(c35):
    rows=[]
    TYPE={'P':'药水','E':'灵药','T':'毒药','C':'涂层','B':'投掷瓶'}
    for i,d in c35:
        ser=re.match(r'[A-Za-z]+',i).group()
        dur=clean(d.get('时长','—'))
        rows.append([f'CONS-{i}',re.sub(r'（.*?）','',d.get('名称','')).strip(),TYPE.get(ser,'⛔'),
            clean(d.get('效果',d.get('特殊效果','—'))),dur,
            parse_weight(d.get('重','')) or '⛔未给',d.get('价','⛔'),d.get('稀有度','⛔'),
            clean(d.get('配方','—')),'制作（A5 消耗品全可制）',d.get('_sec','')])
    notes=[
'> 状态：`[已定 · 数据行]`（2026-11-12 数据层欠账批 A7；来源 35-consumables.md 46 条实点）',
'> 消耗品在 `TAB-ITEMS` 的 category=其他（无装备槽位、无耐久）；本表是其**效果扩展表**（列集待 30-SCHEMA 下一版立项，本批按 OPEN-0008 执行口径先行登记）。',
'> **effect/duration** 为源稿实点；结算规则在 24-equip-item 第 7 节与 35-consumables 第 1 节三铁律（不占料理位/不绕过阈值/不提供饥饿值）。',
'> **recipe** 保留源稿配方串（材料族名口径 M-3）；输入行 ID 化归 A8 收敛。',
'> 药毒/叠涂/灵药上限等规则不在本表复述（R1），见 35-consumables 第 4.3 节与主稿第 7.4 节。',
]
    n=write_file('30-DATA/41-consumables.md','41-consumables · 消耗品效果表（46 条）',notes,CONS_HEADERS,rows)
    print('41-consumables.md',n,'行')


if __name__=='__main__':
    main()
