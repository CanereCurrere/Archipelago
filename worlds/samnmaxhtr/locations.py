from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import SamAndMaxWorld

from typing import Dict
from BaseClasses import Location
from .subclasses import SamAndMaxRegionContainer as SmRegionC, SubRegionContainer as SmSubRegionC, SamAndMaxSubLocationContainer as SubLoc, SamAndMaxItem
from .regionHelper import RegionHelper
from .locationHelper import CompositeNameFromLocation, CompositeIdFromLocation
from .itemHelper import ItemHelper, IsMax, IsWires, IsMiniGame

class SamAndMaxLocation(Location):
    game = "Sam and Max - Hit the Road"

def create_all_locations(world: SamAndMaxWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: SamAndMaxWorld) -> None:
    
    for itemId, smItem in ItemHelper.IdItems().items():

        if IsMax(itemId) and world.options.start_without_max.value == 0:
            continue

        if IsWires(itemId) and world.options.include_wires.value == 0:
            continue

        if IsMiniGame(itemId) and world.options.include_minigames.value == 0:
            continue

        locId = CompositeIdFromLocation(smItem.location)
        locName = CompositeNameFromLocation(smItem.location)
        region = world.get_region(locName)

        locCode = int(f"{locId}{itemId}")

        location = SamAndMaxLocation(world.player, f"{smItem.name} at {locName}", locCode, region)

        region.locations.append(location)
        
        # item = world.create_item(smItem.name)

        # location.place_locked_item(item)

        # regionById = regionIds[smItem.location.id]
        # regionName = regionById.name

        # if isinstance(smItem.location, SubLoc):
        #     subName = next(x.name for x in regionById.subState if x.item == smItem.location.item and x.state == smItem.location.state)
        #     regionName += f" - {subName}"
            

        # region = world.get_region(regionName)
        
        # logger.info(f"Add Location: {location.name}")
        # region.locations.append(location)

    
def create_events(world: SamAndMaxWorld) -> None:
    credits = world.get_region("End Game Credit")
    credits.add_event("Victory", location_type=SamAndMaxLocation, item_type=SamAndMaxItem)