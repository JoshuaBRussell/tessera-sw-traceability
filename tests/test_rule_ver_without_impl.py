
import pytest
import dataclasses

import test_utils

import definitions
from definitions import ReqStatus, SeverityLevel, RuleVerdict, OccurrenceType
import rules


def test_rule_ver_without_impl_no_req_no_tags_no_problem():

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=())

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    assert results == []

def test_rule_impl_and_ver_exist_gives_no_result():
    
    impl_occ = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL)
    ver_occ = test_utils.build_default_occurrence(kind=OccurrenceType.VER)

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(impl_occ, ver_occ))

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    assert results == []

def test_rule_ver_without_impl_single_case_with_associated_req():

    req = test_utils.build_default_requirement()

    ver_occ = test_utils.build_default_occurrence(kind=OccurrenceType.VER)

    parsed_data = test_utils.build_default_parsed_data(reqs=(req,), occs=(ver_occ,))

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    expected_message = f"Verification Occurrence {ver_occ.req_id} has no associated IMPL tag."
    assert results == [test_utils.build_default_traceability_result(severity=SeverityLevel.WARNING,
                                                                    rule_code=RuleVerdict.VER_WITHOUT_IMPL,
                                                                    message=expected_message,
                                                                    file=ver_occ.file)]

def test_rule_ver_without_impl_single_case_without_associated_req():

    ver_occ = test_utils.build_default_occurrence(kind=OccurrenceType.VER)

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(ver_occ,))

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    expected_message = f"Verification Occurrence {ver_occ.req_id} has no associated IMPL tag."
    assert results == [test_utils.build_default_traceability_result(severity=SeverityLevel.WARNING,
                                                                    rule_code=RuleVerdict.VER_WITHOUT_IMPL,
                                                                    message=expected_message,
                                                                    file=ver_occ.file)]

@pytest.mark.parametrize("i", range(2, 10), ids= lambda n: f"{n}-duplicates")
def test_rule_gives_one_warning_result_per_N_ver_tags(i):

    common_ver_occ = test_utils.build_default_occurrence(kind=OccurrenceType.VER)

    ver_occurrences = tuple(dataclasses.replace(common_ver_occ, file=f"loc{j}/file.rs", line=j) for j in range(i))

    parsed_data = test_utils.build_default_parsed_data(reqs = (), occs = ver_occurrences)

    results_list = []
    results_list.extend(rules.rule_ver_without_impl(parsed_data))

    expected_message = f"Verification Occurrence REQ-TEST-001 has no associated IMPL tag."

    common_traceability_result = test_utils.build_default_traceability_result(severity=SeverityLevel.WARNING,
                                                                     rule_code=RuleVerdict.VER_WITHOUT_IMPL,
                                                                     message=expected_message)

    expected_results = list(dataclasses.replace(common_traceability_result, file=f"loc{j}/file.rs", line=j) for j in range(i))

    test_utils.assert_list_is_the_same(results_list, expected_results)
    

@pytest.mark.parametrize("i", range(2, 10), ids= lambda n: f"{n}-duplicates")
def test_rule_gives_one_impl_tag_addresses_N_ver_tags(i):
    
    impl_occ = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL)

    common_ver_occ = test_utils.build_default_occurrence(kind=OccurrenceType.VER)

    ver_occurrences = tuple(dataclasses.replace(common_ver_occ, file=f"loc{j}/file.rs", line=j) for j in range(i))

    parsed_data = test_utils.build_default_parsed_data(reqs = (), occs = ver_occurrences + (impl_occ,))

    results_list = []
    results_list.extend(rules.rule_ver_without_impl(parsed_data))

    test_utils.assert_list_is_the_same(results_list, [])
 



def test_rule_multiple_impl_tags_for_one_ver():

    impl_occ_1 = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL, file="loc/impl_file_1.rs")
    impl_occ_2 = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL, file="loc/impl_file_2.rs") 

    ver_occ = test_utils.build_default_occurrence(kind=OccurrenceType.VER)

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(impl_occ_1, impl_occ_2, ver_occ))

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    assert results == []

def test_rule_req_exist_but_no_tags_produces_no_result():
    
    req = test_utils.build_default_requirement()
    parsed_data = test_utils.build_default_parsed_data(reqs=(req,), occs=())

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    assert results == []

def test_rule_ver_tag_only_returns_warn_for_itself():

    impl_occ_1 = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL, req_id="REQ-TEST-001")
    ver_occ_1 = test_utils.build_default_occurrence(kind=OccurrenceType.VER, req_id="REQ-TEST-001")

    ver_occ_2 = test_utils.build_default_occurrence(kind=OccurrenceType.VER, req_id="REQ-TEST-002")

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(impl_occ_1, ver_occ_1, ver_occ_2))

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    expected_message = f"Verification Occurrence {ver_occ_2.req_id} has no associated IMPL tag."
    assert results == [test_utils.build_default_traceability_result(severity=SeverityLevel.WARNING,
                                                                    rule_code=RuleVerdict.VER_WITHOUT_IMPL,
                                                                    req_id=ver_occ_2.req_id,
                                                                    message=expected_message,
                                                                    file=ver_occ_2.file)]



def test_rule_req1_has_impl_tag_only_req_2_has_ver_only():

    impl_occ_1 = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL, req_id="REQ-TEST-001")

    ver_occ_2 = test_utils.build_default_occurrence(kind=OccurrenceType.VER, req_id="REQ-TEST-002")

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(impl_occ_1, ver_occ_2))

    results = []
    results.extend(rules.rule_ver_without_impl(parsed_data))

    expected_message = f"Verification Occurrence {ver_occ_2.req_id} has no associated IMPL tag."
    assert results == [test_utils.build_default_traceability_result(severity=SeverityLevel.WARNING,
                                                                    rule_code=RuleVerdict.VER_WITHOUT_IMPL,
                                                                    req_id=ver_occ_2.req_id,
                                                                    message=expected_message,
                                                                    file=ver_occ_2.file)]

