
import pytest
import dataclasses

import test_utils

import definitions
from definitions import SeverityLevel, RuleVerdict, OccurrenceType
import rules




def test_rule_no_orphan_tags_no_data_no_problem():

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=())

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    assert results == []


def test_rule_no_orphan_tags_req_and_tag_exist():

    req = test_utils.build_default_requirement()
    occ = test_utils.build_default_occurrence()

    parsed_data = test_utils.build_default_parsed_data(reqs=(req,), occs=(occ,))

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    assert results == []


def test_rule_no_orphan_tags_single_case():

    occ = test_utils.build_default_occurrence()

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(occ,))

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    expected_message = f"Occ Tag has not corresponding requirement id: {occ.req_id}"
    assert results == [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                    rule_code=RuleVerdict.ORPHANED_TAG,
                                                                    message=expected_message,
                                                                    file=occ.file)]


@pytest.mark.parametrize("i", range(1, 10), ids= lambda n: f"{n}-duplicates")
def test_rule_no_orphan_tags_N_tags_gives_N_orhpan_results(i):

    common_occ = test_utils.build_default_occurrence()

    # Change the file locations/line number so it is more realistic
    # dataclass.replace() leaves the original untouched, and returns a COPY
    occs = tuple(dataclasses.replace(common_occ, file=f"loc{j}/file.rs", line=j) for j in range(i))

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=occs)

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    expected_message=f"Occ Tag has not corresponding requirement id: {common_occ.req_id}"
    common_traceability_result = test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                              rule_code=RuleVerdict.ORPHANED_TAG,
                                                                              message=expected_message,
                                                                              file=common_occ.file)

    expected_results = list(dataclasses.replace(common_traceability_result,
                                                file=f"loc{j}/file.rs", 
                                                line=j
                                                ) for j in range(i))
    test_utils.assert_list_is_the_same(results, expected_results)



def test_rule_no_orphan_tags_different_types():

    occ_impl = test_utils.build_default_occurrence(kind=OccurrenceType.IMPL, file = "impl/main.rs")
    occ_ver = test_utils.build_default_occurrence(kind=OccurrenceType.VER,   file = "ver/main.rs")

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(occ_impl, occ_ver))

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    expected_message = f"Occ Tag has not corresponding requirement id: {occ_impl.req_id}"

    expected_results = [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                     rule_code=RuleVerdict.ORPHANED_TAG,
                                                                     message=expected_message,
                                                                     file=occ_impl.file),
                        test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                     rule_code=RuleVerdict.ORPHANED_TAG,
                                                                     message=expected_message,
                                                                     file=occ_ver.file)
                       ]

    test_utils.assert_list_is_the_same(results, expected_results)


def test_rule_no_orphan_two_orphans_with_diff_req_ids():

    occ_req_id_1 = test_utils.build_default_occurrence(req_id="REQ-TEST-001", file = "req1/main.rs")
    occ_req_id_2 = test_utils.build_default_occurrence(req_id="REQ-TEST-002", file = "req2/main.rs")

    parsed_data = test_utils.build_default_parsed_data(reqs=(), occs=(occ_req_id_1, occ_req_id_2))

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    expected_message_req_1 = f"Occ Tag has not corresponding requirement id: {occ_req_id_1.req_id}"
    expected_message_req_2 = f"Occ Tag has not corresponding requirement id: {occ_req_id_2.req_id}"

    expected_results = [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                     rule_code=RuleVerdict.ORPHANED_TAG,
                                                                     req_id="REQ-TEST-001", 
                                                                     message=expected_message_req_1,
                                                                     file=occ_req_id_1.file),
                        test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                     rule_code=RuleVerdict.ORPHANED_TAG,
                                                                     req_id="REQ-TEST-002", 
                                                                     message=expected_message_req_2,
                                                                     file=occ_req_id_2.file)
                       ]

    test_utils.assert_list_is_the_same(results, expected_results)


def test_rule_no_orphan_one_orphan_with_two_tags():

    req_id_1 = test_utils.build_default_requirement(id="REQ-TEST-001")
    occ_req_id_1 = test_utils.build_default_occurrence(req_id="REQ-TEST-001", file = "req1/main.rs")
    occ_req_id_2 = test_utils.build_default_occurrence(req_id="REQ-TEST-002", file = "req2/main.rs")

    parsed_data = test_utils.build_default_parsed_data(reqs=(req_id_1,), occs=(occ_req_id_1, occ_req_id_2))

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    expected_message_req_1 = f"Occ Tag has not corresponding requirement id: {occ_req_id_1.req_id}"
    expected_message_req_2 = f"Occ Tag has not corresponding requirement id: {occ_req_id_2.req_id}"

    expected_results = [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                     rule_code=RuleVerdict.ORPHANED_TAG,
                                                                     req_id="REQ-TEST-002", 
                                                                     message=expected_message_req_2,
                                                                     file=occ_req_id_2.file)
                       ]

    test_utils.assert_list_is_the_same(results, expected_results)

def test_rule_no_orphan_with_similar_req_id():

    # Note the similar ID's
    req_id_1 = test_utils.build_default_requirement(id="REQ-TEST-001")
    occ_req_id_11 = test_utils.build_default_occurrence(req_id="REQ-TEST-0011")

    parsed_data = test_utils.build_default_parsed_data(reqs=(req_id_1,), occs=(occ_req_id_11, ))

    results = []
    results.extend(rules.rule_no_orphan_tags(parsed_data))

    expected_message = f"Occ Tag has not corresponding requirement id: {occ_req_id_11.req_id}"

    expected_results = [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                     rule_code=RuleVerdict.ORPHANED_TAG,
                                                                     req_id="REQ-TEST-0011", 
                                                                     message=expected_message,
                                                                     file=occ_req_id_11.file)
                       ]

    test_utils.assert_list_is_the_same(results, expected_results)
