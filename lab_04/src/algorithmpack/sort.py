def bubble_sort(list: list[int]) -> None:
    verify_type(list, int)

    for l in range(len(list) - 1, 0, -1):
        swapped = False

        for i in range(l):
            a0 = list[i]
            a1 = list[i + 1]

            if(a0 > a1):
                list[i], list[i + 1] = a1, a0
                swapped = True

        if(not swapped):
            break

def quicksort(list: list[int]):
    verify_type(list, int)
    quicksort_range(list, 0, len(list) - 1)

def quicksort_range(list: list[int], start: int, end: int) -> None:
    if(start < 0) or (end < 0):
        return
    l = len(list)
    if(start >= l) or (end >= l):
        return

    diff = end - start
    if(diff < 1):
        return
    elif(diff == 1):
        astart = list[start]
        aend = list[end]
        if(astart > aend):
            list[start], list[end] = aend, astart
        return

    pivot = list[start]
    left_idx = start - 1
    right_idx = end + 1
    while True:
        left_idx += 1
        while list[left_idx] < pivot:
            left_idx += 1
        right_idx -= 1
        while(list[right_idx] > pivot):
            right_idx -= 1
        if(right_idx <= left_idx):
            break
        aleft = list[left_idx]
        aright = list[right_idx]
        list[left_idx], list[right_idx] = aright, aleft

    quicksort_range(list, start, right_idx)
    quicksort_range(list, right_idx + 1, end)

def verify_type(l: list, req_type: type):
    if(type(l) != list):
        raise ValueError("Параметр list должен быть типа list")

    for e in l:
        if(type(e) != req_type):
            raise ValueError(f"Все элементы параметра list должны быть типа {req_type.__name__}")