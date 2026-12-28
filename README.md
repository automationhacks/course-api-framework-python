# Building an API test automation framework with Python

## Purpose

Code for TAU (Test automation university) course on building an API framework with Python. Once
ready this would be published at
[Test automation university](https://testautomationu.applitools.com/), You can also find a series of
blogs that I'm writing for this course on my blog
[https://automationhacks.io/](https://automationhacks.io/tags/) under `Python` tag. However, the
video courses are going to have much more context and in depth discussions

## Setup

Ensure you have
[pipenv already installed](https://automationhacks.io/2020/07/12/how-to-manage-your-python-virtualenvs-with-pipenv/):

```zsh
# Install all dependencies in your virtualenv
pipenv install
```

## How to navigate

Each chapter has its own dedicated branch in `/example/<chapter_no>_<topic>` format. For e.g.
`example/01_setup_python_dependencies`

You can either use your IDE or terminal to switch to that branch and see the last updated commit.

```zsh
# Checkout the entire branch
git checkout example/01_setup_python_dependencies
# Checkout to a specific commit, here <sha> can be found using `git log` command
git checkout <sha>
```

## Application under test

This automated test suite covers the `people-api` and `covid-tracker` APIs, which both live in the
[people-api](https://github.com/automationhacks/people-api) repo. Both need to be up before you run
the tests.

`people-api` pins old dependencies which don't install on recent Python versions. This set works on
Python 3.11:

```zsh
git clone https://github.com/automationhacks/people-api
cd people-api
python3.11 -m venv .venv && source .venv/bin/activate
pip install "connexion[swagger-ui]==2.13.1" flask==2.1.2 werkzeug==2.1.2 \
  flask-sqlalchemy==2.5.1 sqlalchemy==1.4.54 flask-marshmallow==0.14.0 \
  marshmallow==3.15.0 marshmallow-sqlalchemy==0.28.0 "setuptools<80"

# Create the database, only needed once
python build_database.py

# Start each of these in its own terminal, from the people-api directory
python server.py
python covid_tracker/covid_tracker.py
```

## How to run

```zsh
# Run all tests (single threaded)
pipenv run pytest

# Run tests in parallel
pipenv run pytest -n auto

# Run the tests for one API
pipenv run pytest -m people
pipenv run pytest -m covid

# See each request and response status live
pipenv run pytest --log-cli-level=INFO
```

### Configuration

Set these environment variables to run against another environment:

| Variable                  | Default                            |
| ------------------------- | ---------------------------------- |
| `PEOPLE_API_URL`          | `http://127.0.0.1:5000/api/people` |
| `COVID_TRACKER_HOST`      | `http://127.0.0.1:3000`            |
| `REQUEST_TIMEOUT_SECONDS` | `10`                               |

### Report portal

```zsh
# Setup report portal on docker
docker-compose -f docker-compose.yml -p reportportal up -d

# Use the API key from your report portal profile page
export RP_API_KEY=<your key>
pipenv run pytest -n auto --reportportal
```

## Project structure

- `clients/` has one client per API. Tests call these instead of using `requests` directly
- `utils/request.py` wraps `requests`, and adds the timeout and request logging
- `tests/conftest.py` has the fixtures. Use `new_person` to create a person which gets deleted after
  the test
- `tests/assertions/` and `tests/helpers/` have assertions and lookups shared between tests
- `tests/data/` has JSON templates for request bodies

## Known issues in people-api

`POST /api/people` with an empty body (`{}`) returns `204` and stores a person with no name, when it
should be rejected. If someone does this, `test_read_all_operation_has_expected_schema` fails until
that person is deleted.

## Discuss?

Feel free to use the
[Github discussions](https://github.com/automationhacks/course-api-framework-python/discussions/1)
in this repo to ✍🏼 your thoughts or even use the disqus comments section on the blogs.

Happy learning!
