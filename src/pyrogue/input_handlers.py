from typing import Optional, Protocol

import tcod.event

from .actions import Action, EscapeAction, MovementAction

class EventHandler(Protocol):
    def handle_events(self, event: tcod.event.Event) -> Optional[Action]:
        "Handle a single event and return an action or None."
        raise NotImplementedError()

class MainGameEventHandler(EventHandler):
    def handle_events(self, event: tcod.event.Event) -> Optional[Action]:
        match event:
            case tcod.event.Quit():
                return EscapeAction()
            case tcod.event.KeyDown():
                key = event.sym
                if key == tcod.event.KeySym.K:
                    return MovementAction(dx=0, dy=-1)
                elif key == tcod.event.KeySym.J:
                    return MovementAction(dx=0, dy=1)
                elif key == tcod.event.KeySym.H:
                    return MovementAction(dx=-1, dy=0)
                elif key == tcod.event.KeySym.L:
                    return MovementAction(dx=1, dy=0)
                elif key == tcod.event.KeySym.ESCAPE:
                    return EscapeAction()
            case _:
                pass

        return Action()
