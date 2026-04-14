from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import SamAndMaxWorld

from .subclasses import SamAndMaxLocation, SamAndMaxItem

def set_all_rules(world: SamAndMaxWorld) -> None:
    # set_all_location_rules(world)
    set_completion_condition(world)

# def set_all_location_rules(world: SamAndMaxWorld) -> None:
    # credits = world.get_region("End Game Credit")
    # credits.add_event("Victory", location_type=SamAndMaxLocation, item_type=SamAndMaxItem)

    
def set_completion_condition(world: SamAndMaxWorld) -> None:
    world.multiworld.completion_condition[world.player] = lambda state: state.has("Victory", world.player)
