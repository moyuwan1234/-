# 偏差型（Deviation）

研究目标：相对目标、参考值或基准的差异。

- [01-发散条形图（Diverging Bar Chart）](./01-%E5%8F%91%E6%95%A3%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Diverging%20Bar%20Chart%EF%BC%89/README.md)
- [02-子弹图（Bullet Chart）](./02-%E5%AD%90%E5%BC%B9%E5%9B%BE%EF%BC%88Bullet%20Chart%EF%BC%89/README.md)
- [03-瀑布图（Waterfall Chart）](./03-%E7%80%91%E5%B8%83%E5%9B%BE%EF%BC%88Waterfall%20Chart%EF%BC%89/README.md)
- [04-偏差点图（Deviation Dot Plot）](./04-%E5%81%8F%E5%B7%AE%E7%82%B9%E5%9B%BE%EF%BC%88Deviation%20Dot%20Plot%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-发散条形图（Diverging Bar Chart）](./01-%E5%8F%91%E6%95%A3%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Diverging%20Bar%20Chart%EF%BC%89/README.md) | category,value,baseline | 有意义中心的差值 | 正负同尺度；中心定义 |
| [02-子弹图（Bullet Chart）](./02-%E5%AD%90%E5%BC%B9%E5%9B%BE%EF%BC%88Bullet%20Chart%EF%BC%89/README.md) | entity,actual,target | 实际、目标及可选区间 | 区间阈值来源；同单位 |
| [03-瀑布图（Waterfall Chart）](./03-%E7%80%91%E5%B8%83%E5%9B%BE%EF%BC%88Waterfall%20Chart%EF%BC%89/README.md) | step,delta | 依序累计并记录起终值 | 正负变化与起始值闭合 |
| [04-偏差点图（Deviation Dot Plot）](./04-%E5%81%8F%E5%B7%AE%E7%82%B9%E5%9B%BE%EF%BC%88Deviation%20Dot%20Plot%EF%BC%89/README.md) | entity,value,baseline | 差值或与参照的同轴比较 | 参照线明确；不截断制造差异 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
