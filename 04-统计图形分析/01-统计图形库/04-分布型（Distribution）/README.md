# 分布型（Distribution）

研究目标：数据集中趋势、离散、形态与异常线索。

- [01-直方图（Histogram）](./01-%E7%9B%B4%E6%96%B9%E5%9B%BE%EF%BC%88Histogram%EF%BC%89/README.md)
- [02-箱线图（Box Plot）](./02-%E7%AE%B1%E7%BA%BF%E5%9B%BE%EF%BC%88Box%20Plot%EF%BC%89/README.md)
- [03-密度图（Density Plot）](./03-%E5%AF%86%E5%BA%A6%E5%9B%BE%EF%BC%88Density%20Plot%EF%BC%89/README.md)
- [04-小提琴图（Violin Plot）](./04-%E5%B0%8F%E6%8F%90%E7%90%B4%E5%9B%BE%EF%BC%88Violin%20Plot%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-直方图（Histogram）](./01-%E7%9B%B4%E6%96%B9%E5%9B%BE%EF%BC%88Histogram%EF%BC%89/README.md) | record_id,value | 分箱计数或密度 | 箱宽、样本量、频数与密度口径 |
| [02-箱线图（Box Plot）](./02-%E7%AE%B1%E7%BA%BF%E5%9B%BE%EF%BC%88Box%20Plot%EF%BC%89/README.md) | group,record_id,value | 分组四分位数及须规则 | 说明异常点规则与样本量 |
| [03-密度图（Density Plot）](./03-%E5%AF%86%E5%BA%A6%E5%9B%BE%EF%BC%88Density%20Plot%EF%BC%89/README.md) | record_id,value | 核密度估计 | 带宽、支持域、归一化 |
| [04-小提琴图（Violin Plot）](./04-%E5%B0%8F%E6%8F%90%E7%90%B4%E5%9B%BE%EF%BC%88Violin%20Plot%EF%BC%89/README.md) | group,record_id,value | 分组密度与可选分位数 | 宽度归一化方式与样本量 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
