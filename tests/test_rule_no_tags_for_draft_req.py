import pytest

import test_utils

import definitions
from definitions import ReqStatus, SeverityLevel, RuleVerdict
import rules


@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_req_no_data_no_problem():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_req_only_draft_req_exist():
    pass



def test_rule_no_tags_for_draft_req_basic_example():

    req = test_utils.build_default_requirement(status=ReqStatus.DRAFT)
    occ = test_utils.build_default_occurrence()

    parsed_data = test_utils.build_default_parsed_data(reqs=(req,), occs=(occ,))

    results = []
    results.extend(rules.rule_no_tags_for_draft_req(parsed_data))

    expected_message = f"Occ Tag cannot exist for requirement ({occ.req_id}) in DRAFT status."
    assert results == [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                    rule_code=RuleVerdict.TAG_FOR_DRAFT_REQ,
                                                                    message=expected_message,
                                                                    file=occ.file)]
@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_impl_tag():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_ver_tag():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_with_N_tags():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_only_drafts():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_mixed_req_status():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_two_tags_with_draft_req():
    pass

@pytest.mark.skip(reason="UNIMPLEMENTED TEST STUB")
def test_rule_no_tags_for_draft_two_tags_with_draft_req():
    pass
