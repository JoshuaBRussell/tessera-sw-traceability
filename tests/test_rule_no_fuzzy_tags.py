import pytest

import test_utils

import definitions
from definitions import CandidateOccurrence, ParsedData, SeverityLevel, RuleVerdict
import rules


# TODO: Think this out further
# TODO: Add more unit tests for differring cases
# Exact Tags:
# - Any number of characters for the name (ABC...)
# - Must have 3 digits for the number (000, 001, ..., 999)
# IMPL REQ-ABC-XXX
# VER REQ-ABC-XXX
# 
# Near Misses:
#
# impl req-abc-xxx
# ver req-abc-xxx
#
# impl req_abc_xxx
# ver req_abc_xxx
#
# impl req abc xxx
# ver req abc xxx
#
# impl req-abc-xxxy
# ver req-abc-xxxy
# 
# Neither tag NOR near miss
# implementation requirment abc xxx
# verification requirment abc xxx


def test_rule_no_data_no_problem():

    parsed_data = test_utils.build_default_parsed_data()

    results = []
    results.extend(rules.rule_no_fuzzy_tags(parsed_data))

    assert results == []


def test_rule_req_and_tag_exist():

    req = test_utils.build_default_requirement()
    occ = test_utils.build_default_occurrence()

    parsed_data = test_utils.build_default_parsed_data(reqs=(req,), occs=(occ,))

    results = []
    results.extend(rules.rule_no_fuzzy_tags(parsed_data))

    assert results == []


def test_no_fuzzy_tags_single_case():

    candidate_occurrence = test_utils.build_default_candidate_occurrence(value = "impl req-test-001")

    parsed_data = ParsedData(reqs = (), occ = (), candidate_occ = (candidate_occurrence, ))

    results = []
    results.extend(rules.rule_no_fuzzy_tags(parsed_data))

    expected_message = message = f"Candidate Tag Found: {candidate_occurrence.value}"

    assert results == [test_utils.build_default_traceability_result(severity = SeverityLevel.ERROR,
                                                                    rule_code = RuleVerdict.CANDIDATE_TAG_FOUND,
                                                                    message = expected_message,
                                                                    req_id = None,
                                                                    file = candidate_occurrence.file,
                                                                    line = candidate_occurrence.line)]


#TODO: Here to help flag incompleteness of the checks
@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_not_impl():
    pass
