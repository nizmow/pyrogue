from typing import Tuple

import numpy as np

# Console.tiles_rgb expects this type -- not sure why we can't get it from tcod directly
graphic_dt = np.dtype(
    [
        ("ch", np.int32),  # Unicode codepoint
        ("fg", "3B"),      # 3 unsigned bytes, for RGB colors
        ("bg", "3B"),
    ]
)

tile_dt = np.dtype(
    [
        ("walkable", np.bool), # True if we can walk over this
        ("transparent", np.bool), # True if this tile doesn't block FOV
        ("dark", graphic_dt), # Graphic for when this tile is NOT in FOV
    ]
)