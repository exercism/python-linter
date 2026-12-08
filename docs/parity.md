# How closely each check matches Pylint

Each cell gives the number of findings from Pylint 4.1.5 with the analyzer's config. If this linter gives a different set, the cell reads `Pylint / ours (N match)`. An empty cell means neither reports the check in that set.

- Examples: Pylint's `good.py` and `bad.py` documentation examples for the 151 checks (334 files).
- Exemplars: the Python track's example solutions (163 files).
- Golden: real student submissions in `tests/golden/` (2458 files), up to 25 for each check.
- Functional: Pylint's own functional test files (994 files that parse).

"In production" is the number of submissions that got the finding in the month before the linter was written.

125 of the 151 checks give exactly Pylint's findings on all four sets. The counts compare line and symbol. Of the findings that match, all but one also have Pylint's column, end line and end column. `differences.md` explains the rest.

| Check | Id | In production | Examples | Exemplars | Golden | Functional |
|---|---|---|---|---|---|---|
| missing-module-docstring | C0114 | 17484 | 325 | 141 | 1346 | 10 |
| missing-function-docstring | C0116 | 13359 | 22 | 143 | 1881 / 1885 (1881 match) | 1 |
| disallowed-name | C0104 | 8826 | 88 | 67 / 68 (67 match) | 3221 / 3225 (3219 match) | 2145 / 2130 (2128 match) |
| no-else-return | R1705 | 6293 | 2 | 25 | 1071 | 9 |
| simplifiable-if-statement | R1703 | 2240 | 1 |  | 350 | 5 |
| trailing-newlines | C0305 | 1989 | 1 |  | 163 | 1 |
| inconsistent-quotes | W1405 | 1943 | 1 | 16 | 654 | 378 |
| missing-class-docstring | C0115 | 1940 | 15 | 46 | 433 | 3 |
| superfluous-parens | C0325 | 1669 | 2 | 4 | 306 | 25 |
| inconsistent-return-statements | R1710 | 1475 | 3 |  | 223 | 37 |
| unreachable | W0101 | 1231 | 1 |  | 247 | 46 / 45 (45 match) |
| invalid-name | C0103 | 1131 | 38 | 2 | 392 | 101 / 101 (99 match) |
| bad-indentation | W0311 | 1101 | 1 | 2 | 507 | 2 |
| chained-comparison | R1716 | 1074 | 1 |  | 126 | 42 |
| redefined-builtin | W0622 | 1055 | 3 | 8 | 140 / 135 (135 match) | 15 |
| unused-variable | W0612 | 1048 | 5 |  | 233 | 39 |
| use-set-for-membership | R6201 | 959 | 1 |  | 304 | 26 |
| redefined-outer-name | W0621 | 903 | 1 | 2 | 180 | 17 |
| consider-using-in | R1714 | 875 | 1 | 1 | 105 | 14 |
| too-few-public-methods | R0903 | 840 | 41 | 16 | 177 | 20 |
| pointless-string-statement | W0105 | 806 | 1 |  | 223 | 5 |
| singleton-comparison | C0121 | 717 | 1 |  | 519 | 18 |
| consider-using-enumerate | C0200 | 674 | 1 |  | 142 | 5 |
| too-many-branches | R0912 | 556 |  | 3 | 147 | 3 |
| consider-using-any-or-all | C0501 | 375 | 2 | 3 | 56 | 15 |
| unused-import | W0611 | 360 | 24 |  | 132 | 38 |
| eq-without-hash | W1641 | 347 | 1 | 8 | 111 | 8 |
| redefined-loop-name | W2901 | 333 | 1 | 2 | 138 | 24 |
| unused-argument | W0613 | 266 | 23 |  | 243 | 25 / 30 (25 match) |
| no-else-raise | R1720 | 259 | 1 | 12 | 52 | 9 |
| unnecessary-semicolon | W0301 | 228 | 1 |  | 49 | 3 |
| no-self-use | R6301 | 190 | 8 | 4 | 81 | 204 / 205 (204 match) |
| unnecessary-comprehension | R1721 | 175 | 1 |  | 41 | 15 |
| use-dict-literal | R1735 | 172 | 3 | 1 | 46 | 7 |
| simplifiable-if-expression | R1719 | 168 | 2 |  | 58 | 4 |
| function-redefined | E0102 | 150 | 1 |  | 96 | 9 |
| bad-builtin | W0141 | 148 | 1 | 8 | 49 | 28 |
| too-many-boolean-expressions | R0916 | 141 | 1 |  | 49 | 4 |
| no-else-continue | R1724 | 134 | 1 |  | 38 | 7 |
| multiple-statements | C0321 | 134 | 1 |  | 71 | 18 |
| possibly-used-before-assignment | E0606 | 125 | 1 | 3 | 201 | 31 |
| misplaced-comparison-constant | C2201 | 123 | 3 | 1 | 55 | 36 |
| too-many-nested-blocks | R1702 | 119 | 1 |  | 118 | 4 |
| use-list-literal | R1734 | 91 | 1 |  | 80 | 1 |
| unidiomatic-typecheck | C0123 | 90 | 1 |  | 48 | 24 |
| undefined-variable | E0602 | 86 | 9 |  | 113 | 86 / 87 (86 match) |
| no-else-break | R1723 | 83 | 1 |  | 40 | 8 |
| stop-iteration-return | R1708 | 81 | 3 | 1 | 40 | 8 |
| raise-missing-from | W0707 | 80 | 1 |  | 78 | 11 |
| literal-comparison | R0123 | 79 | 1 |  | 57 | 13 |
| protected-access | W0212 | 78 | 1 | 1 | 102 | 40 |
| unnecessary-lambda-assignment | C3001 | 75 | 2 |  | 53 | 18 |
| consider-using-dict-items | C0206 | 75 | 1 |  | 37 | 15 |
| consider-iterating-dictionary | C0201 | 71 | 1 |  | 38 | 33 / 32 (32 match) |
| pointless-statement | W0104 | 65 | 2 |  | 46 | 6 |
| import-outside-toplevel | C0415 | 62 | 1 |  | 56 | 11 |
| f-string-without-interpolation | W1309 | 59 | 1 | 4 | 76 | 4 |
| consider-using-generator | R1728 | 58 | 5 | 2 | 58 | 7 |
| consider-using-f-string | C0209 | 57 | 3 | 3 | 40 | 31 |
| unnecessary-list-index-lookup | R1736 | 57 | 1 | 1 | 34 | 12 |
| empty-docstring | C0112 | 52 | 1 |  | 43 | 5 |
| dangerous-default-value | W0102 | 50 | 1 | 1 | 40 | 43 |
| not-callable | E1102 | 47 | 1 | 2 / 0 (0 match) | 100 / 0 (0 match) | 21 / 15 (15 match) |
| consider-using-max-builtin | R1731 | 44 | 1 |  | 27 | 6 |
| wrong-import-position | C0413 | 43 | 1 |  | 66 | 13 |
| bare-except | W0702 | 31 | 1 |  | 32 | 1 |
| use-implicit-booleaness-not-comparison | C1803 | 25 | 1 |  | 33 | 54 / 51 (51 match) |
| arguments-out-of-order | W1114 | 23 | 1 | 1 | 32 | 4 |
| expression-not-assigned | W0106 | 21 | 3 |  | 53 | 4 |
| undefined-loop-variable | W0631 | 21 | 1 | 1 | 31 | 7 |
| attribute-defined-outside-init | W0201 | 20 | 1 |  | 46 | 15 / 14 (14 match) |
| trailing-comma-tuple | R1707 | 18 | 1 |  | 32 | 20 |
| reimported | W0404 | 18 | 1 |  | 75 | 15 |
| no-self-argument | E0213 | 17 | 1 |  | 29 | 6 |
| redefined-argument-from-local | R1704 | 16 | 1 |  | 26 | 7 |
| anomalous-backslash-in-string | W1401 | 16 | 1 |  | 54 | 15 |
| self-assigning-variable | W0127 | 16 | 1 |  | 41 | 2 |
| unnecessary-negation | C0117 | 15 | 2 |  | 52 / 51 (51 match) | 16 |
| useless-else-on-loop | W0120 | 15 | 1 |  | 30 | 7 |
| consider-using-join | R1713 | 15 | 1 |  | 27 | 20 |
| useless-object-inheritance | R0205 | 14 | 1 |  | 30 | 4 |
| non-ascii-name | C2401 | 14 | 1 |  | 38 | 23 |
| unspecified-encoding | W1514 | 14 | 3 |  | 31 | 50 |
| used-before-assignment | E0601 | 13 | 1 |  | 9 / 6 (6 match) | 129 |
| no-value-for-parameter | E1120 | 13 | 1 |  | 36 | 60 / 47 (47 match) |
| redundant-u-string-prefix | W1406 | 13 | 1 |  | 45 | 7 |
| unbalanced-tuple-unpacking | W0632 | 12 | 1 |  | 31 | 7 |
| multiple-imports | C0410 | 11 | 1 |  | 20 | 1 |
| use-a-generator | R1729 | 11 | 2 |  | 60 | 4 |
| unnecessary-dunder-call | C2801 | 11 | 3 | 1 | 47 | 17 |
| unnecessary-lambda | W0108 | 10 | 2 |  | 2 | 9 |
| consider-using-min-builtin | R1730 | 9 | 1 |  | 25 | 9 |
| consider-refactoring-into-while-condition | R3501 | 9 | 1 |  | 25 | 31 |
| consider-using-set-comprehension | R1718 | 7 | 1 |  | 29 | 1 |
| useless-return | R1711 | 7 | 1 |  | 38 | 6 |
| simplifiable-condition | R1726 | 6 | 1 |  | 25 | 13 |
| too-many-arguments | R0913 | 6 | 1 |  | 18 | 25 |
| too-many-positional-arguments | R0917 | 6 | 1 |  | 18 | 11 |
| use-sequence-for-iteration | C0208 | 6 | 1 |  | 13 | 4 |
| too-many-instance-attributes | R0902 | 6 | 1 | 1 | 23 | 1 |
| eval-used | W0123 | 5 | 1 |  | 32 | 4 |
| use-yield-from | R1737 | 5 | 3 | 1 | 17 | 5 |
| global-variable-not-assigned | W0602 | 5 | 1 |  | 33 | 4 |
| no-name-in-module | E0611 | 5 | 2 / 0 (0 match) |  | 31 / 0 (0 match) | 11 / 0 (0 match) |
| exec-used | W0122 | 5 | 2 |  | 5 | 4 |
| invalid-sequence-index | E1126 | 5 | 1 |  | 15 | 22 / 20 (20 match) |
| method-hidden | E0202 | 5 | 1 |  | 12 | 8 / 7 (7 match) |
| comparison-with-itself | R0124 | 4 | 1 |  | 12 | 17 |
| cell-var-from-loop | W0640 | 4 | 1 |  | 26 | 16 |
| use-implicit-booleaness-not-len | C1802 | 4 | 1 |  | 28 | 22 |
| modified-iterating-list | W4701 | 3 | 1 |  | 18 | 10 |
| using-constant-test | W0125 | 3 | 3 |  | 22 / 20 (20 match) | 32 |
| useless-parent-delegation | W0246 | 3 | 3 |  | 8 | 30 |
| use-maxsplit-arg | C0207 | 3 | 1 |  | 4 | 25 |
| comparison-with-callable | W0143 | 3 | 1 |  | 17 | 4 |
| unsubscriptable-object | E1136 | 3 | 1 |  | 15 | 39 / 30 (30 match) |
| unnecessary-dict-index-lookup | R1733 | 3 | 1 |  | 4 | 24 |
| consider-using-with | R1732 | 2 | 2 | 1 | 8 | 41 |
| implicit-str-concat | W1404 | 2 | 2 |  | 38 | 14 |
| import-self | W0406 | 2 |  |  | 5 | 1 / 0 (0 match) |
| self-cls-assignment | W0642 | 2 | 2 |  | 7 | 5 |
| unknown-option-value | W0012 | 2 | 1 |  | 7 | 19 |
| too-many-function-args | E1121 | 2 | 1 |  | 6 | 22 / 18 (18 match) |
| unnecessary-ellipsis | W2301 | 2 | 1 |  | 30 | 7 |
| return-in-init | E0101 | 2 | 1 |  | 2 | 1 |
| consider-using-get | R1715 | 2 | 1 |  | 63 | 4 |
| condition-evals-to-constant | R1727 | 2 | 1 |  | 8 | 17 |
| try-except-raise | W0706 | 2 | 1 |  | 6 | 7 / 6 (6 match) |
| super-with-arguments | R1725 | 2 | 2 |  | 2 | 5 |
| bad-chained-comparison | W3601 | 2 | 2 |  | 43 | 11 |
| duplicate-argument-name | E0108 | 1 | 1 |  | 1 | 10 |
| duplicate-key | W0109 | 1 | 1 |  | 2 | 4 |
| missing-parentheses-for-call-in-test | W0126 | 1 | 1 |  | 1 | 17 |
| invalid-character-sub | E2512 | 1 | 1 |  | 1 | 1 |
| continue-in-finally | W0136 | 1 | 1 |  | 1 | 1 |
| duplicate-value | W0130 | 1 | 1 |  | 3 | 10 |
| return-in-finally | W0134 | 1 | 2 |  | 1 | 4 |
| invalid-str-returned | E0307 | 1 | 1 |  | 2 | 4 |
| pointless-exception-statement | W0133 | 1 | 1 |  | 7 | 6 |
| lost-exception | W0150 | 1 | 2 |  | 1 | 2 |
| consider-swap-variables | R1712 | 1 | 1 |  | 2 | 2 |
| unused-wildcard-import | W0614 | 1 | 2 / 0 (0 match) |  | 6 / 0 (0 match) | 3 / 0 (0 match) |
| wildcard-import | W0401 | 1 | 2 |  | 6 | 8 |
| assignment-from-no-return | E1111 | 1 | 2 |  | 13 | 9 / 8 (8 match) |
| keyword-arg-before-vararg | W1113 | 1 | 1 |  | 1 | 7 |
| return-outside-function | E0104 | 1 | 1 |  | 16 | 1 |
| ungrouped-imports | C0412 | 1 | 1 |  | 17 | 11 |
| unexpected-special-method-signature | E0302 | 1 | 2 |  | 2 | 16 |
| modified-iterating-dict | E4702 | 1 | 1 |  | 2 | 4 / 3 (3 match) |
| no-method-argument | E0211 | 1 | 1 |  | 3 | 4 |
| bad-str-strip-call | E1310 | 1 | 2 |  | 1 | 3 |
| **Total** | | | 787 / 783 (783 match) | 539 / 538 (537 match) | 17815 / 17675 (17665 match) | 5035 / 4968 (4957 match) |
