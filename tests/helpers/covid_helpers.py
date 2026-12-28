from lxml import etree


def parse_xml(text):
    return etree.fromstring(text.encode('utf8'))


def total_cases_overall(xml_tree):
    return int(xml_tree.xpath('//data/summary/total_cases')[0].text)


def total_cases_by_country(xml_tree):
    # Each country also has a nested change/total_cases (the daily increase), so only
    # match the direct child here. Using //regions//total_cases would count both.
    search_for = etree.XPath('//data/regions/*/total_cases')
    return [int(cases.text) for cases in search_for(xml_tree)]
