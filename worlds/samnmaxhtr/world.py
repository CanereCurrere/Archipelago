from worlds.AutoWorld import World

from . import regionHelper, itemHelper, regions, locations, items as myItemsFile, rules, options, subclasses

# from .options import SamAndMaxOptions
# from .regionHelper import RegionHelper
# from .itemHelper import ItemHelper
# from .regions import create_and_connect_regions
# from .items import create_all_items, create_item_from_name
# from .rules import set_all_rules
# from .locations import create_all_locations
# from .subclasses import SamAndMaxItem


class SamAndMaxWorld(World):
    """Sam & Max Hit the Road is a graphical adventure game, originally developed and released by LucasArts in 1993 for DOS and in 1995 for Macintosh computers, being their ninth game to use the SCUMM adventure game engine. A Windows version of the game was later developed by Aaron Giles and released in 2002. It follows Sam and Max across a kitsch, tourist trap pastiche of America (featuring such locales as the World's Largest Ball of Twine and the Mystery Vortex) in search of an escaped bigfoot."""
    game = "Sam and Max - Hit the Road"

    options_dataclass = options.SamAndMaxOptions
    options: options.SamAndMaxOptions
    
    location_name_to_id = regionHelper.RegionHelper.NameIdMapping()

    item_name_to_id = itemHelper.ItemHelper.NameIdMapping()

    origin_region_name = "Intro"

    # Our world class must have certain functions ("steps") that get called during generation.
    # The main ones are: create_regions, create_items, set_rules.
    # For better structure and readability, we put each of these in their own file.
    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def create_items(self) -> None:
        myItemsFile.create_all_items(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_item(self, item: str) -> subclasses.SamAndMaxItem:
        return myItemsFile.create_item_from_name(self, item)