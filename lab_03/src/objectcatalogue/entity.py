from dataclasses import dataclass

from objectcatalogue.errors import InvalidEntityError


@dataclass
class Entity:
    id: str
    name: str
    category: str
    year: int

    # variant
    author: str

    def verify_entity(self):
        if(type(self.id) != str):
            raise InvalidEntityError()

        if(len(self.id) == 0):
            raise InvalidEntityError()

        if(type(self.name) != str):
            raise InvalidEntityError()

        if(type(self.category) != str):
            raise InvalidEntityError()

        if(type(self.year) != int):
            raise InvalidEntityError()

        if(type(self.author) != str):
            raise InvalidEntityError()