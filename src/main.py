#!/usr/bin/env python3


import pathlib
import re
import frontmatter # For YAML frontmatter

import definitions
from definitions import ReqStatus, OccurrenceType, Requirement, Occurrence, ParsedData, SeverityLevel, TraceabilityResult, RuleVerdict, CandidateOccurrence 
import rules

# For testing - though an option in the future may be nice to have
REL_DOCS_LOC_STR = "./tests/test_docs/docs-01"
REL_REQ_LOC_STR = "./02-requirements" # Expected to be in REL_DOCS_LOC_STR dir
REL_SRC_LOC_STR = "./tests/src"
REL_VERIFCATION_LOC_STR = "./tests/verification_tests"

SRC_TYPE_EXT = ".rs"




def main():

    req_list = []
    occurrence_list = []
    candidate_occurrence_list = []

    print("Starting ...")

    # Find requirements (if any) in docs dir
    # Go through requirements folder

    req_dir = pathlib.Path.cwd() / pathlib.Path(REL_DOCS_LOC_STR) / pathlib.Path(REL_REQ_LOC_STR)

    ## Verify 02-requirements EXISTS
    if not req_dir.exists():
        print("ERROR: Requirements dir must exist!")

    ## Print out REQ-<NAMES>-XXX.md file names
    req_files = list(req_dir.glob("REQ-*-[0-9][0-9][0-9].md"))

    ## Print out requirement names
    for file in req_files:
        req_frontmatter_file = frontmatter.load(file)
        
        #TODO: This should be refactored
        if req_frontmatter_file.metadata["status"] is None:
            req_status = ReqStatus.NONE
            raw_status_str = None 

        elif req_frontmatter_file.metadata["status"] == ReqStatus.DRAFT.value:
            req_status = ReqStatus.DRAFT
            raw_status_str = ReqStatus.DRAFT.value

        elif req_frontmatter_file.metadata["status"] == ReqStatus.APPROVED.value:
            req_status = ReqStatus.APPROVED
            raw_status_str = ReqStatus.APPROVED.value 

        elif req_frontmatter_file.metadata["status"] == ReqStatus.IMPL.value:
            req_status = ReqStatus.IMPL
            raw_status_str = ReqStatus.IMPL.value 

        elif req_frontmatter_file.metadata["status"] == ReqStatus.VER.value:
            req_status = ReqStatus.VER
            raw_status_str = ReqStatus.VER.value 

        else: # It exists, but is a garbage value
            req_status = ReqStatus.NONE
            raw_status_str = req_frontmatter_file.metadata["status"]

        req = Requirement(req_frontmatter_file.metadata["id"],
                          req_status,
                          raw_status_str,
                          str(file.resolve()))

        print(req)
        req_list.append(req)



    # Find locations (if any) in src dir or verification dir
    candidate_occurrence_regex_pattern = re.compile(r"(?i)\b(impl\w*|ver\w*)?\W{0,3}req[-_ ]?[a-z]+[-_ ]?\d+")
    strict_occurrence_regex_pattern = re.compile(r"\b(?P<kind>IMPL|VER)\s+(?P<id>REQ-[A-Z]+-\d{3})\b")

    src_dir = pathlib.Path.cwd() / pathlib.Path(REL_SRC_LOC_STR)

    ## Verify source dir EXISTS
    if not src_dir.exists():
        print("WARNING: Source directory not found.")

    ## Find all SRC_TYPE_EXT files
    src_files = list(src_dir.rglob("*" + SRC_TYPE_EXT))

    
    # The goal isn't to be "smart" about finding patterns
    # If it the strict tag isn't found, let the test show that to the
    # user - rather than making some assumption.
    #
    # Use a filter pattern to help avoid duplicate finds
    # e.g. # IMPL REQ-ABC-0011 passes the candidate regex filter,
    # but not the 2nd (which requires REQ-ABC-001)

    for src_file in src_files:
        with src_file.open("r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                
                # First find candidate TAGS
                # Sieve through them to find actual tags

                # finditer() allows for using the match["kind"]/match["id"]
                # which findall() does not
                candidate_matches = [candidate_match for candidate_match in candidate_occurrence_regex_pattern.finditer(line)]

                strict_matches = []

                for candidate_match in candidate_matches:

                    strict_match = strict_occurrence_regex_pattern.search(candidate_match.group(0))
                    if strict_match:
                        strict_matches.append(strict_match)

                    else:
                        candidate_occurrence = CandidateOccurrence(value = candidate_match.group(0),
                                                                  file=str(src_file.resolve()),
                                                                  line=line_num)
                        print("CANDIDATE: ", candidate_occurrence)
                        candidate_occurrence_list.append(candidate_occurrence)

                for strict_match in strict_matches:
                    occ_type = OccurrenceType.NONE
                    if "IMPL" in strict_match["kind"]:
                        occ_type = OccurrenceType.IMPL
                    if "VER" in strict_match["kind"]:
                        occ_type = OccurrenceType.VER

                    occ = Occurrence(occ_type,
                                     strict_match["id"],
                                     str(src_file.resolve()),
                                     line_num)

                    print(occ)

                    occurrence_list.append(occ)


    # ---- Data Derivations ---- #
    # Create any derived data
    parsed_data = ParsedData(tuple(req_list), tuple(occurrence_list), tuple(candidate_occurrence_list))




    # ---- Rules ---- #

    RULES_FUNC_LIST = [rules.rule_req_must_be_unique,
                       rules.rule_must_have_valid_status,
                       rules.rule_claims_match_evidence]

    results = []

    for rule in RULES_FUNC_LIST:
        results.extend(rule(parsed_data))

    for result in results:
        print(result)



if __name__ == "__main__":
    main()
