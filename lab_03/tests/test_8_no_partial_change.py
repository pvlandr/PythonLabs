import pytest

from objectcatalogue.catalogue import Catalogue
from objectcatalogue.entity import Entity
from objectcatalogue.errors import CatalogError


def test_no_partial_change():
    catalogue = Catalogue()
    catalogue.add(Entity("entity1", "entity1", "category", 2026, "author", "language"))
    catalogue.add(Entity("entity2", "entity2", "category", 2026, "author", "language"))
    catalogue.add(Entity("entity3", "entity3", "category", 2026, "author", "language"))
    catalogue.add(Entity("entity4", "entity4", "category", 2026, "author", "language"))
    catalogue.add(Entity("entity5", "entity5", "category", 2026, "author", "language"))
    catalogue.add(Entity("entity6", "entity6", "category", 2026, "author", "language"))

    orig_len = len(catalogue)
    orig_entities = list(catalogue)

    with pytest.raises(CatalogError):
        catalogue.load_from_json_file(f"{__file__}/../json_missingentityfields.json")

    assert len(catalogue) == orig_len
    for i,entity in enumerate(catalogue):
        assert entity == orig_entities[i]
