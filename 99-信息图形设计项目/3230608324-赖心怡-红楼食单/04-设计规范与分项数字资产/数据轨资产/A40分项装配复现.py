#!/usr/bin/env python3
"""Reassemble A40 using the separate data track and registered illustration PNGs."""
import argparse, base64, csv, math, struct
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET
S="http://www.w3.org/2000/svg"; XL="http://www.w3.org/1999/xlink"
ET.register_namespace("",S); ET.register_namespace("xlink",XL)
def t(n): return f"{{{S}}}{n}"
def read_csv(p):
    with p.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))
def expect(ok,msg):
    if not ok: raise ValueError(msg)
def same(a,b,tol=.0011): return abs(float(a)-float(b))<=tol
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True,help="新装配SVG，不覆盖正式成稿")
    a=p.parse_args(); root=a.project
    d=root/"02-数据集与逻辑定稿"
    assets=root/"04-设计规范与分项数字资产"
    dat=assets/"数据轨资产"; art=assets/"画风轨资产"
    rows=read_csv(d/"基础数据集.csv")
    derived=read_csv(d/"派生统计表.csv")
    geo=read_csv(dat/"几何和视觉映射.csv")
    artreg=read_csv(art/"图符资产登记_40款.csv")
    byid={r["展示ID"]:r for r in geo}
    byart={r["展示ID"]:r for r in artreg}
    ids=[r["展示ID"] for r in rows]
    expect(len(ids)==len(set(ids))==len(byid)==len(byart)==40,"资产或数据ID不齐")
    expect(set(ids)==set(byid)==set(byart),"数据/资产ID集合不一致")
    expect(rows==sorted(rows,key=lambda r:r["拼音检索键候选"]),"拼音全拼未排序")
    cats=Counter(r["展示类别"] for r in rows)
    chapters=Counter(int(r["代表出处回目"]) for r in rows)
    letters=Counter(r["首字母索引"] for r in rows)
    expected_stats={"展示类别":cats,"代表回目":{str(k):v for k,v in chapters.items()},"首字母索引":letters}
    expect(len(derived)==sum(map(len,expected_stats.values())),"派生表行数不一致")
    for r in derived:
        n=expected_stats[r["统计维度"]][r["分组值"]]
        expect(int(r["条目数量"])==n and int(r["分母"])==40 and same(float(r["占比"]),n/40,1e-6),"派生值不匹配")
    svg=ET.parse(dat/"A40-数据几何与统计图.svg").getroot()
    expect(svg.get("viewBox")=="0 0 3000 2120","画幅/数据几何变更")
    expect(not list(svg.iter(t("image"))),"数据轨不得含画风图片")
    groups=[g for g in svg if g.get("id","").startswith("M")]
    expect([g.get("id") for g in groups]==ids,"数据轨ID/排列不匹配")
    category_order=["菜肴","汤羹","点心","粥饭","茶饮","酒饮","特色饮品"]
    palette={r["展示类别"]:byid[r["展示ID"]]["类别HEX"] for r in rows}
    expect(len(cats)==7 and len(letters)==16,"分类/索引组异常")
    top=sorted(chapters.items(),key=lambda z:(-z[1],z[0]))[:4]
    # Proportional bar geometries and direct labels: check actual SVG values against independent CSV recomputation.
    rectangles=[e for e in svg if e.tag==t("rect")]
    stack=sorted([e for e in rectangles if same(e.get("y","-1"),1874) and same(e.get("height","-1"),48)],key=lambda e:float(e.get("x")))
    expect(len(stack)==7,"未取得7个比例堆叠段")
    cursor=82
    for cat,e in zip(category_order,stack):
        width=1536*cats[cat]/40
        expect(same(e.get("x"),cursor) and same(e.get("width"),width) and e.get("fill")==palette[cat],"类别统计几何错误："+cat)
        cursor+=width
    expect(same(cursor,1618),"类别堆叠条总宽异常")
    horizontal=sorted([e for e in rectangles if same(e.get("x","-1"),1920) and same(e.get("height","-1"),19)],key=lambda e:float(e.get("y")))
    expect(len(horizontal)==4,"代表回目条应为四项")
    alltexts=[el for el in svg if el.tag==t("text")]
    for (chapter,n),e in zip(top,horizontal):
        expect(same(e.get("width"),790*n/top[0][1]),"回目条比例有误")
        yy=float(e.get("y"))+18
        expect(any(el.text==f"第{chapter}回" and same(el.get("y"),yy) for el in alltexts) and any(el.text==str(n) and same(el.get("y"),yy) for el in alltexts),"回目/值直标错误")
    expect(any(el.text=="67.5%" for el in alltexts) and sum(cats[c] for c in category_order[:3])==27,"类别结论错误")
    def icon(id,cx,cy,scale=1):
        file=art/byart[id]["独立资产文件"]
        raw=file.read_bytes()
        expect(raw[:8]==b"\x89PNG\r\n\x1a\n" and struct.unpack(">II",raw[16:24])==(490,300),"图符PNG画布异常："+id)
        e=ET.Element(t("image"), {"id":"art-"+id, "x":f"{cx-122.5*scale:.6f}","y":f"{cy-75*scale:.6f}","width":f"{245*scale:.6f}","height":f"{150*scale:.6f}","preserveAspectRatio":"none",f"{{{XL}}}href":"data:image/png;base64,"+base64.b64encode(raw).decode("ascii")})
        return e
    for i,(r,g) in enumerate(zip(rows,groups)):
        id=r["展示ID"];geom=byid[id];reg=byart[id]
        expect(reg["名称"]==r["饮食名称"] and reg["类别"]==r["展示类别"] and reg["代表回目"]==r["代表出处回目"],"图符登记数据不匹配： "+id)
        c=g.find(t("circle"));arc=g.find(t("path"));texts=g.findall(t("text"))
        cx=float(c.get("cx"));cy=float(c.get("cy"))
        expect(same(cx,82+(i%8+.5)*354.5) and same(cy,381+(i//8)*314) and same(c.get("r"),147),"网格几何与规定不一致："+id)
        expect(same(cx,geom["圆心x"]) and same(cy,geom["圆心y"]) and arc.get("stroke")==geom["类别HEX"] and arc.get("stroke")==palette[r["展示类别"]],"几何/职能色错误："+id)
        expect(texts[0].text==r["首字母索引"] and texts[1].text.rstrip("*※")==r["饮食名称"] and texts[2].text==r["展示类别"]+" · 第"+r["代表出处回目"]+"回","显示字段错误："+id)
        # Insert the independent 245×150 artboard (490×300 pixels), centered at the data-track art anchor.
        g.insert(list(g).index(texts[1]),icon(id,cx,cy-16))
    # Demonstration of the same lexical item; re-use the registered asset rather than create another artwork.
    demo=next(r["展示ID"] for r in rows if r["饮食名称"]=="莲叶羹")
    label=next(el for el in svg if el.tag==t("text") and el.text=="莲叶羹")
    e=icon(demo,1039,122,min(103/223,59/123));e.set("id","art-reading-demo")
    svg.insert(list(svg).index(label),e)
    expect(len(list(svg.iter(t("image"))))==41,"需要40款图符+1次示例复用")
    svg.find(t("desc")).text="二次分项装配复现实验：只使用基础数据、独立数据轨和已登记40个PNG图符；未读取原成稿图像。"
    a.output.parent.mkdir(parents=True,exist_ok=True)
    ET.ElementTree(svg).write(a.output,encoding="utf-8",xml_declaration=True)
    print("40/40名称、类别、回目、字母、坐标及图符ID匹配；7类/16组/23个代表回目复算一致；两组统计几何一致；41个图片引用（40独立+1复用）。")
if __name__=="__main__":
    main()
