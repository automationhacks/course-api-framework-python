import pytest
import requests
from assertpy import assert_that

from tests.helpers.covid_helpers import parse_xml, total_cases_by_country, total_cases_overall

pytestmark = pytest.mark.covid


@pytest.fixture
def summary(covid_client):
    response = covid_client.read_latest_summary()
    assert_that(response.status_code).is_equal_to(requests.codes.ok)
    return parse_xml(response.text)


def test_covid_cases_have_crossed_a_million(summary):
    assert_that(total_cases_overall(summary)).is_greater_than(1000000)


def test_overall_covid_cases_match_sum_of_total_cases_by_country(summary):
    cases_by_country = total_cases_by_country(summary)

    assert_that(cases_by_country).is_not_empty()
    assert_that(sum(cases_by_country)).is_equal_to(total_cases_overall(summary))
