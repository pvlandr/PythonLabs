import json

import objectcatalogue.entity
from objectcatalogue.entity import Entity
from objectcatalogue.errors import (
    CatalogError,
    CorruptedFileError,
    DuplicateIDError,
    InvalidEntityError,
    ObjectNotFoundError,
    UnsupportedFormatError,
)

supported_formats = [1]

class Catalogue:
    """Каталог библиотечных книг"""
    catalogue_dict: dict[str, Entity]

    def __init__(self):
        self.catalogue_dict = {}

    def add(self, item: Entity):
        """Добавляет новую книгу в каталог"""
        if(type(item) != Entity):
            raise InvalidEntityError(f"item - {type(item)}, а не Entity")
        
        item.verify_entity()

        if(item.id in self.catalogue_dict):
            raise DuplicateIDError(f"Объект с id {item.id} уже существует в каталоге")

        self.catalogue_dict[item.id] = item

    def get(self, item_id: str) -> Entity:
        """Возвращяет книгу с id, равным item_id"""
        if(item_id not in self.catalogue_dict):
            raise ObjectNotFoundError(f"Объекта с id {item_id} не существует в каталоге")

        return self.catalogue_dict[item_id]

    def remove(self, item_id: str):
        """Удаляет книгу с id, равным item_id"""
        if(item_id not in self.catalogue_dict):
            raise ObjectNotFoundError(f"Объекта с id {item_id} не существует в каталоге")

        self.catalogue_dict.pop(item_id)

    def find_by_category(self, category: str):
        """Возвращяет список всех книг с категорией, равной category"""
        output: list[Entity] = []
        for entity in self.catalogue_dict.values():
            if(entity.category == category):
                output.append(entity)

        return output

    def find_by_name(self, name: str):
        """Возвращяет список всех книг с именем, равным name. Поиск нечувствителен к регистру."""
        output: list[Entity] = []
        for entity in self.catalogue_dict.values():
            if(entity.name.lower() == name.lower()):
                output.append(entity)
                
        return output

    def __len__(self):
        return len(self.catalogue_dict)

    def __iter__(self):
        yield from self.catalogue_dict.values()

    def __contains__(self, item_id: str):
        return item_id in self.catalogue_dict

    def load_from_json_file(self, path):
        """Загружает каталог из json-файла"""
        with open(path) as file:
            return self.load_from_json_text(file.read())

    def load_from_json_text(self, text):
        """Загружает каталог из json-строки"""
        try:
            return self.load_from_json_dict(json.loads(text))
        except json.JSONDecodeError as e:
            raise CorruptedFileError(e.msg)

    def load_from_json_dict(self, json):
        """Загружает каталог из json-словаря"""
        orig_catalogue = self.catalogue_dict.copy()

        try:
            self.catalogue_dict.clear()
            if(type(json) != dict):
                raise CorruptedFileError(f"json - {type(json)}, а не dict")
            
            if("format_version" not in json):
                raise CorruptedFileError("Отсутствует обязательное поле format_version")
            format_version = json["format_version"]
            if(type(format_version) != int):
                raise UnsupportedFormatError(f"format_version - {type(format_version)}, а не int")
            if(format_version not in supported_formats):
                raise UnsupportedFormatError(f"format_version {format_version} не поддерживается. Поддерживаемые версии: {", ".join(map(str, supported_formats))}")
            
            if("entities" not in json):
                raise CorruptedFileError("Отсутствует обязательное поле entities")
            entities = json["entities"]
            if(type(entities) != list):
                raise CorruptedFileError(f"entities - {type(entities)}, а не list")
            
            for json_entity in entities:
                entity = objectcatalogue.entity.load_from_json_dict(json_entity)
                self.add(entity)
        except CatalogError:
            self.catalogue_dict.clear()
            for k,v in orig_catalogue.items():
                self.catalogue_dict[k] = v

            raise

    def save_to_json_dict(self, format_version: int | None = None) -> dict:
        """Сохраняет каталог в json-словарь"""
        if(format_version == None):
            format_version = max(supported_formats)
        else:
            if(type(format_version) != int):
                raise UnsupportedFormatError(f"format_version - {type(format_version)}, а не int")
            if(format_version not in supported_formats):
                raise UnsupportedFormatError(f"format_version {format_version} не поддерживается. Поддерживаемые версии: {", ".join(map(str, supported_formats))}")

        entities = []
        for entity in self.catalogue_dict.values():
            entities.append(entity.save_to_json_dict(format_version))

        return { "format_version": format_version, "entities": entities }

    def save_to_json_text(self, format_version: int | None = None) -> str:
        """Сохраняет каталог в json-строку"""
        return json.dumps(self.save_to_json_dict(format_version), indent=4)