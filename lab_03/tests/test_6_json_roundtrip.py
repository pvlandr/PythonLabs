from objectcatalogue.catalogue import Catalogue
from objectcatalogue.entity import Entity


def test_json_roundtrip():
    catalogue1 = Catalogue()
    catalogue1.add(Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский"))
    catalogue1.add(Entity("АСПушкинЕвгенийОнегин", "Евгений Онегин", "роман в стихах", 1831, "Александр Сергеевич Пушкин", "русский"))

    json = catalogue1.save_to_json_text()

    catalogue2 = Catalogue()
    catalogue2.load_from_json_text(json)

    assert len(catalogue1) == len(catalogue2)

    z = list(zip(catalogue1, catalogue2, strict=True))
    for entity1, entity2 in z:
        assert entity1.id == entity2.id
        assert entity1.name == entity2.name
        assert entity1.category == entity2.category
        assert entity1.year == entity2.year
        assert entity1.author == entity2.author
        assert entity1.language == entity2.language