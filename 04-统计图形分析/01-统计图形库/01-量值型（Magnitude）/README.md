# 量值型（Magnitude）

研究目标：不同对象的数量及大小差异。

- [01-柱状图与条形图（Bar Chart）](./01-%E6%9F%B1%E7%8A%B6%E5%9B%BE%E4%B8%8E%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Bar%20Chart%EF%BC%89/README.md)
- [02-分组柱状图（Grouped Bar Chart）](./02-%E5%88%86%E7%BB%84%E6%9F%B1%E7%8A%B6%E5%9B%BE%EF%BC%88Grouped%20Bar%20Chart%EF%BC%89/README.md)
- [03-棒棒糖图（Lollipop Chart）](./03-%E6%A3%92%E6%A3%92%E7%B3%96%E5%9B%BE%EF%BC%88Lollipop%20Chart%EF%BC%89/README.md)
- [04-比例符号图（Proportional Symbol Chart）](./04-%E6%AF%94%E4%BE%8B%E7%AC%A6%E5%8F%B7%E5%9B%BE%EF%BC%88Proportional%20Symbol%20Chart%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-柱状图与条形图（Bar Chart）](./01-%E6%9F%B1%E7%8A%B6%E5%9B%BE%E4%B8%8E%E6%9D%A1%E5%BD%A2%E5%9B%BE%EF%BC%88Bar%20Chart%EF%BC%89/README.md) | category,value | 按类别分组可加量求和或明确行计数 | 零基线与共同量纲；不按图形面积 |
| [02-分组柱状图（Grouped Bar Chart）](./02-%E5%88%86%E7%BB%84%E6%9F%B1%E7%8A%B6%E5%9B%BE%EF%BC%88Grouped%20Bar%20Chart%EF%BC%89/README.md) | group,category,value | 组内同单位对齐，分组聚合 | 并列位置与颜色稳定；缺项非零 |
| [03-棒棒糖图（Lollipop Chart）](./03-%E6%A3%92%E6%A3%92%E7%B3%96%E5%9B%BE%EF%BC%88Lollipop%20Chart%EF%BC%89/README.md) | category,value | 逐类值或分组汇总 | 点位置与棒长同一基线 |
| [04-比例符号图（Proportional Symbol Chart）](./04-%E6%AF%94%E4%BE%8B%E7%AC%A6%E5%8F%B7%E5%9B%BE%EF%BC%88Proportional%20Symbol%20Chart%EF%BC%89/README.md) | entity,value | 逐行或按实体聚合 | 圆面积映射值，半径开方；非负 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
