from .subclasses import SamAndMaxLocationContainer as SmLocC, SamAndMaxSubLocationContainer as SmSubLocC, SamAndMaxRegionContainer as SmRegionC
from .regionHelper import RegionHelper

def CompositeIdFromLocation(loc: SmLocC) -> int:
    if isinstance(loc, SmSubLocC):
        return int(f"{loc.id}{loc.item}{loc.state}")
    else:
        return loc.id
    
def CompositeNameFromLocation(loc: SmLocC) -> int:
    targetId = CompositeIdFromLocation(loc)
    target = RegionHelper.IdRegions()[targetId]
    return target.regionName

def CompositeNameFromConnection(region: SmRegionC, loc: SmLocC) -> int:
    targetId = CompositeIdFromLocation(loc)
    target = RegionHelper.IdRegions()[targetId]
    return f"{region.name} - {target.regionName}"

# def CompositeNameFromLocationSimple(loc: SmLocC) -> str:
#     locId = CompositeIdFromLocation(loc)
#     region = RegionHelper.IdRegions()[locId]
#     return CompositeNameFromLocation(region)