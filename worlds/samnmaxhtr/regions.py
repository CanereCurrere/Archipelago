from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import SamAndMaxWorld

from .subclasses import SamAndMaxRegion, SamAndMaxSubLocationContainer as SubLoc, SubRegionContainer as SmSubRegionC
from .regionHelper import RegionHelper
from .locationHelper import CompositeNameFromLocation

def create_and_connect_regions(world: SamAndMaxWorld) -> None:
    create_all_regions(world)
    connect_regions(world)
	
def create_all_regions(world: SamAndMaxWorld) -> None:
    world.multiworld.regions += [ SamAndMaxRegion(x, world.player, world.multiworld) for x in RegionHelper.NameIdMapping().keys()]

def connect_regions(world: SamAndMaxWorld) -> None:
    
    for name, regionC in RegionHelper.NameRegions().items():
        srcRegion = world.get_region(name)

        if regionC.SmRegionC.connects is None:
            continue

        for con in regionC.SmRegionC.connects:
            compName = CompositeNameFromLocation(con)

            dstRegion = world.get_region(compName)
            
            # TODO: Condition
            srcRegion.connect(dstRegion, f"{srcRegion.name} to {dstRegion.name}")

        
            # req: list[str] | None = None
                        
            # if subRegionC.SmRegionC.itemReq is not None and subRegionC.SmRegionC.locationReq is not None:
            #     req = [itemIds[x].name for x in subRegionC.SmRegionC.itemReq]
                
            #     for locReq in subRegionC.SmRegionC.locationReq:
            #         regionById = regionIds[locReq.id]
            #         name = regionById.name
            #         if isinstance(locReq, SubLoc):
            #             subName = next(x.name for x in regionById.subState if x.item == locReq.item and x.state == locReq.state)
            #             name += f" - {subName}"

            #         req.append(name)

            # elif subRegionC.SmRegionC.itemReq is not None:
            #     req = [itemIds[x].name for x in subRegionC.SmRegionC.itemReq]
            # elif subRegionC.SmRegionC.locationReq is not None:
            #     req = []
            #     for locReq in subRegionC.SmRegionC.locationReq:
            #         regionById = regionIds[locReq.id]
            #         name = regionById.name
            #         if isinstance(locReq, SubLoc):
            #             subName = next(x.name for x in regionById.subState if x.item == locReq.item and x.state == locReq.state)
            #             name += f" - {subName}"

            #         req.append(name)

            # if req is None:
            #     regionFromWorld.connect(destinationRegion, connectionName)
            # elif req.count == 1:
            #     regionFromWorld.connect(destinationRegion, connectionName, lambda state: state.has(req[0], world.player))
            # else:
            #     regionFromWorld.connect(destinationRegion, connectionName, lambda state: state.has_all(req, world.player))



            
        
        # req: list[str] | None = None
            
        # if smItem.itemReq is not None and smItem.conationReq is not None:
        #     req = [itemIds[x].name for x in smItem.itemReq]
            
        #     for conReq in smItem.conationReq:
        #         regionById = regionIds[conReq.id]
        #         name = regionById.name
        #         if isinstance(conReq, SubCon):
        #             subName = next(x.name for x in regionById.subState if x.item == conReq.item and x.state == conReq.state)
        #             name += f" - {subName}"

        #         req.append(name)

        # elif smItem.itemReq is not None:
        #     req = [itemIds[x].name for x in smItem.itemReq]
        # elif smItem.conationReq is not None:
        #     req = []
        #     for conReq in smItem.conationReq:
        #         regionById = regionIds[conReq.id]
        #         name = regionById.name
        #         if isinstance(conReq, SubCon):
        #             subName = next(x.name for x in regionById.subState if x.item == conReq.item and x.state == conReq.state)
        #             name += f" - {subName}"

        #         req.append(name)

        # if req is None:
        #     continue

        # conation = world.get_conation(smItem.name)

        # if req.count == 1:
        #     set_rule(conation, lambda state: state.has(req[0], world.player))
        # else:
        #    set_rule(conation, lambda state: state.has_all(req, world.player))