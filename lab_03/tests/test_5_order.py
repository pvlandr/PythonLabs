from objectcatalogue.catalogue import Catalogue
from objectcatalogue.entity import Entity


def test_order():
    catalogue = Catalogue()
    entity1 = Entity("entity1", "entity1", "category", 2026, "author", "language")
    entity2 = Entity("entity2", "entity2", "category", 2026, "author", "language")
    entity3 = Entity("entity3", "entity3", "category", 2026, "author", "language")
    entity4 = Entity("entity4", "entity4", "category", 2026, "author", "language")
    entity5 = Entity("entity5", "entity5", "category", 2026, "author", "language")

    order = [entity2, entity3, entity5, entity1, entity4]
    for e in order:
        catalogue.add(e)

    for i,entity in enumerate(catalogue):
        assert entity == order[i]