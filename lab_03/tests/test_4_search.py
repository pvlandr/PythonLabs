from objectcatalogue.catalogue import Catalogue
from objectcatalogue.entity import Entity


def test_search_by_category():
    catalogue = Catalogue()

    cat1_entity1 = Entity("cat1_entity1", "entity", "category1", 2026, "author", "language")
    cat1_entity2 = Entity("cat1_entity2", "entity", "category1", 2026, "author", "language")
    cat1_entity3 = Entity("cat1_entity3", "entity", "category1", 2026, "author", "language")
    cat1_entity4 = Entity("cat1_entity4", "entity", "category1", 2026, "author", "language")

    cat2_entity1 = Entity("cat2_entity1", "entity", "category2", 2026, "author", "language")
    cat2_entity2 = Entity("cat2_entity2", "entity", "category2", 2026, "author", "language")
    cat2_entity3 = Entity("cat2_entity3", "entity", "category2", 2026, "author", "language")

    catalogue.add(cat1_entity1)
    catalogue.add(cat1_entity2)
    catalogue.add(cat2_entity1)
    catalogue.add(cat1_entity3)
    catalogue.add(cat2_entity2)
    catalogue.add(cat2_entity3)
    catalogue.add(cat1_entity4)

    cat1 = catalogue.find_by_category("category1")
    assert len(cat1) == 4
    assert cat1_entity1 in cat1
    assert cat1_entity2 in cat1
    assert cat1_entity3 in cat1
    assert cat1_entity4 in cat1

    cat2 = catalogue.find_by_category("category2")
    assert len(cat2) == 3
    assert cat2_entity1 in cat2
    assert cat2_entity2 in cat2
    assert cat2_entity3 in cat2

def test_search_by_name():
    catalogue = Catalogue()
    entity = Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский")
    catalogue.add(entity)

    assert entity in catalogue.find_by_name("Война и мир")
    assert entity in catalogue.find_by_name("война и мир")
    assert entity in catalogue.find_by_name("ВОЙНА И МИР")
    assert entity in catalogue.find_by_name("Война И Мир")
    assert entity in catalogue.find_by_name("вОЙНА и мИР")