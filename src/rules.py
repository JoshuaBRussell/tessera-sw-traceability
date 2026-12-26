#!/usr/bin/env python3

from collections import Counter

import definitions
from definitions import ReqStatus, OccurrenceType, Requirement, Occurrence, ParsedData, SeverityLevel, TraceabilityResult, RuleVerdict





def compare_claim_and_evidence(req_claim: ReqStatus, evidence_level: EvidenceLevel) -> RuleVerdict:

    if req_claim == ReqStatus.DRAFT:
        return RuleVerdict.NOT_APPLICABLE

    if definitions.RANK[req_claim] > definitions.RANK[evidence_level]:
        return RuleVerdict.CLAIM_EXCEEDS_EVIDENCE

    elif definitions.RANK[req_claim] <  definitions.RANK[evidence_level]:
        return RuleVerdict.CLAIM_BEHIND_EVIDENCE

    elif definitions.RANK[req_claim] ==  definitions.RANK[evidence_level]:
        return RuleVerdict.CLAIM_MATCHES_EVIDENCE






def rule_req_must_be_unique(parsed_data: ParsedData):

    id_counts = Counter(req.id for req in parsed_data.reqs)

    for req_id, count in id_counts.items():
        print(f"{req_id}: {count}")
        if count > 1:
            #TODO: Show ALL locations with the same REQ ID
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     RuleVerdict.REQ_MUST_BE_UNIQUE,
                                     req_id,
                                     f"REQ ID: {req_id} is duplicated in {count} files.",
                                     "",
                                     0)


def rule_valid_status(parsed_data: ParsedData):
    print("TODO")

def rule_no_orphan_tags(parsed_data: ParsedData):
    print("TODO")

def rule_no_tags_for_draft_req(parsed_data: ParsedData):
    print("TODO")

def rule_no_tags_for_draft_req(parsed_data: ParsedData):
    print("TODO")

def rule_claims_match_evidence(parsed_data: ParsedData):

    for r in parsed_data.reqs:

        if r.status == ReqStatus.DRAFT or r.status not in definitions.RANK:
            continue

        ev = definitions.build_evidence(parsed_data, r.id)

        issue = compare_claim_and_evidence(r.status, ev)

        if issue == RuleVerdict.CLAIM_EXCEEDS_EVIDENCE:
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     RuleVerdict.CLAIMS_EXCEED_EVIDENCE,
                                     r.id,
                                     f"Claim: {r.status}, Comment Tags Support only: {ev}",
                                     r.path,
                                     0)

        elif issue == RuleVerdict.CLAIM_BEHIND_EVIDENCE:
            yield TraceabilityResult(SeverityLevel.WARNING,
                                     RuleVerdict.CLAIM_BEHIND_EVIDENCE,
                                     r.id,
                                     f"Claim: {r.status}, Comment Tags Support: {ev}",
                                     r.path,
                                     0)

 
def rule_ver_without_impl(parsed_data: ParsedData):
    print("TODO")


