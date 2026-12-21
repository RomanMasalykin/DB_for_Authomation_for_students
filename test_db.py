import pytest

import db

def test_add_contact_save_all_fields(people):
    contact_id = db.add_contact(people, "Aragorn", "1238764536", "gondor@gmail.com")
    saved = people.find_one({"_id": contact_id})
    print(saved)
    assert saved is not None
    assert saved["name"] == "Aragorn"
    assert saved["phone"] == "1238764536"
    assert saved["email"] == "gondor@gmail.com"


def test_add_contact_with_empty_field_email(people):
    contact_id = db.add_contact(people, "Frodo", "1228764536")
    assert people.find_one({"_id": contact_id}) != ""


def test_add_two_contact_get_different_ids(people):
    first_id = db.add_contact(people, "Gimli", "12786537483")
    second_id = db.add_contact(people, "Legolas", "1238764336")
    assert first_id != second_id
    assert people.count_documents({}) == 2

def test_update_contact(people):
    contact_id = db.add_contact(people, "Teoden", "12745638464", "king@gmail.com")
    changes = {"name": "Theoden", "phone":"37645729928", "email":"died@gmail.com"}
    assert db.update_contact(people, contact_id, changes) == True
    assert people.find_one({"_id": contact_id})["name"] == "Theoden"
    assert people.find_one({"_id": contact_id})["email"] == "died@gmail.com"
    assert people.find_one({"_id": contact_id})["phone"] == "37645729928"



def test_update_contact_without_changes(people):
    contact_id = db.add_contact(people, "Theoden", "12745638464", "king@gmail.com")

    assert db.update_contact(people, contact_id, {}) is False


def test_get_contact(people):
    assert db.list_contacts(people) == []


def test_list_return_sorted_by_name(people):
    db.add_contact(people, "Sam", "12786537483")
    db.add_contact(people, "Merry", "1238764336")
    db.add_contact(people, "Pippin", "12786537483")

    names = []
    for contact in db.list_contacts(people):
        names.append(contact["name"])
    assert names == ["Sam", "Merry", "Pippin"]


def test_find_after_update_contact(people):
    contact_id = db.add_contact(people, "Teoden", "12745638464", "king@gmail.com")
    changes = {"name": "Theoden", "phone":"37645729928", "email":"died@gmail.com"}
    db.update_contact(people, contact_id, changes)

    assert db.find_contacts(people, "Theoden") == []
    assert db.find_contacts(people, "Theoden") == []