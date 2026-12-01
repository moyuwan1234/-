# 相关关系型（Correlation）

研究目标：两个或多个变量之间的关联。

- [01-散点图（Scatter Plot）](./01-%E6%95%A3%E7%82%B9%E5%9B%BE%EF%BC%88Scatter%20Plot%EF%BC%89/README.md)
- [02-气泡图（Bubble Chart）](./02-%E6%B0%94%E6%B3%A1%E5%9B%BE%EF%BC%88Bubble%20Chart%EF%BC%89/README.md)
- [03-相关矩阵热力图（Correlation Heatmap）](./03-%E7%9B%B8%E5%85%B3%E7%9F%A9%E9%98%B5%E7%83%AD%E5%8A%9B%E5%9B%BE%EF%BC%88Correlation%20Heatmap%EF%BC%89/README.md)
- [04-散点矩阵图（Scatterplot Matrix）](./04-%E6%95%A3%E7%82%B9%E7%9F%A9%E9%98%B5%E5%9B%BE%EF%BC%88Scatterplot%20Matrix%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-散点图（Scatter Plot）](./01-%E6%95%A3%E7%82%B9%E5%9B%BE%EF%BC%88Scatter%20Plot%EF%BC%89/README.md) | record_id,x,y | 同一观测两个变量 | 相关非因果；异常与缺失可追溯 |
| [02-气泡图（Bubble Chart）](./02-%E6%B0%94%E6%B3%A1%E5%9B%BE%EF%BC%88Bubble%20Chart%EF%BC%89/README.md) | record_id,x,y,size | 逐行位置加非负第三变量 | 面积∝size；避免遮挡 |
| [03-相关矩阵热力图（Correlation Heatmap）](./03-%E7%9B%B8%E5%85%B3%E7%9F%A9%E9%98%B5%E7%83%AD%E5%8A%9B%E5%9B%BE%EF%BC%88Correlation%20Heatmap%EF%BC%89/README.md) | var_x,var_y,coefficient,n | 同口径相关系数 | 中心0，[-1,1]；算法及样本数 |
| [04-散点矩阵图（Scatterplot Matrix）](./04-%E6%95%A3%E7%82%B9%E7%9F%A9%E9%98%B5%E5%9B%BE%EF%BC%88Scatterplot%20Matrix%EF%BC%89/README.md) | record_id,var1,var2,var3 | 逐行多变量成对视图 | 统一变量尺度与缺失处理 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
