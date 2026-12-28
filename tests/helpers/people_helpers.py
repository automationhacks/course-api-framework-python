from jsonpath_ng import parse


def search_created_user_in(peoples, last_name):
    """Return the person with the given last name, or None if there isn't one"""
    return next((person for person in peoples if person['lname'] == last_name), None)


def search_nodes_using_json_path(peoples, json_path):
    jsonpath_expr = parse(json_path)
    return [match.value for match in jsonpath_expr.find(peoples)]
