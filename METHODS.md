# Methods and coding guide

December 20, 2026. This is an exploratory comparison, not a registered systematic review. The working set was identified through public searches for human trafficking, trafficking in persons, datasets, case law, administrative statistics and anti-trafficking policy, followed by checks of provider pages, codebooks, repositories and relevant publications. Search hit counts were not retained. IDs remain stable when a resource is removed. The selection criteria were developed during exploration.

## Layer 1

Require a trafficking-specific measure, collection or named referral mechanism covering trafficking (C.1 is a broader comparator). Require an identifiable producer, a public route, documentation sufficient to identify the unit and selection process, at least one inspectable file, table, index entry or report, and at least one identifiable research task. Only examine legally accessible material. An unclear right to redistribute excludes redistribution. Complex applications, unresolved data structure and unavailable examples are grounds to hold or exclude. No minimum size or category quota.

AC1 denotes a retrieved file or API response for the defined object, including a single fixed PDF. AC2 denotes a publicly inspectable series, database or table assessed through examples. AC3 denotes routine signed-in retrieval. D.4 was retrieved with a routine account (AC3). E.4 required no account. Public display does not imply bulk access, training permission or unrestricted reuse. Access is route-specific. D.2 covers the case index only. E.1 uses a public country mirror. E.3 uses individual country reports. Council of Europe landing routes and the US archive can vary by client. Check sample links.

Coding in assessment.csv is a proposed task screen, not measured performance. Direct indicates necessary fields or text visible. Needs work means a defined extra step (aggregation, harmonization, linkage, annotation or record retrieval) is needed. Absent means the object alone lacks the required input. Tabular means individual or relationship attributes in columns. Series means repeated comparable periods within an indicator, subject to reporting breaks. Text means substantive narrative available to inspect. Policy means an explicit policy assessment, with administrative or judicial evidence serving only as contextual input. These codes are single-review judgments pending author review. Do not sum them.

## Layer 2

- A.1–A.3 count data rows and supplied fields excluding headers and A.2's terms column. Registration blank is an empty field, including for A.3's grouped registration periods. It does not diagnose why a value is absent.
- B.1–B.3 count distinct Country strings and series in the 2014–2023 export. Blank and literal <5 counts use all ten year columns. Zero stays numeric. Rows overlap and are not mutually exclusive. Do not treat structural blanks as reporting failures.
- B.4–B.5 count non-null JSON-stat entries and dimension labels, including aggregates, overlapping rates and counts. No deduplicated person totals.
- C.1 uses only Referrals - Pivot 1 Grouped Tab for 2025 Q4–2026 Q3. Sum NRM Referrals once. C.2 selects the exact Canadian 1525 violation and counts measure rows, populated VALUE entries and distinct reference years with populated values, including zeros. This does not measure legal comparability or IRPA cases.
- D.3 counts PDF pages with any extracted non-whitespace text. E.2 counts unique code-year pairs and numeric overall scores. Blank totals are never assigned zero.
- C.3 checks a hotline situation against contacts and persons (2025). D.1 checks a single SHERLOC case for narrative content. D.2 checks the public domestic judgment index (North Macedonia, adoption 22 March 2023), not full text. E.1 checks Italy 2024 via ecoi.net. E.3 checks Ireland's third-round report. These are presence checks, not representative samples.

The two programs agreed on 40 values on the original inputs. They use separate counting logic but share sources, definitions and some libraries. Neither is an independent human replication. No inference about national prevalence, true negatives or operational prediction follows from these checks. AI assistance included discovery, preliminary coding, software construction and documentation. Author verification remains pending.

## Version 0.3 task rules and sensitivity checks

Rate only the inspected object. Direct (Direct) allows selection of existing measures and ordinary filtering. Conditional (Needs work) applies when aggregation of dated records, coding of described attributes or retrieval via a specific index could supply the input. Absent (Absent) means the task would require new evidence or editions beyond the object. Series requires at least two ordered periods for the measure. For a single summary, narrative or evaluation round, dates mentioned in passing do not qualify. Only explicit institutional evaluations or coded policy measures qualify for policy. A court's ruling on one case is outside that definition. Text means passages for retrieval, without implying annotation or a benchmark. The check field names one necessary decision per source.

Run sensitivity.py on the same cache. The two A.1 flags are read literally, with no imputation. Only means only among these two fields. Both blank can include other exploitation indicators. For B.1–B.3 the denominator for zero and bounded shares is all nonempty annual cells, including overlapping categories. The CSV and pandas paths check counts before writing results/sensitivity.csv. These checks are separate from the 40 base values.

## Additional profiles, version 0.3.0

D.4 and E.4 were manually retrieved. See results/additional_hashes.csv for exact filenames and input hashes. D.4 uses the three CSVs from Mendeley v1. Both data tables use semicolons, while the dictionary uses commas. Match the evaluation table on File Name using a one-to-one join. Count the literal FALSE flag for the reasoning section separately from blank text. The flag does not diagnose the cause or quantify extraction accuracy. No judgment PDFs were inspected. The consolidated defendant field requires separation and coding before profile analysis. Year labels alone do not supply a repeated substantive measure.

E.4 uses the two Stata downloads from Harvard Dataverse v1. Compare every decoded value in file order without categorical conversion. Count unique ccode and year keys. Coverage requires all eleven observed TIP report years, irrespective of item-level missingness. Neither the title span nor country name strings define this denominator.

C.4 is a screened source outside the 19. A catalog and codebook alone do not meet the content check. No microdata were downloaded. Do not commit any third-party source files.
