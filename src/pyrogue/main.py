#!/usr/bin/env python3
from importlib.resources import files
import tcod

from .actions import EscapeAction, MovementAction
from .input_handlers import MainGameEventHandler

TILES_PATH = files("pyrogue.assets").joinpath("dejavu10x10_gs_tc.png")

event_handler = MainGameEventHandler()

def main() -> None:
    screen_width = 80
    screen_height = 50

    player_x  = screen_width // 2
    player_y  = screen_height // 2

    tileset = tcod.tileset.load_tilesheet(
        str(TILES_PATH), 32, 8, tcod.tileset.CHARMAP_TCOD
    )

    root_console = tcod.console.Console(screen_width, screen_height, order="F")

    with tcod.context.new(
        columns=screen_width,
        rows=screen_height,
        tileset=tileset,
        title="pyrogue",
        vsync=True,
    ) as context:
        while True:
            root_console.print(x=player_x, y=player_y, text="@")
            context.present(root_console)
            root_console.clear()
            for event in tcod.event.wait():
                action = event_handler.handle_events(event)
                match action:
                    case MovementAction():
                        player_x += action.dx
                        player_y += action.dy
                    case EscapeAction():
                        raise SystemExit()
                    case _:
                        pass

if __name__ == "__main__":
    main()
