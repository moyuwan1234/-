# 排名型（Ranking）

研究目标：相对顺序、领先程度与排名变化。

- [01-排序条形图（Ranked Bar Chart）](./01-%E6%8E%92%E5%BA%8F%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Ranked%20Bar%20Chart%EF%BC%89/README.md)
- [02-斜率图（Slope Chart）](./02-%E6%96%9C%E7%8E%87%E5%9B%BE%EF%BC%88Slope%20Chart%EF%BC%89/README.md)
- [03-排名变化图（Bump Chart）](./03-%E6%8E%92%E5%90%8D%E5%8F%98%E5%8C%96%E5%9B%BE%EF%BC%88Bump%20Chart%EF%BC%89/README.md)
- [04-帕累托图（Pareto Chart）](./04-%E5%B8%95%E7%B4%AF%E6%89%98%E5%9B%BE%EF%BC%88Pareto%20Chart%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-排序条形图（Ranked Bar Chart）](./01-%E6%8E%92%E5%BA%8F%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Ranked%20Bar%20Chart%EF%BC%89/README.md) | entity,value | 按值排序，注明并列规则 | 排序键与显示值一致；零基线 |
| [02-斜率图（Slope Chart）](./02-%E6%96%9C%E7%8E%87%E5%9B%BE%EF%BC%88Slope%20Chart%EF%BC%89/README.md) | entity,period,value | 同一实体两期配对 | 时间与度量统一；缺期不插补 |
| [03-排名变化图（Bump Chart）](./03-%E6%8E%92%E5%90%8D%E5%8F%98%E5%8C%96%E5%9B%BE%EF%BC%88Bump%20Chart%EF%BC%89/README.md) | entity,period,rank | 逐期排名，记录并列 | 排名方向与缺失可见；不把名次差当量值差 |
| [04-帕累托图（Pareto Chart）](./04-%E5%B8%95%E7%B4%AF%E6%89%98%E5%9B%BE%EF%BC%88Pareto%20Chart%EF%BC%89/README.md) | category,value | 降序及累计占比=sum前项/总和 | 非负可加；末端100%及分母 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
