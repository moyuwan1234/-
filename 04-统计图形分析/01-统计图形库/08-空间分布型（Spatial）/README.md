# 空间分布型（Spatial）

研究目标：数据的地理位置、区域差异与分布。

- [01-分级设色地图（Choropleth Map）](./01-%E5%88%86%E7%BA%A7%E8%AE%BE%E8%89%B2%E5%9C%B0%E5%9B%BE%EF%BC%88Choropleth%20Map%EF%BC%89/README.md)
- [02-比例符号地图（Proportional Symbol Map）](./02-%E6%AF%94%E4%BE%8B%E7%AC%A6%E5%8F%B7%E5%9C%B0%E5%9B%BE%EF%BC%88Proportional%20Symbol%20Map%EF%BC%89/README.md)
- [03-点密度地图（Dot Density Map）](./03-%E7%82%B9%E5%AF%86%E5%BA%A6%E5%9C%B0%E5%9B%BE%EF%BC%88Dot%20Density%20Map%EF%BC%89/README.md)
- [04-变形地图（Cartogram）](./04-%E5%8F%98%E5%BD%A2%E5%9C%B0%E5%9B%BE%EF%BC%88Cartogram%EF%BC%89/README.md)

主分类按叙事任务决定，同一图形可跨类别使用。

[返回图形库](../README.md)

## 新规字段、计算与精度核查（2026-12-01）

| 图形 | 字段候选 | 聚合／映射 | 精度门禁 |
|---|---|---|---|
| [01-分级设色地图（Choropleth Map）](./01-%E5%88%86%E7%BA%A7%E8%AE%BE%E8%89%B2%E5%9C%B0%E5%9B%BE%EF%BC%88Choropleth%20Map%EF%BC%89/README.md) | region_id,geometry_id,value,denominator | 空间连接与区域比率 | 投影/色阶/分母，原始总量审慎 |
| [02-比例符号地图（Proportional Symbol Map）](./02-%E6%AF%94%E4%BE%8B%E7%AC%A6%E5%8F%B7%E5%9C%B0%E5%9B%BE%EF%BC%88Proportional%20Symbol%20Map%EF%BC%89/README.md) | location_id,latitude,longitude,value | 空间锚与量值聚合 | 圆面积；引导线仅保持身份 |
| [03-点密度地图（Dot Density Map）](./03-%E7%82%B9%E5%AF%86%E5%BA%A6%E5%9C%B0%E5%9B%BE%EF%BC%88Dot%20Density%20Map%EF%BC%89/README.md) | region_id,geometry_id,count | 明确每点单位与位置方法 | 点位置若模拟不得解读为真实个体 |
| [04-变形地图（Cartogram）](./04-%E5%8F%98%E5%BD%A2%E5%9C%B0%E5%9B%BE%EF%BC%88Cartogram%EF%BC%89/README.md) | region_id,geometry_id,value | 面积变形与源地理映射 | 面积误差、拓扑及识别辅助 |

保留原图、原始模拟CSV及分析，新增规范为制作核查，不冒充对示意已重新实测。详见[36种字段契约](../../09-36种统计图形字段契约与精度门禁.md)。
