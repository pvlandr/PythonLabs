import pytest

from objectcatalogue.catalogue import Catalogue
from objectcatalogue.errors import CorruptedFileError, UnsupportedFormatError


def test_json_empty():
    catalogue = Catalogue()

    with pytest.raises(CorruptedFileError):
        catalogue.load_from_json_file(f"{__file__}/../json_empty.json")

def test_json_missing_version():
    catalogue = Catalogue()

    with pytest.raises(CorruptedFileError):
        catalogue.load_from_json_file(f"{__file__}/../json_missingversion.json")
        
def test_json_missing_entities():
    catalogue = Catalogue()

    with pytest.raises(CorruptedFileError):
        catalogue.load_from_json_file(f"{__file__}/../json_missingentities.json")
        
def test_json_missing_entity_fields():
    catalogue = Catalogue()

    with pytest.raises(CorruptedFileError):
        catalogue.load_from_json_file(f"{__file__}/../json_missingentityfields.json")

def test_json_invalid_version():
    catalogue = Catalogue()

    with pytest.raises(UnsupportedFormatError):
            catalogue.load_from_json_file(f"{__file__}/../json_invalidversion.json")