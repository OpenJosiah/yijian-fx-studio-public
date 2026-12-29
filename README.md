# 万象工坊 · 透明图集分区

一张透明图集里，几块轮廓可能大小不同，甚至只在对角线上相连。万象工坊 v2.0 按每行连续的不透明区间扫描，再把相邻两行中接触的区间并到一起。这里只需要二维透明度数据，不需要知道画面颜色或固定格宽。

## 运行

使用 Python 3.11 或更高版本和 NumPy。建议在独立环境安装依赖。

```shell
python -m pip install -r requirements.txt
python demo.py
python -m unittest -v
```

[示例](demo.py)中，`#` 是不透明像素，点号是背景。左下角的单独像素不足两个像素，在返回的矩形列表中会被忽略。

```text
..#....###.
.###...#.#.
..#....###.
...........
.#.........
```

```text
area=5 box=(1, 0, 4, 3) center=(2.5, 1.5)
area=8 box=(7, 0, 10, 3) center=(8.5, 1.5)
```

## 使用结果

[regions.py](regions.py)保留了制作工具的两个步骤。

1. `components(mask)` 接收二维布尔数组，返回连通域编号。背景为 0，按八邻域判断连接。
2. `segments(alpha, threshold, min_pixels)` 返回完整标签矩阵和达到面积门槛的区域。矩形采用左闭右开、上闭下开坐标，中心指矩形的几何中心。

小区域仍保留在标签矩阵里。需要剔除它们时，按返回的区域编号取像素。接触在一起的两块内容会被识别为一个区域。

[测试](test_regions.py)枚举全部 512 种 3 × 3 蒙版，用逐像素搜索核对分组，另测透明阈值、斜向接触与多段合并。

## 同系列

[核心扩展系统](https://github.com/OpenJosiah/yijian-quest-extender-public)　/　[便利性扩展](https://github.com/OpenJosiah/yijian-convenience-extender-public)　/　[蓝图工坊](https://github.com/OpenJosiah/yijian-blueprint-workshop-public)　/　[联机扩展](https://github.com/OpenJosiah/yijian-online-extender-public)

本仓库收录《逸剑风云决》非官方 Mod 工具链的部分源码。不包含人物原画、动作数据和资源打包流程。可以离线运行示例和测试。未附开源许可证，其他用途请先联系作者。
