from objectcatalogue.entity import Entity
from objectcatalogue.errors import InvalidEntityError, DuplicateIDError, ObjectNotFoundError

class Catalogue:
    catalogue_dict: dict[str, Entity]

    def __init__(self):
        self.catalogue_dict = []

    def add(self, item: Entity):
        if(type(item) != Entity):
            raise InvalidEntityError()
        
        item.verify_entity()

        if(item.id in self.catalogue_dict):
            raise DuplicateIDError()

        self.catalogue_dict[item.id] = item

    def get(self, item_id: str) -> Entity:
        if(item_id not in self.catalogue_dict):
            raise ObjectNotFoundError()

        return self.catalogue_dict[item_id]

    def remove(self, item_id: str) -> bool:
        if(item_id not in self.catalogue_dict):
            return False

        self.catalogue_dict.pop(item_id)
        return True

    def find_by_category(self, category: str):
        yield None

    def find_by_name(self, name: str):
        yield None

    def __len__(self):
        return len(self.catalogue_dict)

    def __iter__(self):
        yield None

    def __contains__(self, item_id: str):
        return item_id in self.catalogue_dict