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

    def verify_field(self, field, name, req_type):
        """Поднимает ошибку InvalidEntityError, если поле объекта неверное"""
        if(type(field) != req_type):
            raise InvalidEntityError(f"{name} - {type(field)}, а не {req_type}")

        if(type(field) == str) and (len(field) == 0):
            raise InvalidEntityError(f"Поле {name} пустое")

    def verify_entity(self):
        """Поднимает ошибку InvalidEntityError, если объект неверный"""
        self.verify_field(self.id, "id", str)
        self.verify_field(self.name, "name", str)
        self.verify_field(self.category, "category", str)
        self.verify_field(self.year, "year", int)
        self.verify_field(self.author, "author", str)
        self.verify_field(self.language, "language", str)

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
        raise CorruptedFileError(f"json - {type(json)}, а не dict")

    field_names = ["id", "name", "category", "year", "author", "language"]
    field_values = []
    for f in field_names:
        if(f not in json):
            raise CorruptedFileError(f"Отсутствует обязательное поле {f}")
        
        field_values.append(json[f])

    return Entity(*field_values)