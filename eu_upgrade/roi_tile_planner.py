"""Overlapping tile planner for large sensor and satellite frames."""


def tile_grid(width, height, tile=512, overlap=32):
    if tile <= 0 or width <= 0 or height <= 0:
        raise ValueError("width, height and tile must be positive")
    if overlap < 0 or overlap >= tile:
        raise ValueError("overlap must be in [0, tile)")
    step = tile - overlap
    xs = list(range(0, max(width - tile, 0) + 1, step))
    if not xs or xs[-1] + tile < width:
        xs.append(max(width - tile, 0))
    ys = list(range(0, max(height - tile, 0) + 1, step))
    if not ys or ys[-1] + tile < height:
        ys.append(max(height - tile, 0))
    tiles = []
    for y in ys:
        for x in xs:
            tiles.append({
                "x": x,
                "y": y,
                "w": min(tile, width - x),
                "h": min(tile, height - y),
            })
    return tiles


def locate(tiles, px, py):
    for idx, t in enumerate(tiles):
        if t["x"] <= px < t["x"] + t["w"] and t["y"] <= py < t["y"] + t["h"]:
            return idx
    return -1
