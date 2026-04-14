from .subclasses import SubRegionContainer as SubRegionC
from .regionIds import regionIds
        
class RegionHelper:
    _rawItems: list[SubRegionC] =[]
    _idRegionCache: dict[int, SubRegionC] =[]
    _nameRegionCache:  dict[str, SubRegionC] =[]
    _name_to_id: dict[str,int] =[]

    @staticmethod
    def __getRawItems() -> list[SubRegionC]:
        if RegionHelper._rawItems is not None:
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
    
    @staticmethod
    def IdRegions() -> dict[int, SubRegionC]:
        if not RegionHelper._idRegionCache:
            return RegionHelper._idRegionCache

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._idRegionCache[rawItem.id] = rawItem.SmRegionC

        return RegionHelper._idRegionCache
        
    @staticmethod
    def NameRegions() -> dict[str, SubRegionC]:
        if not RegionHelper._nameRegionCache:
            return RegionHelper._nameRegionCache

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._nameRegionCache[rawItem.regionName] = rawItem.SmRegionC

        return RegionHelper._nameRegionCache
    
    @staticmethod
    def NameToId(name: str) -> int:
        if not RegionHelper._name_to_id:
            return RegionHelper._name_to_id[name]

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._name_to_id[rawItem.regionName] = rawItem.regionId

        return RegionHelper._name_to_id[name]
    
    @staticmethod
    def NameIdMapping() -> dict[str,int]:
        if not RegionHelper._name_to_id:
            return RegionHelper._name_to_id

        for rawItem in RegionHelper.__getRawItems():
            RegionHelper._name_to_id[rawItem.regionName] = rawItem.regionId

        return RegionHelper._name_to_id

