iter: list[int] = [0, 1, 1]

def get_recursive(n: int) -> int:
    if(n < 0):
        raise ValueError("Fibonacci поддерживается только для чисел >= 0.")
    if(n == 0):
        return 0
    if(n == 1) or (n == 2):
        return 1
    return get_recursive(n - 1) + get_recursive(n - 2)

def get_iterative(n: int) -> int:
    if(n < 0):
        raise ValueError("Fibonacci поддерживается только для чисел >= 0.")
    if(n >= len(iter)):
        for i in range(len(iter), n + 1):
            iter.append(iter[i - 1] + iter[i - 2])
    return iter[n]