# Google Fonts preflight — 24 December 2026

Fontspector 1.8.0, googlefonts profile: 226 PASS, 45 WARN, 34 FAIL, 10 INFO, 92 SKIP, 0 FATAL, 0 ERROR (364 test results across two variable files). The previous preflight had 66 FAIL. All remaining failure categories are Unicode case-pair completeness and shaping for some partially covered language sets; see Fontspector.md. The entire GF Latin Core glyphset (319/319) and Ukrainian alphabet (66/66) are covered in both TTFs. The existing 1,060 encoded characters remain present.

Technical work completed: embedding permission metadata, standardized fvar/STAT named instances, typographic/hhea metrics, italic angle, nested and transformed composite handling, gasp table, and license/author metadata. The actual variable weight interpolation is generated from the original masters. The current build is intended for open-source development/testing, not claimed as already approved by Google Fonts.

## Remaining work

- Add or review missing case counterparts for the extended Latin/IPA and Greek characters flagged under `case_mapping` (16 unique source codepoints). Do not remove existing encoded characters to silence this check.
- Review missing combining marks and superscript characters in partially covered orthographies (`googlefonts/glyphsets/shape_languages`).
- Review warning-level interpolation, outline, mark, and metadata findings with the designer.
- Verify canonical repository URL in the copyright data; complete Google's contributor agreement and submit the new-font issue without claiming checks that have not passed.
