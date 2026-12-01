from objectcatalogue.entity import Entity
from objectcatalogue.errors import (
    DuplicateIDError,
    InvalidEntityError,
    ObjectNotFoundError,
)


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

    def remove(self, item_id: str):
        if(item_id not in self.catalogue_dict):
            raise ObjectNotFoundError()

        self.catalogue_dict.pop(item_id)

    def find_by_category(self, category: str):
        for entity in self.catalogue_dict.values():
            if(entity.category == category):
                yield entity

    def find_by_name(self, name: str):
        for entity in self.catalogue_dict.values():
            if(entity.name.lower() == name.lower()):
                yield entity

    def __len__(self):
        return len(self.catalogue_dict)

    def __iter__(self):
        yield from self.catalogue_dict.values()

    def __contains__(self, item_id: str):
        return item_id in self.catalogue_dict