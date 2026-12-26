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

#TODO: Change Occurence name to "Tag" or something similar
class OccurrenceType(StrEnum):
    NONE = "NONE" 
    IMPL = "IMPL"
    VER  = "VER"

@dataclass(frozen=True)
class Requirement:
    id: str
    status: ReqStatus
    path: str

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
class RuleVerdict(Enum):
    REQ_MUST_BE_UNIQUE     = "REQ_MUST_BE_UNIQUE"
    VALID_STATUS           = "VALID_STATUS"
    NO_ORPHAN_TAGS         = "NO_ORPHAN_TAGS"
    NO_TAGS_FOR_DRAFT_REQ  = "NO_TAGS_FOR_DRAFT_REQ"
    CLAIM_EXCEEDS_EVIDENCE = "CLAIM_EXCEEDS_EVIDENCE"
    CLAIM_BEHIND_EVIDENCE  = "CLAIM_BEHIND_EVIDENCE"
    CLAIM_MATCHES_EVIDENCE = "CLAIM_MATCHES_EVIDENCE" #TODO: Not a violation. Change to RuleResult?
    VER_WITHOUT_IMPL       = "VER_WITHOUT_IMPL"
    NOT_APPLICABLE         = "NOT_APPLICABLE"
    NONE                   = "NONE"




@dataclass(frozen=True)
class TraceabilityResult:
    severity: SeverityLevel
    rule_code: RuleVerdict 
    req_id: str
    message: str
    file: str
    line: int


EVIDENCE_REQUIRES = {

    EvidenceLevel.IMPL: {ReqStatus.IMPL},
    EvidenceLevel.VER: {ReqStatus.IMPL, ReqStatus.VER},

}

RANK = {status: i for i, status in enumerate(EvidenceLevel)}

#TODO: Consider having req_id be a type
def build_evidence(parsed_data: ParsedData, req_id: str) -> Evidence:

    occurence_kinds = {occ.kind for occ in parsed_data.occ if occ.req_id == req_id}

    curr_best = ReqStatus.NONE

    for evidence_level, evidence_tags in EVIDENCE_REQUIRES.items():
        if evidence_tags <= occurence_kinds:
            curr_best = evidence_level

    return curr_best
