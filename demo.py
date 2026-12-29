"""从一块模拟透明度数据中提取轮廓，不需要原画文件。"""
import numpy as np

from regions import segments


if __name__ == "__main__":
    rows = (
        "..#....###.",
        ".###...#.#.",
        "..#....###.",
        "...........",
        ".#.........",
    )
    alpha = np.array([[255 if c == "#" else 0 for c in row] for row in rows], dtype=np.uint8)
    _, pieces = segments(alpha, threshold=128, min_pixels=2)
    for part in sorted(pieces, key=lambda r: r.center[0]):
        print(f"area={part.area} box={part.box} center={part.center}")
