from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import SamAndMaxWorld

def set_all_rules(world: SamAndMaxWorld) -> None:
    set_completion_condition(world)
    
def set_completion_condition(world: SamAndMaxWorld) -> None:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("End Game Credit", world.player)
