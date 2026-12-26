import unittest

from eu_upgrade.roi_tile_planner import locate, tile_grid


class TestRoiTilePlanner(unittest.TestCase):
    def test_exact_fit_no_overlap(self):
        tiles = tile_grid(1024, 1024, tile=512, overlap=0)
        self.assertEqual(len(tiles), 4)

    def test_overlap_adds_tiles(self):
        tiles = tile_grid(1024, 1024, tile=512, overlap=32)
        self.assertEqual(len(tiles), 9)

    def test_last_pixel_covered(self):
        tiles = tile_grid(1000, 700, tile=512, overlap=32)
        self.assertNotEqual(locate(tiles, 999, 699), -1)

    def test_locate_inside_tile(self):
        tiles = tile_grid(1024, 1024, tile=512, overlap=0)
        self.assertEqual(locate(tiles, 0, 0), 0)
        self.assertEqual(locate(tiles, 600, 600), 3)

    def test_locate_outside(self):
        tiles = tile_grid(512, 512, tile=512, overlap=0)
        self.assertEqual(locate(tiles, -1, 10), -1)

    def test_rejects_bad_overlap(self):
        with self.assertRaises(ValueError):
            tile_grid(512, 512, tile=512, overlap=512)


if __name__ == "__main__":
    unittest.main()
