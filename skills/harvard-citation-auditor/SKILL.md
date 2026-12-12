---
name: harvard-citation-auditor
description: >-
  Audit Harvard author-date references, quotations, DOI, metadata and claim-evidence alignment; cek sitasi, daftar pustaka dan sumber makalah/jurnal. Use for citation verification, not drafting a full document.
metadata:
  version: "1.1.0"
---

# Harvard Citation Auditor

## Workflow
1. Establish required Harvard variant, document version, source list and available research tools. If absent use declared Cite Them Right-inspired author-date variant; institutional guide wins. Review existing document without changing meaning or citation style silently.
2. Extract narrative and parenthetical citations including organizations, multiple works, no date, et al., a/b suffix, quotation/page. Extract reference entries and canonicalize author/year/suffix for comparison only; preserve display spelling. Read adjacent claim and any table/figure source. Automated matching is a hint, not proof.
3. Build crosswalk: citation key -> matching entry -> source -> claim(s). Flag orphan citations, uncited entries, duplicates, ambiguous keys, year/suffix mismatches, and inconsistent author formatting. Separate bibliography if required by rubric.
4. Verify high-risk/central claims first, then remaining references as scope allows. Check actual publisher/DOI or official source; confirm metadata and whether the consulted content supports the claim, quote and locator. Do not substitute search snippet for full text evidence. For paywall/blocked source label METADATA VERIFIED / CONTENT NOT VERIFIED; no claim of full validation. Do not invent missing DOI, pages, date or source. For suspected fabrication mark UNVERIFIED or CONTRADICTED with evidence, not an accusation based only on failed search.
5. Review paraphrase and quote accuracy, overclaiming, limitations, primary/secondary sourcing and research integrity. No invented data. Do not claim plagiarism scan unless a real service was used. Correct formatting using chosen guide, preserve source meaning and mark unresolved evidence with draft placeholders.
6. Return corrected references/citations only when supported; distinguish formatting fixes from source replacement. Provide issue severity and verification coverage. For a high-risk unsupported claim recommend revise/remove or obtain evidence.

## Output
Table: ID, location, issue, severity, evidence, correction, verification status. Counts: citation occurrences, unique keys, reference entries, orphan/unused, metadata verified, content verified, unresolved (only if actually counted; otherwise unknown). Final status: PASS WITHIN REVIEWED SCOPE / NEEDS REVISION / INSUFFICIENT EVIDENCE. Use `assets/evidence-ledger.csv` if available; never populate it with invented sources.

Reference guides: https://www.uwe.ac.uk/study/study-support/study-skills/referencing/cite-them-right-harvard and https://library-guides.ucl.ac.uk/harvard/authors .

## Verification policy
Resolve persistent identifier through publisher or registry where available, compare title, authors, year, venue and version, then inspect the relevant content and locator. Check correction/retraction status for material references using publisher/Crossmark when available; mark update status UNKNOWN if not checked. Metadata valid but content absent is not full validation. Abstract evidence can support only claims directly stated there, not methods, numerical details or generalization beyond it. Flag invented page numbers, untraceable secondary citations, inaccessible full text and ambiguous author/year; never replace a source merely because its title sounds similar. Give per-claim verification coverage and distinguish confirmed mismatch from unavailable evidence. If a core claim is unsupported, verdict NEEDS REVISION or INSUFFICIENT EVIDENCE, even if formatting is perfect. Report what was not checked.
