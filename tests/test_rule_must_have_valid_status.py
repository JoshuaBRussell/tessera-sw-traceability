
import test_utils

import definitions
from definitions import ReqStatus, TraceabilityResult, SeverityLevel, RuleVerdict
import rules



def test_must_report_invalid_status():

    INVALID_STATUS_STR = "DUD"

    req = test_utils.build_default_requirement(status=ReqStatus.NONE, raw_status_str=INVALID_STATUS_STR)

    parsed_data = test_utils.build_default_parsed_data(reqs = (req,), occs = ())

    results_list = []
    results_list.extend(rules.rule_must_have_valid_status(parsed_data))
    
    valid_status_options = definitions.get_valid_req_status_options()
    expected_message = f"REQ ID - {req.id}: {INVALID_STATUS_STR} is not one of: {valid_status_options}"

    assert results_list == [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                         rule_code=RuleVerdict.INVALID_STATUS,
                                                                         message=expected_message,
                                                                         line=0)
                           ]


def test_must_report_missing_status():

    req = test_utils.build_default_requirement(status=ReqStatus.NONE, raw_status_str=None)

    parsed_data = test_utils.build_default_parsed_data(reqs = (req,), occs = ())

    results_list = []
    results_list.extend(rules.rule_must_have_valid_status(parsed_data))
    
    expected_message = f"REQ ID - {req.id}: EMPTY_STATUS" 

    assert results_list == [test_utils.build_default_traceability_result(severity=SeverityLevel.ERROR,
                                                                         rule_code=RuleVerdict.EMPTY_STATUS,
                                                                         message=expected_message,
                                                                         line=0)
                           ]
