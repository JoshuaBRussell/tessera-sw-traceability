
import pytest
import itertools

import definitions
from definitions import ReqStatus, EvidenceLevel, RuleVerdict

import rules

# (Claim, Evidence Level, Result)
CASES = [
    # None
    (ReqStatus.NONE, EvidenceLevel.NONE, RuleVerdict.NOT_APPLICABLE),
    (ReqStatus.NONE, EvidenceLevel.IMPL, RuleVerdict.NOT_APPLICABLE),
    (ReqStatus.NONE, EvidenceLevel.VER,  RuleVerdict.NOT_APPLICABLE),

    # DRAFT
    (ReqStatus.DRAFT, EvidenceLevel.NONE, RuleVerdict.NOT_APPLICABLE),
    (ReqStatus.DRAFT, EvidenceLevel.IMPL, RuleVerdict.NOT_APPLICABLE),
    (ReqStatus.DRAFT, EvidenceLevel.VER,  RuleVerdict.NOT_APPLICABLE),

    # APPROVED
    (ReqStatus.APPROVED, EvidenceLevel.NONE, RuleVerdict.CLAIM_MATCHES_EVIDENCE),
    (ReqStatus.APPROVED, EvidenceLevel.IMPL, RuleVerdict.CLAIM_BEHIND_EVIDENCE),
    (ReqStatus.APPROVED, EvidenceLevel.VER,  RuleVerdict.CLAIM_BEHIND_EVIDENCE),

    # IMPL
    (ReqStatus.IMPL, EvidenceLevel.NONE, RuleVerdict.CLAIM_EXCEEDS_EVIDENCE),
    (ReqStatus.IMPL, EvidenceLevel.IMPL, RuleVerdict.CLAIM_MATCHES_EVIDENCE),
    (ReqStatus.IMPL, EvidenceLevel.VER,  RuleVerdict.CLAIM_BEHIND_EVIDENCE),

    # VER
    (ReqStatus.VER, EvidenceLevel.NONE, RuleVerdict.CLAIM_EXCEEDS_EVIDENCE),
    (ReqStatus.VER, EvidenceLevel.IMPL, RuleVerdict.CLAIM_EXCEEDS_EVIDENCE),
    (ReqStatus.VER, EvidenceLevel.VER,  RuleVerdict.CLAIM_MATCHES_EVIDENCE),

]

@pytest.mark.parametrize("req_claim, evidence_level, rule_verdict",
                          CASES,
                          ids=[f"{req_claim}-vs-{evidence_level}" for req_claim, evidence_level, _ in CASES])
def test_compare_claim_and_evidence(req_claim, evidence_level, rule_verdict):
        assert(rules.compare_claim_and_evidence(req_claim, evidence_level) == rule_verdict)

def test_cases_table_covers_every_claim_evidence_pair():
    covered = {(req_claim, evidence_level) for req_claim, evidence_level, _ in CASES}
    expected = set(itertools.product(ReqStatus, EvidenceLevel)) # The cartesion product of all ReqStatus-EvidenceLevel options

    assert not (expected - covered), f"Missing CASES row for: {sorted(expected - covered)}"
    assert not (covered - expected), f"CASES rows exist for impossible pairs: {sorted(covered - expected)}"
