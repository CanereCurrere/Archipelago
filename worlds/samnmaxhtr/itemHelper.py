from .subclasses import SamAndMaxItemContainer as SmItemC
from .itemIds import itemIds

def IsMax(id: int) -> bool:
    return id == 35

def IsWires(id: int) -> bool:
    return id == 299

def IsMiniGame(id: int) -> bool:
    return id == 116 or id == 117 or id == 128
        
class ItemHelper:
    _idItemCache: dict[int, SmItemC] = {}
    _nameItemCache:  dict[str, SmItemC] = {}
    _name_to_id: dict[str,int] = {}
    
    @staticmethod
    def IdItems() -> dict[int, SmItemC]:
        # build cache on first use
        if ItemHelper._idItemCache:
            return ItemHelper._idItemCache

        for id, item in itemIds.items():
            ItemHelper._idItemCache[id] = item

        return ItemHelper._idItemCache
        
    @staticmethod
    def NameItems() -> dict[str, SmItemC]:
        # build cache on first use
        if ItemHelper._nameItemCache:
            return ItemHelper._nameItemCache

        for id, item in itemIds.items():
            ItemHelper._nameItemCache[item.name] = item

        return ItemHelper._nameItemCache
    
    @staticmethod
    def NameToId(name: str) -> int:
        # ensure mapping exists
        if not ItemHelper._name_to_id:
            for id, item in itemIds.items():
                ItemHelper._name_to_id[item.name] = id

        return ItemHelper._name_to_id[name]
        
    @staticmethod
    def NameIdMapping() -> dict[str,int]:
        # build and return a mapping of item name -> id
        if ItemHelper._name_to_id:
            return ItemHelper._name_to_id

        for id, item in itemIds.items():
            ItemHelper._name_to_id[item.name] = id

        return ItemHelper._name_to_id

