#!/usr/bin/env python3

from dataclasses import dataclass
from enum import StrEnum

class ReqStatus(StrEnum):
    DRAFT = "Draft"
    APPROVED = "Approved"
    IMPL = "IMPL"
    VER = "VER"
    UNKNOWN = "Unknown"

class OccurrenceType(StrEnum):
    IMPL = "IMPL"
    VER  = "VER"
    NONE = "NONE"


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
    level: ReqStatus
    impl: tuple[Occurrence, ...]
    ver: tuple[Occurrence, ...]


class SeverityLevel(StrEnum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"

@dataclass(frozen=True)
class TraceabilityResult:
    severity: SeverityLevel
    rule_name: str
    req_id: str
    message: str
    file: str
    line: int


EVIDENCE_REQUIRES = {

    ReqStatus.IMPL: {ReqStatus.IMPL},
    ReqStatus.VER: {ReqStatus.IMPL, ReqStatus.VER},

}

RANK = {status: i for i, status in enumerate(ReqStatus)}

#TODO: Consider having req_id be a type
def build_evidence(parsed_data: ParsedData, req_id: str) -> Evidence:

    occurence_kinds = {occ.kind for occ in parsed_data.occ if occ.req_id == req_id}
    
    curr_best = ReqStatus.UNKNOWN

    for ev_level, ev_tags in EVIDENCE_REQUIRES.items():
        if ev_tags <= occurence_kinds:
            curr_best = ev_level

    return curr_best
