import pytest
from task_manager import TaskManager


@pytest.fixture
def tm():
    return TaskManager()


def test_add_task(tm):
    assert tm.add_task("Купить хлеб") is True
    assert tm.add_task("Позвонить маме") is True


def test_add_empty_task(tm):
    assert tm.add_task("") is False
    assert tm.add_task("   ") is False


def test_remove_task(tm):
    tm.add_task("Задача A")
    tm.add_task("Задача B")
    assert tm.remove_task("Задача A") is True
    assert "Задача A" not in tm.tasks
    assert "Задача B" in tm.tasks


def test_count_tasks(tm):
    tm.add_task("Одна")
    tm.add_task("Две")
    assert tm.count_tasks() == 2


def test_get_task(tm):
    tm.add_task("Первая")
    assert tm.get_task(0) == "Первая"


def test_get_task_invalid_index(tm):
    # Тест ожидает ошибку IndexError при неверном индексе
    tm.add_task("Единственная")
    with pytest.raises(IndexError):
        tm.get_task(5)
@pytest.mark.parametrize("title, expected", [
    ("Задача 1", True),
    ("Задача 2", True),
    ("", False),
    ("   ", False),
])
def test_add_task_parametrized(tm, title, expected):
    assert tm.add_task(title) is expected


@pytest.mark.parametrize("index, expected_exception", [
    (0, None),
    (2, None),
    (3, IndexError),
    (-1, IndexError),
])
def test_get_task_parametrized(tm, index, expected_exception):
    tm.add_task("A")
    tm.add_task("B")
    tm.add_task("C")
    if expected_exception:
        with pytest.raises(expected_exception):
            tm.get_task(index)
    else:
        assert tm.get_task(index) is not None