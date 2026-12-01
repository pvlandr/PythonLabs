import pytest

from objectcatalogue.catalogue import Catalogue
from objectcatalogue.entity import Entity
from objectcatalogue.errors import ObjectNotFoundError


def test_add():
    catalogue = Catalogue()
    assert len(catalogue) == 0

    catalogue.add(Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский"))
    assert len(catalogue) == 1

    catalogue.add(Entity("АСПушкинЕвгенийОнегин", "Евгений Онегин", "роман в стихах", 1831, "Александр Сергеевич Пушкин", "русский"))
    assert len(catalogue) == 2

def test_get():
    catalogue = Catalogue()
    entity1 = Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский")
    entity2 = Entity("АСПушкинЕвгенийОнегин", "Евгений Онегин", "роман в стихах", 1831, "Александр Сергеевич Пушкин", "русский")
    catalogue.add(entity1)
    catalogue.add(entity2)

    assert catalogue.get("ЛНТолстойВойнаИМир") == entity1
    assert catalogue.get("АСПушкинЕвгенийОнегин") == entity2

    with pytest.raises(ObjectNotFoundError):
        catalogue.get("test")

def test_remove():
    catalogue = Catalogue()
    catalogue.add(Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский"))
    catalogue.add(Entity("АСПушкинЕвгенийОнегин", "Евгений Онегин", "роман в стихах", 1831, "Александр Сергеевич Пушкин", "русский"))
    assert len(catalogue) == 2

    catalogue.remove("ЛНТолстойВойнаИМир")
    assert len(catalogue) == 1

    with pytest.raises(ObjectNotFoundError):
        catalogue.remove("ЛНТолстойВойнаИМир")

    catalogue.remove("АСПушкинЕвгенийОнегин")
    assert len(catalogue) == 0

    with pytest.raises(ObjectNotFoundError):
        catalogue.remove("АСПушкинЕвгенийОнегин")