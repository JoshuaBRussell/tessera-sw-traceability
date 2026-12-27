

import definitions
from definitions import Requirement, ReqStatus, Occurrence, OccurrenceType, ParsedData, TraceabilityResult, SeverityLevel, RuleVerdict, CandidateOccurrence 
    

def build_default_requirement(id = "REQ-TEST-001", status=ReqStatus.APPROVED, raw_status_str=None, path=""):

    return Requirement(id             = id,
                       status         = status,
                       raw_status_str = raw_status_str,
                       path           = path)


def build_default_occurrence(kind = OccurrenceType.IMPL, req_id = "REQ-TEST-001", file = "src/main.rs", line = 1):

    return Occurrence(kind  = kind,
                     req_id = req_id,
                     file   = file,
                     line   = line)

def build_default_candidate_occurrence(value = "impl req-test-001", file = "src/main.rs", line = 1):

    return CandidateOccurrence(value = value,
                               file = file,
                               line = line)

# Small now -  but if parsed data grows to take more parameters, this
# could be useful
def build_default_parsed_data(reqs = (), occs = (), candidate_occs = ()):

    return ParsedData(reqs, occs, candidate_occs)

def build_default_traceability_result(severity  = SeverityLevel.INFO,
                                      rule_code = RuleVerdict.NONE,
                                      req_id = "REQ-TEST-001",
                                      message = "",
                                      file = "",
                                      line = 1):


    return TraceabilityResult(severity  = severity,
                              rule_code = rule_code,
                              req_id    = req_id,
                              message   = message,
                              file      = file,
                              line      = line)


def assert_list_is_the_same(actual, expected):
    assert sorted(actual, key=repr) == sorted(expected, key=repr)
