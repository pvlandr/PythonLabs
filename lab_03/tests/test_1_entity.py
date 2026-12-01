import pytest

from objectcatalogue.entity import Entity
from objectcatalogue.errors import InvalidEntityError


def test_valid_entity():
    entity = Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский")
    entity.verify_entity()

def test_invalid_entity():
    with pytest.raises(InvalidEntityError):
        entity = Entity(1, "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский")
        entity.verify_entity()

    with pytest.raises(InvalidEntityError):
        entity = Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", "1865", "Лев Николаевич Толстой", "русский")
        entity.verify_entity()