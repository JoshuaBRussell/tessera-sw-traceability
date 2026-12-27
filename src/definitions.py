#!/usr/bin/env python3

from dataclasses import dataclass
from enum import StrEnum
from enum import Enum

class ReqStatus(StrEnum):
    NONE     = "NONE"
    DRAFT    = "DRAFT"
    APPROVED = "APPROVED"
    IMPL     = "IMPL"
    VER      = "VER"

class EvidenceLevel(StrEnum):
    NONE = "NONE"
    IMPL = "IMPL"
    VER  = "VER"

#TODO: Change Occurrence name to "Tag" or something similar
class OccurrenceType(StrEnum):
    NONE = "NONE" 
    IMPL = "IMPL"
    VER  = "VER"

@dataclass(frozen=True)
class Requirement:
    id: str
    status: ReqStatus   # ReqStatus.NONE if missing/unparsable
    raw_status_str: str # Stored so it easy to debug if invalid
    path: str


@dataclass(frozen=True)
class CandidateOccurrence:
    value: str
    file: str
    line: int

@dataclass(frozen=True)
class Occurrence:
    kind: OccurrenceType
    req_id: str
    file: str
    line: int

@dataclass(frozen=True)
class ParsedData:
    reqs: tuple[Requirement, ...]
    occ: tuple[Occurrence, ...]
    candidate_occ: tuple[CandidateOccurrence, ...]


@dataclass(frozen=True)
class Evidence:
    level: EvidenceLevel
    impl: tuple[Occurrence, ...]
    ver: tuple[Occurrence, ...]


class SeverityLevel(StrEnum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"

# TODO: These were named from the rule predicate
# These should be renamed to better indicate what
# actually went wrong
# TODO: Pair these with descriptive error message strings
# This will also help make it easier to auto print them out
# and ensure the format is the same
class RuleVerdict(Enum):
    REQ_MUST_BE_UNIQUE     = "REQ_MUST_BE_UNIQUE"
    EMPTY_STATUS           = "EMPTY_STATUS"
    INVALID_STATUS         = "INVALID_STATUS"
    ORPHANED_TAG           = "ORPHANED_TAG"
    TAG_FOR_DRAFT_REQ      = "TAG_FOR_DRAFT_REQ"
    CLAIM_EXCEEDS_EVIDENCE = "CLAIM_EXCEEDS_EVIDENCE"
    CLAIM_BEHIND_EVIDENCE  = "CLAIM_BEHIND_EVIDENCE"
    CLAIM_MATCHES_EVIDENCE = "CLAIM_MATCHES_EVIDENCE" #TODO: Not a violation. Change to RuleResult?
    VER_WITHOUT_IMPL       = "VER_WITHOUT_IMPL"
    NOT_APPLICABLE         = "NOT_APPLICABLE"
    CANDIDATE_TAG_FOUND    = "CANDIDATE_TAG_FOUND"
    NONE                   = "NONE"




@dataclass(frozen=True)
class TraceabilityResult:
    severity: SeverityLevel
    rule_code: RuleVerdict 
    req_id: str
    message: str
    file: str
    line: int

# The MIN EvidenceLevel needed for a claim to be valid/true
# The 'None' type indicates that this is Not Applicable to
# the particular rule this is used for
# EvidenceLevel.NONE -> No evidence is required for this
# to be a valid case under the rule this is used for
MIN_EVIDENCE_FOR_REQ_CLAIM = {
    ReqStatus.NONE: None,
    ReqStatus.DRAFT: None,
    ReqStatus.APPROVED: EvidenceLevel.NONE,
    ReqStatus.IMPL: EvidenceLevel.IMPL,
    ReqStatus.VER: EvidenceLevel.VER,
}

# The TAGS needed to be seen for a given EvidenceLevel
OCC_TAG_FOR_EVIDENCE_LEVEL = {

    EvidenceLevel.IMPL: {OccurrenceType.IMPL},
    EvidenceLevel.VER: {OccurrenceType.IMPL, OccurrenceType.VER},

}

RANK = {status: i for i, status in enumerate(EvidenceLevel)}

#TODO: Consider having req_id be a type
def build_evidence(parsed_data: ParsedData, req_id: str) -> Evidence:

    occurence_kinds = {occ.kind for occ in parsed_data.occ if occ.req_id == req_id}

    curr_best = OccurrenceType.NONE

    for evidence_level, evidence_tags in OCC_TAG_FOR_EVIDENCE_LEVEL.items():
        if evidence_tags <= occurence_kinds:
            curr_best = evidence_level

    return curr_best

def get_valid_req_status_options():
    # NONE isn't valid for a user to use
    return [item.value for item in ReqStatus if item is not ReqStatus.NONE] 
