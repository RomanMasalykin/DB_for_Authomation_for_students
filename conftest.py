import os

import pytest

import db


@pytest.fixture(scope="session")
def test_collection():
    """Один раз подключается к базе и берёт свою тестовую коллекцию.

    Имя коллекции берётся из TEST_COLLECTION в файле .env,
    чтобы тесты разных студентов не мешали друг другу.
    """
    people = db.connect()  # здесь же читается файл .env
    name = os.getenv("TEST_COLLECTION", "people_test")
    return people.database[name]


@pytest.fixture
def people(test_collection):
    """Даёт каждому тесту пустую коллекцию и очищает её после теста."""
    test_collection.delete_many({})
    yield test_collection
    test_collection.delete_many({})
