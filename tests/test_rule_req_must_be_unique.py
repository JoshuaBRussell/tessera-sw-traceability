
import pytest
import dataclasses

import test_utils

import definitions
from definitions import ReqStatus, TraceabilityResult, SeverityLevel, RuleVerdict
import rules



def test_rule_req_must_be_unique_two_duplicates():


    duplicated_req_name = "REQ-DUPLICATE-001"

    req = test_utils.build_default_requirement(id=duplicated_req_name)

    parsed_data = test_utils.build_default_parsed_data(reqs = (req, req), occs = ())

    results_list = []
    results_list.extend(rules.rule_req_must_be_unique(parsed_data))

    expected_message = f"REQ ID: {duplicated_req_name} is duplicated in 2 files." 

    assert results_list == [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                         rule_code=RuleVerdict.REQ_MUST_BE_UNIQUE,
                                                                         req_id=duplicated_req_name,
                                                                         message=expected_message,
                                                                         line=0)
                           ]


@pytest.mark.parametrize("i", range(2, 10), ids= lambda n: f"{n}-duplicates")
def test_rule_req_must_be_unique_X_duplicates(i):


    duplicated_req_name = "REQ-DUPLICATE-001"

    common_req = test_utils.build_default_requirement(id=duplicated_req_name)
    # Change the file locations so it is more realistic

    # dataclass.replace() leaves the original untouched, and returns a COPY
    reqs = tuple(dataclasses.replace(common_req, path=f"loc{j}/{duplicated_req_name}.md") for j in range(i))

    parsed_data = test_utils.build_default_parsed_data(reqs = reqs, occs = ())

    results_list = []
    results_list.extend(rules.rule_req_must_be_unique(parsed_data))

    expected_message = f"REQ ID: {duplicated_req_name} is duplicated in {i} files." 

    assert results_list == [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                        rule_code=RuleVerdict.REQ_MUST_BE_UNIQUE,
                                                                        req_id=duplicated_req_name,
                                                                        message=expected_message,
                                                                        line=0)
                          ]

def test_rule_req_must_be_unique_returns_null_if_0_reqs():

    # Empty
    parsed_data = test_utils.build_default_parsed_data()

    results_list = []
    results_list.extend(rules.rule_req_must_be_unique(parsed_data))

    assert results_list == []


def test_rule_req_must_be_unique_returns_null_if_1_req():

    req = test_utils.build_default_requirement()

    # Only 1 requirement
    parsed_data = test_utils.build_default_parsed_data(reqs=(req,), occs = ())

    results_list = []
    results_list.extend(rules.rule_req_must_be_unique(parsed_data))

    assert results_list == []
