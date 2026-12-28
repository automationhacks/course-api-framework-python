import pytest
from assertpy import assert_that, soft_assertions

from tests.assertions.people_assertions import assert_person_matches_schema

pytestmark = pytest.mark.people


def test_read_one_operation_has_expected_schema(people_client, new_person):
    person_id = new_person()['person_id']

    assert_person_matches_schema(people_client.read_one_person_by_id(person_id).as_dict)


def test_read_all_operation_has_expected_schema(people_client):
    persons = people_client.read_all_persons().as_dict

    assert_that(persons).is_not_empty()
    with soft_assertions():
        for person in persons:
            assert_person_matches_schema(person)
