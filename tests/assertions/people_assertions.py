from assertpy import assert_that
from cerberus import Validator

PERSON_SCHEMA = {
    'fname': {'type': 'string'},
    'lname': {'type': 'string'},
    'person_id': {'type': 'number'},
    'timestamp': {'type': 'string'}
}


def assert_people_have_person_with_first_name(response, first_name):
    assert_that(response.as_dict).extracting('fname').is_not_empty().contains(first_name)


def assert_person_is_present(person):
    assert_that(person, description='Person not found').is_not_none()


def assert_person_matches_schema(person):
    validator = Validator(PERSON_SCHEMA, require_all=True)
    is_valid = validator.validate(person)
    assert_that(is_valid, description=f'{person}: {validator.errors}').is_true()


def assert_is_error(response, status_code, detail):
    assert_that(response.status_code).is_equal_to(status_code)
    assert_that(response.as_dict['detail']).contains(detail)
