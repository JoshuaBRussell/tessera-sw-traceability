#!/usr/bin/env python3

from collections import Counter

import definitions
from definitions import ReqStatus, OccurrenceType, Requirement, Occurrence, ParsedData, SeverityLevel, TraceabilityResult, RuleVerdict





def compare_claim_and_evidence(req_claim: ReqStATus, evidence_level: EvidenceLevel) -> RuleVerdict:

    min_evidence_for_claim = definitions.MIN_EVIDENCE_FOR_REQ_CLAIM[req_claim]

    if not min_evidence_for_claim:
        return RuleVerdict.NOT_APPLICABLE

    if definitions.RANK[min_evidence_for_claim] > definitions.RANK[evidence_level]:
        return RuleVerdict.CLAIM_EXCEEDS_EVIDENCE

    elif definitions.RANK[min_evidence_for_claim] <  definitions.RANK[evidence_level]:
        return RuleVerdict.CLAIM_BEHIND_EVIDENCE

    elif definitions.RANK[min_evidence_for_claim] ==  definitions.RANK[evidence_level]:
        return RuleVerdict.CLAIM_MATCHES_EVIDENCE


def rule_no_fuzzy_tags(parsed_data: ParsedData):
    
    for candidate_occurrence in parsed_data.candidate_occ:
        yield TraceabilityResult(severity=SeverityLevel.ERROR,
                                 rule_code=RuleVerdict.CANDIDATE_TAG_FOUND,
                                 message = f"Candidate Tag Found: {candidate_occurrence.value}",
                                 req_id = None,
                                 file = candidate_occurrence.file,
                                 line = candidate_occurrence.line)

def rule_all_files_scanned():
    pass

def rule_all_req_docs_parsed():
    pass

def rule_all_req_fields_present():
    pass

def rule_req_id_must_match_filename():
    pass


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


def rule_must_have_valid_status(parsed_data: ParsedData):

    for req in parsed_data.reqs:
        if req.status is ReqStatus.NONE and req.raw_status_str is None:
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     RuleVerdict.EMPTY_STATUS,
                                     req.id,
                                     f"REQ ID - {req.id}: EMPTY_STATUS",
                                     req.path,
                                     0)


        elif req.status is ReqStatus.NONE and req.raw_status_str is not None:

            valid_status_options = definitions.get_valid_req_status_options() 
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     RuleVerdict.INVALID_STATUS,
                                     req.id,
                                     f"REQ ID - {req.id}: {req.raw_status_str} is not one of: {valid_status_options}",
                                     req.path,
                                     0)




def rule_no_orphan_tags(parsed_data: ParsedData):

    req_ids = tuple((req.id for req in parsed_data.reqs))

    for occ in parsed_data.occ:

        if occ.req_id not in req_ids:
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     RuleVerdict.ORPHANED_TAG,
                                     occ.req_id,
                                     f"Occ Tag has not corresponding requirement id: {occ.req_id}",
                                     occ.file,
                                     occ.line)



def rule_no_tags_for_draft_req(parsed_data: ParsedData):

    req_ids = tuple((req.id for req in parsed_data.reqs))

    for occ in parsed_data.occ:

        matching_reqs = [req for req in parsed_data.reqs if req.id == occ.req_id]

        req = matching_reqs[0]
        if req.status is ReqStatus.DRAFT:
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     RuleVerdict.TAG_FOR_DRAFT_REQ,
                                     occ.req_id,
                                     f"Occ Tag cannot exist for requirement ({occ.req_id}) in DRAFT status.",
                                     occ.file,
                                     occ.line)




def rule_ver_without_impl(parsed_data: ParsedData):

    verification_occurences = tuple(occ for occ in parsed_data.occ if occ.kind == OccurrenceType.VER)
    implementation_occurrences = tuple(occ for occ in parsed_data.occ if occ.kind == OccurrenceType.IMPL)

    for ver_occ in verification_occurences:
        matched_req_ids = tuple(impl_occ for impl_occ in implementation_occurrences if impl_occ.req_id == ver_occ.req_id)

        if not matched_req_ids:
            yield TraceabilityResult(SeverityLevel.WARNING,
                                     RuleVerdict.VER_WITHOUT_IMPL,
                                     ver_occ.req_id,
                                     f"Verification Occurrence {ver_occ.req_id} has no associated IMPL tag.",
                                     ver_occ.file,
                                     ver_occ.line)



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

 

