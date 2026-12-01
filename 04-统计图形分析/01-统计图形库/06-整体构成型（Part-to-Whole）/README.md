# 整体构成型（Part-to-Whole）

研究目标：整体各部分的份额和结构。

- [01-饼图（Pie Chart）](./01-%E9%A5%BC%E5%9B%BE%EF%BC%88Pie%20Chart%EF%BC%89/README.md)
- [02-环形图（Donut Chart）](./02-%E7%8E%AF%E5%BD%A2%E5%9B%BE%EF%BC%88Donut%20Chart%EF%BC%89/README.md)
- [03-堆叠条形图（Stacked Bar Chart）](./03-%E5%A0%86%E5%8F%A0%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Stacked%20Bar%20Chart%EF%BC%89/README.md)
- [04-矩形树图（Treemap）](./04-%E7%9F%A9%E5%BD%A2%E6%A0%91%E5%9B%BE%EF%BC%88Treemap%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-饼图（Pie Chart）](./01-%E9%A5%BC%E5%9B%BE%EF%BC%88Pie%20Chart%EF%BC%89/README.md) | part,value | 互斥穷尽非负可加；份额=v/总量 | 分母、角度，分类合计 |
| [02-环形图（Donut Chart）](./02-%E7%8E%AF%E5%BD%A2%E5%9B%BE%EF%BC%88Donut%20Chart%EF%BC%89/README.md) | part,value | 同饼图构成 | 环宽一致，中心不误导总量 |
| [03-堆叠条形图（Stacked Bar Chart）](./03-%E5%A0%86%E5%8F%A0%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Stacked%20Bar%20Chart%EF%BC%89/README.md) | group,part,value | 按组/组成项汇总 | 100%需归一化，绝对值与占比不混 |
| [04-矩形树图（Treemap）](./04-%E7%9F%A9%E5%BD%A2%E6%A0%91%E5%9B%BE%EF%BC%88Treemap%EF%BC%89/README.md) | id,parent_id,value | 层级叶值汇总 | 子项互斥可加；面积守恒 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
