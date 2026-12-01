from dataclasses import dataclass

from objectcatalogue.errors import CorruptedFileError, InvalidEntityError


@dataclass
class Entity:
    """Сущность объекта книги"""
    
    id: str
    name: str
    category: str
    year: int

    # variant
    author: str
    language: str

    def __post_init__(self):
        self.verify_entity()

    def verify_entity(self):
        """Поднимает ошибку InvalidEntityError, если объект неверный"""
        if(type(self.id) != str):
            raise InvalidEntityError()
        if(len(self.id) == 0):
            raise InvalidEntityError()

        if(type(self.name) != str):
            raise InvalidEntityError()
        if(len(self.name) == 0):
            raise InvalidEntityError()

        if(type(self.category) != str):
            raise InvalidEntityError()
        if(len(self.category) == 0):
            raise InvalidEntityError()

        if(type(self.year) != int):
            raise InvalidEntityError()

        if(type(self.author) != str):
            raise InvalidEntityError()
        if(len(self.author) == 0):
            raise InvalidEntityError()

        if(type(self.language) != str):
            raise InvalidEntityError()
        if(len(self.language) == 0):
            raise InvalidEntityError()

    def save_to_json_dict(self, format_version: int) -> dict:
        """Сохраняет объект в json-словарь"""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "year": self.year,
            "author": self.author,
            "language": self.language
        }

def load_from_json_dict(json):
    """Загружает объект из json-словаря"""
    if(type(json) != dict):
        raise CorruptedFileError()

    field_names = ["id", "name", "category", "year", "author", "language"]
    field_values = []
    for f in field_names:
        if(f not in json):
            raise CorruptedFileError()
        
        field_values.append(json[f])

    return Entity(*field_values)