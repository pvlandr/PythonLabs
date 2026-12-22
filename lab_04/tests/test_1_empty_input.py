from algorithmpack import sort


def test_empty_bubble():
    a = []
    assert len(a) == 0

    sort.bubble_sort(a)
    assert len(a) == 0

def test_empty_quick():
    a = []
    assert len(a) == 0
    
    sort.quicksort(a)
    assert len(a) == 0