# 流向关系型（Flow）

研究目标：来源、去向、节点联系与流量。

- [01-桑基图（Sankey Diagram）](./01-%E6%A1%91%E5%9F%BA%E5%9B%BE%EF%BC%88Sankey%20Diagram%EF%BC%89/README.md)
- [02-冲积图（Alluvial Diagram）](./02-%E5%86%B2%E7%A7%AF%E5%9B%BE%EF%BC%88Alluvial%20Diagram%EF%BC%89/README.md)
- [03-弦图（Chord Diagram）](./03-%E5%BC%A6%E5%9B%BE%EF%BC%88Chord%20Diagram%EF%BC%89/README.md)
- [04-流向地图（Flow Map）](./04-%E6%B5%81%E5%90%91%E5%9C%B0%E5%9B%BE%EF%BC%88Flow%20Map%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-桑基图（Sankey Diagram）](./01-%E6%A1%91%E5%9F%BA%E5%9B%BE%EF%BC%88Sankey%20Diagram%EF%BC%89/README.md) | source,target,weight | 按边汇总非负可加流量 | 带宽映射、进出差异解释；关系不必流量 |
| [02-冲积图（Alluvial Diagram）](./02-%E5%86%B2%E7%A7%AF%E5%9B%BE%EF%BC%88Alluvial%20Diagram%EF%BC%89/README.md) | record_id,stage,category,weight | 跨阶段同一实体或已核迁移记录 | 阶段顺序、流量及重复计数核验 |
| [03-弦图（Chord Diagram）](./03-%E5%BC%A6%E5%9B%BE%EF%BC%88Chord%20Diagram%EF%BC%89/README.md) | source,target,weight | 有向/无向边去重聚合 | 弧段和带宽口径；对称边不重复 |
| [04-流向地图（Flow Map）](./04-%E6%B5%81%E5%90%91%E5%9C%B0%E5%9B%BE%EF%BC%88Flow%20Map%EF%BC%89/README.md) | origin_id,destination_id,weight | OD关联可靠地理键 | 方向、线宽和路径性质；弧线不代表实际路径 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
