"""透明度蒙版上的八邻域分区，矩形右边和下边不计入区域。"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def components(mask):
    """按水平游程做八邻域合并。输入只有透明度，无需 OpenCV 或按颜色猜背景。"""
    labels = np.zeros(mask.shape, dtype=np.int32)
    parent = [0]
    def root(index):
        while index != parent[index]:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    # 一次求整张图的游程边界，短行较多的动画逐帧处理时避免重复扩边。
    padded = np.pad(mask, ((0,0),(1,1)))
    edges = padded[:,1:] != padded[:,:-1]
    prev = []
    for y, row in enumerate(edges):
        boundaries = np.flatnonzero(row)
        cursor = 0
        current = []
        for left, right in boundaries.reshape(-1, 2):
            while cursor < len(prev) and prev[cursor][1] < left:
                cursor += 1
            leader = 0
            for j in range(cursor, len(prev)):
                a, _, idx = prev[j]
                if a > right:
                    break
                node = root(idx)
                if leader:
                    parent[node] = leader
                else:
                    leader = node
            if not leader:
                leader = len(parent)
                parent.append(leader)
            labels[y, left:right] = leader
            current.append((left, right, leader))
        prev = current
    remap = np.array([root(i) for i in range(len(parent))], dtype=np.int32)
    return remap[labels]


@dataclass(frozen=True)
class Region:
    key: int
    area: int
    box: tuple[int, int, int, int]

    @property
    def center(self):
        l, t, r, b = self.box
        return ((l+r)/2, (t+b)/2)


def segments(alpha, threshold=128, min_pixels=1000):
    labels = components(alpha >= threshold)
    areas = np.bincount(labels.ravel())
    regions = []
    for idx in np.flatnonzero(areas >= min_pixels):
        if idx == 0:
            continue
        y, x = np.nonzero(labels == idx)
        box = int(x.min()), int(y.min()), int(x.max())+1, int(y.max())+1
        regions.append(Region(int(idx), int(areas[idx]), box))
    return labels, regions
