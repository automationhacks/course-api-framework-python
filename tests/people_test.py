import pytest
import requests

from tests.assertions.people_assertions import *
from tests.helpers.people_helpers import *

pytestmark = pytest.mark.people

UNKNOWN_PERSON_ID = 999999999


def test_read_all_has_kent(people_client, logger):
    """
    Test on hitting People GET API, we get a user named kent in the list of people
    """
    response = people_client.read_all_persons()

    assert_that(response.status_code).is_equal_to(requests.codes.ok)
    logger.info('User successfully read')
    assert_people_have_person_with_first_name(response, first_name='Kent')


def test_read_one_person_by_id(people_client, new_person):
    person = new_person()

    response = people_client.read_one_person_by_id(person['person_id'])

    assert_that(response.status_code).is_equal_to(requests.codes.ok)
    assert_that(response.as_dict).is_equal_to(person)


def test_new_person_can_be_added(people_client, new_person):
    person = new_person()

    peoples = people_client.read_all_persons().as_dict
    assert_person_is_present(search_created_user_in(peoples, person['lname']))


def test_person_can_be_added_with_a_json_template(people_client, new_person, create_data):
    new_person(create_data)

    peoples = people_client.read_all_persons().as_dict
    result = search_nodes_using_json_path(peoples, json_path='$.[*].lname')
    assert_that(result).contains(create_data['lname'])


def test_person_can_be_updated(people_client, new_person):
    person = new_person()
    changes = {'fname': 'Updated', 'lname': person['lname']}

    response = people_client.update_person(person['person_id'], changes)

    assert_that(response.status_code).is_equal_to(requests.codes.ok)
    updated = people_client.read_one_person_by_id(person['person_id']).as_dict
    assert_that(updated).is_equal_to({**person, **changes}, ignore='timestamp')


def test_created_person_can_be_deleted(people_client, new_person):
    person_id = new_person()['person_id']

    response = people_client.delete_person(person_id)

    assert_that(response.status_code).is_equal_to(requests.codes.ok)
    assert_is_error(people_client.read_one_person_by_id(person_id), requests.codes.not_found, 'not found')


def test_duplicate_person_is_rejected(people_client, new_person, create_data):
    new_person(create_data)

    _, response = people_client.create_person(create_data)

    assert_is_error(response, requests.codes.conflict, 'already exists')


def test_person_cannot_be_updated_to_match_another(people_client, new_person):
    first, second = new_person(), new_person()

    response = people_client.update_person(
        second['person_id'], {'fname': first['fname'], 'lname': first['lname']})

    assert_is_error(response, requests.codes.conflict, 'already exists')


@pytest.mark.parametrize('body', [
    {'fname': 5, 'lname': 'Number as first name'},
    {'fname': 'Number as last name', 'lname': 5},
])
def test_person_with_wrong_field_type_is_rejected(people_client, body):
    _, response = people_client.create_person(body)

    assert_is_error(response, requests.codes.bad_request, "is not of type 'string'")


@pytest.mark.parametrize('call', [
    pytest.param(lambda client: client.read_one_person_by_id(UNKNOWN_PERSON_ID), id='read'),
    pytest.param(lambda client: client.update_person(
        UNKNOWN_PERSON_ID, {'fname': 'No', 'lname': 'One'}), id='update'),
    pytest.param(lambda client: client.delete_person(UNKNOWN_PERSON_ID), id='delete'),
])
def test_unknown_person_is_not_found(people_client, call):
    assert_is_error(call(people_client), requests.codes.not_found, 'not found')
