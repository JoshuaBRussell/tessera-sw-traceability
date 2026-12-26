
import pytest

import definitions
from definitions import ReqStatus, EvidenceLevel, RuleVerdict
import rules

# (Claim, Evidence Level, Result)
CASES = [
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

