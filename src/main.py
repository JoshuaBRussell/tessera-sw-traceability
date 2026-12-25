#!/usr/bin/env python3


import pathlib
import re
from collections import Counter
import frontmatter # For YAML frontmatter

import definitions
from definitions import ReqStatus, OccurrenceType, Requirement, Occurrence, ParsedData, SeverityLevel, TraceabilityResult

# For testing - though an option in the future may be nice to have
REL_DOCS_LOC_STR = "./tests/test_docs/docs-01"
REL_REQ_LOC_STR = "./02-requirements" # Expected to be in REL_DOCS_LOC_STR dir
REL_SRC_LOC_STR = "./tests/src"
REL_VERIFCATION_LOC_STR = "./tests/verification_tests"

SRC_TYPE_EXT = ".rs"


def rule_req_must_be_unique(parsed_data: ParsedData):

    id_counts = Counter(req.id for req in parsed_data.reqs)

    for req_id, count in id_counts.items():
        print(f"{req_id}: {count}")
        if count > 1:
            #TODO: Show ALL locations with the same REQ ID
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     "req_must_be_unique",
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

        if definitions.RANK[r.status] > definitions.RANK[ev]:
            yield TraceabilityResult(SeverityLevel.ERROR,
                                     "claims_match_evidence",
                                     r.id,
                                     f"Claim: {r.status}, Comment Tags Support only: {ev}",
                                     r.path,
                                     0)

        elif definitions.RANK[r.status] <  definitions.RANK[ev]:
            yield TraceabilityResult(SeverityLevel.WARNING,
                                     "claims_match_evidence",
                                     r.id,
                                     f"Claim: {r.status}, Comment Tags Support: {ev}",
                                     r.path,
                                     0)

 
def rule_ver_without_impl(parsed_data: ParsedData):
    print("TODO")



def main():

    req_list = []
    occurrence_list = []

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
        
        #TODO: Find a cleaner way to handle this
        req_status = ReqStatus.UNKNOWN
        if req_frontmatter_file.metadata["status"] == "approved":
            req_status = ReqStatus.APPROVED

        if req_frontmatter_file.metadata["status"] == "draft":
            req_status = ReqStatus.DRAFT
        
        req = Requirement(req_frontmatter_file.metadata["id"],
                          req_status,
                          str(file.resolve()))

        #print(req)
        req_list.append(req)



    # Find locations (if any) in src dir or verification dir
    occurence_regex_pattern = re.compile(r"\b(?P<kind>IMPL|VER)\s+(?P<id>REQ-[A-Z]+-\d{3})\b")

    src_dir = pathlib.Path.cwd() / pathlib.Path(REL_SRC_LOC_STR)

    ## Verify source dir EXISTS
    if not src_dir.exists():
        print("WARN: Source directory not found.")

    ## Find all SRC_TYPE_EXT files
    src_files = list(src_dir.rglob("*" + SRC_TYPE_EXT))

    for src_file in src_files:
        with src_file.open("r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                # finditer() allows for using the match["kind"]/match["id"]
                # which findall() does not
                for match in occurence_regex_pattern.finditer(line):
                    occ_type = OccurrenceType.NONE
                    if "IMPL" in match["kind"]:
                        occ_type = OccurrenceType.IMPL
                    if "VER" in match["kind"]:
                        occ_type = OccurrenceType.VER
                    
                    occ = Occurrence(occ_type,
                                     match["id"],
                                     str(src_file.resolve()),
                                     line_num)

                    print(occ)

                    occurrence_list.append(occ)


    # ---- Data Derivations ---- #
    # Create any derived data
    parsed_data = ParsedData(tuple(req_list), tuple(occurrence_list))




    # ---- Rules ---- #

    RULES_FUNC_LIST = [rule_req_must_be_unique,
                       rule_claims_match_evidence]

    results = []

    for rule in RULES_FUNC_LIST:
        results.extend(rule(parsed_data))

    for result in results:
        print(result)



if __name__ == "__main__":
    main()
