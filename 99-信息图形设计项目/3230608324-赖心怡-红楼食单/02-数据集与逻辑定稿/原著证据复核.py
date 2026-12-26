#!/usr/bin/env python3
"""Verify local S08 evidence against the exact source; never export original passages."""
import argparse, bisect, csv, hashlib, re
from pathlib import Path
EXPECTED = "97dfab8873bd463c3273eaef68cc59b432583bb28639f3157997d1744fe7fb75"
def read_csv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def main():
    a=argparse.ArgumentParser()
    a.add_argument("--project", type=Path, required=True, help="包含02-数据集与逻辑定稿的提交根目录")
    a.add_argument("--source", type=Path, required=True, help="设计者保有的S08原始TXT（不上传）")
    a.add_argument("--output", type=Path, required=True, help="复核CSV输出路径")
    args=a.parse_args()
    data_dir=args.project/"02-数据集与逻辑定稿"
    b=args.source.read_bytes(); digest=hashlib.sha256(b).hexdigest()
    if digest != EXPECTED:
        raise SystemExit("S08文件指纹与既有登记不同；停止复核。")
    lines=b.decode("utf-8-sig").splitlines()
    headers=[(i+1,int(m.group(1))) for i,l in enumerate(lines)
             if (m:=re.match(r"^\[\(第(\d{1,3})章(?:\s|[^\d])",l))]
    if [v for _,v in headers]!=list(range(1,121)):
        raise SystemExit("章标题未形成1–120的连续顺序；停止复核。")
    locations=[x for x,_ in headers]
    def chap(n):
        pos=bisect.bisect_right(locations,n)-1
        return headers[pos][1] if pos>=0 else None
    core=read_csv(data_dir/"基础数据集.csv")
    evidence=read_csv(data_dir/"原始资料/精选原文证据表.csv")
    lookup={r["精选证据ID"]:r for r in evidence}
    if len(lookup)!=len(evidence) or len(core)!=40:
        raise SystemExit("证据ID不唯一或核心数据行数不是40。")
    results=[]
    for row in core:
        q=lookup[row["精选证据ID"]]
        start,end=int(q["起始行"]),int(q["结束行"])
        n=int(row["代表出处回目"])
        range_ok=1<=start<=end<=len(lines)
        got_start,got_end=chap(start),chap(end)
        word_ok=bool(range_ok and q["原文定位词"] and q["原文定位词"] in "".join(lines[start-1:end]))
        id_ok=(q["展示ID"]==row["展示ID"] and q["原候选ID"]==row["原候选ID"] and q["来源ID"]=="S08" and int(q["回目"])==n)
        chapter_ok=range_ok and got_start==got_end==n
        status=id_ok and chapter_ok and word_ok
        results.append([row["展示ID"],row["饮食名称"],q["精选证据ID"],q["来源ID"],n,start,end,got_start,got_end,"通过" if id_ok else "不通过","通过" if chapter_ok else "不通过","通过" if word_ok else "不通过","通过" if status else "待复核"])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["展示ID","饮食名称","精选证据ID","来源ID","数据表代表回目","登记起始行","登记结束行","实际首行所属章","实际末行所属章","ID及来源关联","回目及行号校验","登记定位词命中","整体状态"])
        w.writerows(results)
    ok=sum(x[-1]=="通过" for x in results)
    print(f"sha256={digest}, bytes={len(b)}, lines={len(lines)}, chapters={len(headers)}, matched={ok}/{len(results)}")
    if ok!=len(results):
        raise SystemExit("有不一致记录，不能宣称全部通过。")
if __name__=="__main__":
    main()
