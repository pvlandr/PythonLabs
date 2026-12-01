class CatalogError(BaseException):
    """Базовый тип ошибок в модуле objectcatalogue"""

class InvalidEntityError(CatalogError):
    """Ошибка при создании неправильной сущности объекта"""

class DuplicateIDError(CatalogError):
    """Ошибка при добавлении объекта с дубликатом ID"""

class ObjectNotFoundError(CatalogError):
    """Ошибка при не найденном объекте"""

class UnsupportedFormatError(CatalogError):
    """Ошибка при загрузке неподдерживаемой версии файла"""

class CorruptedFileError(CatalogError):
    """Ошибка при загрузке поврежденного файла"""