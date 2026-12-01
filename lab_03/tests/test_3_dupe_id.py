import pytest

from objectcatalogue.catalogue import Catalogue
from objectcatalogue.entity import Entity
from objectcatalogue.errors import DuplicateIDError


def test_dupe_id():
    catalogue = Catalogue()
    catalogue.add(Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский"))

    with pytest.raises(DuplicateIDError):
        catalogue.add(Entity("ЛНТолстойВойнаИМир", "Война и мир", "роман-эпопея", 1865, "Лев Николаевич Толстой", "русский"))