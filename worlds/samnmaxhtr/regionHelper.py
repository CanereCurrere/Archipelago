from .subclasses import SubRegionContainer as SubRegionC
from .regionIds import regionIds

class RegionHelper:
    _rawItems: list[SubRegionC] = []
    _idRegionCache: dict[int, SubRegionC] = {}
    _nameRegionCache:  dict[str, SubRegionC] = {}
    _name_to_id: dict[str,int] = {}

    @staticmethod
    def __getRawItems() -> list[SubRegionC]:
        if RegionHelper._rawItems:
            return RegionHelper._rawItems
        
        for region_id, region in regionIds.items():
            if region.subState is not None:
                for sub in region.subState:
                    # zusammengesetzte ID als String zusammenfügen und in int umwandeln
                    # Beispiel: region_id=12, sub.item=133, sub.state=0 -> "121330" -> 121330
                    composite_id = int(f"{region_id}{sub.item}{sub.state}")
                    composed_name = f"{region.name} - {sub.name}"

                    RegionHelper._rawItems.append(SubRegionC(composite_id, composed_name, region))
            else:
                RegionHelper._rawItems.append(SubRegionC(region_id, region.name, region))

        return RegionHelper._rawItems
    
    @staticmethod
    def IdRegions() -> dict[int, SubRegionC]:
        if RegionHelper._idRegionCache:
            return RegionHelper._idRegionCache

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._idRegionCache[rawItem.regionId] = rawItem

        return RegionHelper._idRegionCache
        
    @staticmethod
    def NameRegions() -> dict[str, SubRegionC]:
        # return cache if available
        if RegionHelper._nameRegionCache:
            return RegionHelper._nameRegionCache

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._nameRegionCache[rawItem.regionName] = rawItem

        return RegionHelper._nameRegionCache
    
    @staticmethod
    def NameToId(name: str) -> int:
        # ensure mapping built
        if not RegionHelper._name_to_id:
            for rawItem in RegionHelper.__getRawItems():
                RegionHelper._name_to_id[rawItem.regionName] = rawItem.regionId

        return RegionHelper._name_to_id[name]
    
    @staticmethod
    def NameIdMapping() -> dict[str,int]:
        # build and return mapping
        if RegionHelper._name_to_id:
            return RegionHelper._name_to_id

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._name_to_id[rawItem.regionName] = rawItem.regionId

        return RegionHelper._name_to_id

