class CatalogError(BaseException):
    pass

class InvalidEntityError(CatalogError):
    pass

class DuplicateIDError(CatalogError):
    pass

class ObjectNotFoundError(CatalogError):
    pass

class UnsupportedFormatError(CatalogError):
    pass

class CorruptedFileError(CatalogError):
    pass