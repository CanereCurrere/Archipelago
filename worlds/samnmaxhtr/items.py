from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import SamAndMaxWorld

from BaseClasses import Item, ItemClassification
from .itemHelper import ItemHelper, IsMax, IsWires, IsMiniGame
class SamAndMaxItem(Item):
    game = "Sam and Max - Hit the Road"

def create_item_from_name(world: SamAndMaxWorld, name: str) -> SamAndMaxItem:
    item = ItemHelper.NameItems()[name]
    id = ItemHelper.NameToId(item.name)

    classification = ItemClassification.progression if item.progression else ItemClassification.filler
    
    return SamAndMaxItem(name, classification=classification, code=id, player=world.player)

def create_all_items(world: SamAndMaxWorld) -> None:

    for id, item in ItemHelper.IdItems().items():

        if IsMax(id) and world.options.start_without_max.value == 0:
            continue

        if IsWires(id) and world.options.include_wires.value == 0:
            continue

        if IsMiniGame(id) and world.options.include_minigames.value == 0:
            continue
        
        item = world.create_item(item.name)
        world.multiworld.itempool.append(item)