import unittest

import numpy as np

from regions import components, segments


def flood(mask):
    """逐像素搜索，作为扫描线实现的独立对照。"""
    width = mask.shape[1]
    left = {(int(y), int(x)) for y, x in zip(*np.nonzero(mask))}
    groups = set()
    while left:
        stack = [left.pop()]
        cells = set()
        while stack:
            y, x = stack.pop()
            cells.add(y * width + x)
            for i in range(y - 1, y + 2):
                for j in range(x - 1, x + 2):
                    if (i, j) in left:
                        left.remove((i, j))
                        stack.append((i, j))
        groups.add(frozenset(cells))
    return groups


class RegionTests(unittest.TestCase):
    def test_all_small_masks(self):
        # 连通域标签只是实现细节，比较每组实际包含的像素。
        for bits in range(512):
            mask = ((bits >> np.arange(9)) & 1).reshape(3, 3).astype(bool)
            labels = components(mask)
            groups = {frozenset(np.flatnonzero(labels == k))
                      for k in np.unique(labels) if k}
            self.assertEqual(flood(mask), groups, bits)

    def test_alpha_boundary_and_diagonal(self):
        a = np.array([[128, 127, 0, 255], [0, 200, 0, 0]], dtype=np.uint8)
        before = a.copy()
        labels, parts = segments(a, threshold=128, min_pixels=2)
        self.assertEqual(len(parts), 1)
        self.assertEqual(parts[0].area, 2)
        self.assertEqual(parts[0].box, (0, 0, 2, 2))
        self.assertEqual(parts[0].center, (1, 1))
        self.assertNotEqual(labels[0, 3], 0)
        np.testing.assert_array_equal(before, a)

    def test_bridge_joins_runs(self):
        mask = np.array([[1, 0, 1, 0, 1], [0, 1, 0, 1, 0]], dtype=bool)
        labels = components(mask)
        self.assertEqual(len(set(labels[mask])), 1)
        self.assertTrue(np.all(labels[~mask] == 0))

    def test_transparent_mask(self):
        labels, pieces = segments(np.zeros((3, 7), dtype=np.uint8), min_pixels=1)
        self.assertEqual(pieces, [])
        self.assertFalse(np.any(labels))


if __name__ == "__main__":
    unittest.main()
