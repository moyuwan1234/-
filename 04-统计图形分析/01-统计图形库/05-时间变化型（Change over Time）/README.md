# 时间变化型（Change over Time）

研究目标：随时间发生的趋势、变化与累计。

- [01-折线图（Line Chart）](./01-%E6%8A%98%E7%BA%BF%E5%9B%BE%EF%BC%88Line%20Chart%EF%BC%89/README.md)
- [02-面积图（Area Chart）](./02-%E9%9D%A2%E7%A7%AF%E5%9B%BE%EF%BC%88Area%20Chart%EF%BC%89/README.md)
- [03-时间序列柱状图（Time Series Column Chart）](./03-%E6%97%B6%E9%97%B4%E5%BA%8F%E5%88%97%E6%9F%B1%E7%8A%B6%E5%9B%BE%EF%BC%88Time%20Series%20Column%20Chart%EF%BC%89/README.md)
- [04-迷你趋势图（Sparkline）](./04-%E8%BF%B7%E4%BD%A0%E8%B6%8B%E5%8A%BF%E5%9B%BE%EF%BC%88Sparkline%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-折线图（Line Chart）](./01-%E6%8A%98%E7%BA%BF%E5%9B%BE%EF%BC%88Line%20Chart%EF%BC%89/README.md) | date,value,series | 真实时序，按需要聚合 | 时间间隔与缺失断点，不伪造插值 |
| [02-面积图（Area Chart）](./02-%E9%9D%A2%E7%A7%AF%E5%9B%BE%EF%BC%88Area%20Chart%EF%BC%89/README.md) | date,value,series | 时序，非负或明确有符号 | 面积基线；堆叠须可加 |
| [03-时间序列柱状图（Time Series Column Chart）](./03-%E6%97%B6%E9%97%B4%E5%BA%8F%E5%88%97%E6%9F%B1%E7%8A%B6%E5%9B%BE%EF%BC%88Time%20Series%20Column%20Chart%EF%BC%89/README.md) | date,value | 按等口径时间区间聚合 | 桶宽与单位；零基线 |
| [04-迷你趋势图（Sparkline）](./04-%E8%BF%B7%E4%BD%A0%E8%B6%8B%E5%8A%BF%E5%9B%BE%EF%BC%88Sparkline%EF%BC%89/README.md) | date,value,series | 同序列采样 | 共享尺度或声明独立范围；给起止值 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
