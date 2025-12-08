#!/usr/bin/env python3
from importlib.resources import files
import tcod

from pyrogue.engine import Engine

from .input_handlers import MainGameEventHandler
from .entity import Entity
from .game_map import GameMap

TILES_PATH = files("pyrogue.assets").joinpath("dejavu10x10_gs_tc.png")

def main() -> None:
    screen_width = 80
    screen_height = 50

    map_width = 80
    map_height = 45

    tileset = tcod.tileset.load_tilesheet(
        str(TILES_PATH), 32, 8, tcod.tileset.CHARMAP_TCOD
    )

    root_console = tcod.console.Console(screen_width, screen_height, order="F")
    event_handler = MainGameEventHandler()

    player = Entity(x=screen_width // 2, y=screen_height // 2, char="@", color=(255, 255, 255))
    npc = Entity(x=screen_width // 2 - 5, y=screen_height // 2, char="@", color=(255, 255, 0))
    entities = {player, npc}
    game_map = GameMap(width=map_width, height=map_height)
    engine = Engine(entities=entities, event_handler=event_handler, game_map=game_map, player=player)

    with tcod.context.new(
        columns=screen_width,
        rows=screen_height,
        tileset=tileset,
        title="pyrogue",
        vsync=True,
    ) as context:
        while True:
            engine.render(root_console, context)
            events = tcod.event.wait()
            engine.handle_events(events)

if __name__ == "__main__":
    main()
