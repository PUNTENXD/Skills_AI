---
name: harvard-academic-writer
description: >-
  Create or revise makalah, jurnal, academic research papers and technical reports in Indonesian or English with Harvard author-date citations and evidence-backed templates. Use for writing, not citation-only audit.
metadata:
  version: "1.1.0"
---

# Harvard Academic Writer

## Rules
Harvard is an author-date referencing family, not a universal layout. Use institutional/journal template first for layout and the specified Harvard variant for citations. If absent, use Cite Them Right Harvard-inspired defaults in `references/harvard-guide.md`; explicitly label the default. Never invent studies, DOI, data, experiment results, author, institution, pages or access date. Use placeholders in DRAFT only. Language default Indonesian; follow assignment/rubric and preserve original source meaning.

## Workflow
1. Identify genre (makalah, empirical/review journal article, technical/academic report), topic, audience, length, language, institution, rubric, supplied materials and required output. Use known information first. Missing noncritical details -> labeled placeholders; missing data -> write a proposal or draft with gaps, not fictitious results.
2. Choose appropriate asset: `assets/makalah.md`, `assets/journal.md`, `assets/report.md`; matching DOCX templates if available. If files unavailable, use structures below. A journal's author instructions override generic structure; if it requires a non-Harvard citation style, flag conflict rather than mix silently.
3. Build an evidence ledger: claim, source author/year, title, publisher/journal, DOI or URL, page/section, verification status, relevance and limitation. Prefer primary scholarly or official sources; search if available and allowed. Verify metadata and content separately; an abstract cannot substantiate details absent from it. If browsing unavailable, use supplied sources and explicitly flag gaps. For broad review define search scope and inclusion criteria; never claim systematic review without documented method.
4. Outline and draft: thesis or question, evidence-linked arguments, synthesis and limitations. Distinguish source claim from your interpretation. Cite each nontrivial borrowed factual claim near its text. Quote sparingly, use exact locator, paraphrase independently. Do not pad word count with repetition. Do not present fabricated methods/results as performed.
5. Apply Harvard variant consistently: author-date in text, locator for direct quote, distinguish same author/year with a/b, reference list alphabetic and matching cited works. See guide. Run `harvard-citation-auditor` if available; otherwise check crosswalk manually.
6. Format output: follow template; fallback A4, Times New Roman 12 pt, body 1.5 spacing, 2.54 cm margins; reference list hanging indent, heading hierarchy, captions, numbered pages as appropriate. These are house defaults, not Harvard mandates. Preserve institutional identity only if supplied. Tables/figures must have units, source, and meaningful captions. Build editable DOCX and PDF only if requested and tools actually support; do not claim files created unless verified. Update TOC/page fields if available; render and inspect every exported page before delivery; if impossible, report layout not verified.
7. Final gate: check structure, language, citation-reference mapping, metadata/source validity, evidence support, originality, placeholder removal, document layout, and limitations. Draft can contain clearly tagged missing evidence; submission-ready status only when all critical gaps resolved and verified. Follow applicable institutional AI disclosure policies; do not promise plagiarism scores or journal acceptance.

## Genre fallback
- Makalah: cover; kata pengantar and daftar isi if required; BAB I Pendahuluan (latar belakang, rumusan masalah, tujuan); BAB II Pembahasan; BAB III Penutup (kesimpulan, saran if relevant); daftar pustaka.
- Jurnal empiris: title, author/affiliation, abstract, keywords, introduction, methods, results, discussion, conclusion, disclosures, references. Review article: transparent search approach and thematic synthesis; no invented experiment.
- Laporan: title, executive summary/abstract, background/objective/scope, method, findings, analysis, conclusions, recommendations, references, appendices.

## Deliverable
Document plus concise verification note: chosen variant/template, sources verified/unverified, unresolved evidence, output formats created, layout checks and readiness (DRAFT / REVIEW / READY FOR USER REVIEW). Never confuse ready for review with accepted publication.

## Evidence and output integrity
For each material claim, record exact evidence scope (full text, relevant excerpt, abstract only, metadata only, or unavailable), access date if actually accessed, and source version. Check publisher corrections/retractions for central references when tools permit; do not imply absence of a record guarantees validity. A real DOI does not prove a claim. Flag unsupported numbers and causal conclusions, and never generate synthetic results as empirical evidence. For literature review describe search, inclusion/exclusion and limitations; do not imply exhaustive or systematic coverage unless documented. Check any DOI and author/year against publisher/registry and reconcile references after edits. Word templates are distributed separately in the repository's templates folder; use only if actually accessible, otherwise use included Markdown or institutional template. Do not treat a draft layout as a final university/publisher template. If export, source verification or rendering is unavailable, explicitly label that step NOT VERIFIED and keep the deliverable at DRAFT/REVIEW.
