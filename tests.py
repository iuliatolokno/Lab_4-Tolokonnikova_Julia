from functions import fib_iterative, fib_recursive
from sorts import bubble_sort
from merge import merge_sort
from data_structures import Stack
import generators


def run_tests():
    assert bubble_sort([]) == []
    assert merge_sort([]) == []

    assert bubble_sort([5]) == [5]
    assert merge_sort([5]) == [5]

    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([3, 2, 1]) == [1, 2, 3]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([3, 2, 1]) == [1, 2, 3]

    assert bubble_sort([2, 2, 1, 1]) == [1, 1, 2, 2]
    assert merge_sort([2, 2, 1, 1]) == [1, 1, 2, 2]

    assert bubble_sort([3, -1, 0, -5]) == [-5, -1, 0, 3]
    assert merge_sort([3, -1, 0, -5]) == [-5, -1, 0, 3]

    original = [3, 1, 2]
    bubble_sort(original)
    merge_sort(original)
    assert original == [3, 1, 2]

    try:
        bubble_sort("не список")
        assert False, "должна быть ошибка"
    except TypeError:
        pass
    try:
        merge_sort(123)
        assert False, "должна быть ошибка"
    except TypeError:
        pass

    assert fib_iterative(0) == 0
    assert fib_iterative(1) == 1
    assert fib_iterative(10) == 55
    assert fib_recursive(0) == 0
    assert fib_recursive(1) == 1
    assert fib_recursive(10) == 55
    assert fib_iterative(15) == fib_recursive(15)

    try:
        fib_iterative(-1)
        assert False, "должна быть ошибка"
    except ValueError:
        pass
    try:
        fib_recursive(-5)
        assert False, "должна быть ошибка"
    except ValueError:
        pass

    a = generators.gen_random(50, seed=7)
    b = generators.gen_random(50, seed=7)
    assert a == b

    a = generators.gen_almost_sorted(50, seed=7)
    b = generators.gen_almost_sorted(50, seed=7)
    assert a == b

    a = generators.gen_duplicates(50, seed=7)
    b = generators.gen_duplicates(50, seed=7)
    assert a == b

    a = generators.gen_random(50, seed=1)
    b = generators.gen_random(50, seed=2)
    assert a != b

    s = Stack()
    assert len(s) == 0
    assert not s

    s.push(10)
    s.push(20)
    assert len(s) == 2
    assert s
    assert s.peek() == 20
    assert s.pop() == 20
    assert s.pop() == 10

    try:
        empty = Stack()
        empty.pop()
        assert False, "должна быть ошибка"
    except IndexError:
        pass
    try:
        empty = Stack()
        empty.peek()
        assert False, "должна быть ошибка"
    except IndexError:
        pass

    print("Все тесты пройдены!")

if __name__ == "__main__":
    run_tests()
