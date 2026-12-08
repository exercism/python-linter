# How closely each check matches Pylint

Each cell gives the number of findings from Pylint 4.1.5 with the analyzer's config. If this linter gives a different set, the cell reads `Pylint / ours (N match)`. An empty cell means neither reports the check in that set.

- Examples: Pylint's `good.py` and `bad.py` documentation examples for the 151 checks (334 files).
- Exemplars: the Python track's example solutions (163 files).
- Submissions: 172 real student submissions from one month. They are kept outside this repo.
- Functional: Pylint's own functional test files (994 files that parse).

"In production" is the number of submissions that got the finding in the month before the linter was written.

130 of the 151 checks give exactly Pylint's findings on all four sets. `differences.md` explains the rest.

| Check | Id | In production | Examples | Exemplars | Submissions | Functional |
|---|---|---|---|---|---|---|
| missing-module-docstring | C0114 | 17484 | 325 | 141 | 107 | 10 |
| missing-function-docstring | C0116 | 13359 | 22 | 143 | 222 | 1 |
| disallowed-name | C0104 | 8826 | 88 | 67 / 68 (67 match) | 163 | 2145 / 2130 (2128 match) |
| no-else-return | R1705 | 6293 | 2 | 25 | 105 | 9 |
| simplifiable-if-statement | R1703 | 2240 | 1 |  | 42 | 5 |
| trailing-newlines | C0305 | 1989 | 1 |  | 8 | 1 |
| inconsistent-quotes | W1405 | 1943 | 1 | 16 | 70 | 378 |
| missing-class-docstring | C0115 | 1940 | 15 | 46 | 59 | 3 |
| superfluous-parens | C0325 | 1669 | 2 | 4 | 39 | 25 |
| inconsistent-return-statements | R1710 | 1475 | 3 |  | 21 | 37 |
| unreachable | W0101 | 1231 | 1 |  | 10 | 46 / 45 (45 match) |
| invalid-name | C0103 | 1131 | 38 | 2 | 15 | 101 / 101 (99 match) |
| bad-indentation | W0311 | 1101 | 1 | 2 | 32 | 2 |
| chained-comparison | R1716 | 1074 | 1 |  | 18 | 42 |
| redefined-builtin | W0622 | 1055 | 3 | 8 | 1 | 15 |
| unused-variable | W0612 | 1048 | 5 |  | 12 | 39 |
| use-set-for-membership | R6201 | 959 | 1 |  | 36 | 26 |
| redefined-outer-name | W0621 | 903 | 1 | 2 | 3 | 17 |
| consider-using-in | R1714 | 875 | 1 | 1 | 9 | 14 |
| too-few-public-methods | R0903 | 840 | 41 | 16 | 6 | 20 |
| pointless-string-statement | W0105 | 806 | 1 |  | 6 | 5 |
| singleton-comparison | C0121 | 717 | 1 |  | 6 | 18 |
| consider-using-enumerate | C0200 | 674 | 1 |  | 2 | 5 |
| too-many-branches | R0912 | 556 |  | 3 | 5 | 3 |
| consider-using-any-or-all | C0501 | 375 | 2 | 3 | 1 | 15 |
| unused-import | W0611 | 360 | 24 |  | 8 | 38 |
| eq-without-hash | W1641 | 347 | 1 | 8 | 43 | 8 |
| redefined-loop-name | W2901 | 333 | 1 | 2 | 3 | 24 |
| unused-argument | W0613 | 266 | 23 |  | 6 | 25 / 30 (25 match) |
| no-else-raise | R1720 | 259 | 1 | 12 | 1 | 9 |
| unnecessary-semicolon | W0301 | 228 | 1 |  | 6 | 3 |
| no-self-use | R6301 | 190 | 8 | 4 | 4 | 204 / 205 (204 match) |
| unnecessary-comprehension | R1721 | 175 | 1 |  |  | 15 |
| use-dict-literal | R1735 | 172 | 3 | 1 |  | 7 |
| simplifiable-if-expression | R1719 | 168 | 2 |  |  | 4 |
| function-redefined | E0102 | 150 | 1 |  | 2 | 9 |
| bad-builtin | W0141 | 148 | 1 | 8 | 1 | 28 |
| too-many-boolean-expressions | R0916 | 141 | 1 |  | 1 | 4 |
| no-else-continue | R1724 | 134 | 1 |  |  | 7 |
| multiple-statements | C0321 | 134 | 1 |  |  | 18 |
| possibly-used-before-assignment | E0606 | 125 | 1 | 3 | 183 | 31 |
| misplaced-comparison-constant | C2201 | 123 | 3 | 1 | 6 | 36 |
| too-many-nested-blocks | R1702 | 119 | 1 |  |  | 4 |
| use-list-literal | R1734 | 91 | 1 |  |  | 1 |
| unidiomatic-typecheck | C0123 | 90 | 1 |  |  | 24 |
| undefined-variable | E0602 | 86 | 9 / 10 (9 match) |  | 2 | 86 / 88 (86 match) |
| no-else-break | R1723 | 83 | 1 |  |  | 8 |
| stop-iteration-return | R1708 | 81 | 3 | 1 | 2 | 8 |
| raise-missing-from | W0707 | 80 | 1 |  | 8 | 11 |
| literal-comparison | R0123 | 79 | 1 |  | 9 | 13 |
| protected-access | W0212 | 78 | 1 | 1 | 15 | 40 |
| unnecessary-lambda-assignment | C3001 | 75 | 2 |  |  | 18 |
| consider-using-dict-items | C0206 | 75 | 1 |  | 1 | 15 |
| consider-iterating-dictionary | C0201 | 71 | 1 |  | 1 | 33 / 32 (32 match) |
| pointless-statement | W0104 | 65 | 2 |  | 1 | 6 |
| import-outside-toplevel | C0415 | 62 | 1 |  | 4 | 11 |
| f-string-without-interpolation | W1309 | 59 | 1 | 4 |  | 4 |
| consider-using-generator | R1728 | 58 | 5 | 2 |  | 7 |
| consider-using-f-string | C0209 | 57 | 3 | 3 |  | 31 |
| unnecessary-list-index-lookup | R1736 | 57 | 1 | 1 |  | 12 |
| empty-docstring | C0112 | 52 | 1 |  |  | 5 |
| dangerous-default-value | W0102 | 50 | 1 | 1 | 9 | 43 |
| not-callable | E1102 | 47 | 1 | 2 / 0 (0 match) | 94 / 0 (0 match) | 21 / 15 (15 match) |
| consider-using-max-builtin | R1731 | 44 | 1 |  |  | 6 |
| wrong-import-position | C0413 | 43 | 1 |  | 2 | 13 |
| bare-except | W0702 | 31 | 1 |  | 1 | 1 |
| use-implicit-booleaness-not-comparison | C1803 | 25 | 1 |  |  | 54 / 51 (51 match) |
| arguments-out-of-order | W1114 | 23 | 1 | 1 | 1 | 4 |
| expression-not-assigned | W0106 | 21 | 3 |  |  | 4 |
| undefined-loop-variable | W0631 | 21 | 1 | 1 |  | 7 |
| attribute-defined-outside-init | W0201 | 20 | 1 |  |  | 15 / 14 (14 match) |
| trailing-comma-tuple | R1707 | 18 | 1 |  |  | 20 |
| reimported | W0404 | 18 | 1 |  | 2 | 15 |
| no-self-argument | E0213 | 17 | 1 |  | 5 | 6 |
| redefined-argument-from-local | R1704 | 16 | 1 |  |  | 7 |
| anomalous-backslash-in-string | W1401 | 16 | 1 |  |  | 15 |
| self-assigning-variable | W0127 | 16 | 1 |  |  | 2 |
| unnecessary-negation | C0117 | 15 | 2 |  |  | 16 |
| useless-else-on-loop | W0120 | 15 | 1 |  | 3 | 7 |
| consider-using-join | R1713 | 15 | 1 |  |  | 20 |
| useless-object-inheritance | R0205 | 14 | 1 |  |  | 4 |
| non-ascii-name | C2401 | 14 | 1 |  |  | 23 |
| unspecified-encoding | W1514 | 14 | 3 |  |  | 50 |
| used-before-assignment | E0601 | 13 | 1 |  | 5 | 129 |
| no-value-for-parameter | E1120 | 13 | 1 |  |  | 60 / 47 (47 match) |
| redundant-u-string-prefix | W1406 | 13 | 1 |  | 2 | 7 |
| unbalanced-tuple-unpacking | W0632 | 12 | 1 |  |  | 7 |
| multiple-imports | C0410 | 11 | 1 |  |  | 1 |
| use-a-generator | R1729 | 11 | 2 |  |  | 4 |
| unnecessary-dunder-call | C2801 | 11 | 3 | 1 |  | 17 |
| unnecessary-lambda | W0108 | 10 | 2 |  |  | 9 |
| consider-using-min-builtin | R1730 | 9 | 1 |  |  | 9 |
| consider-refactoring-into-while-condition | R3501 | 9 | 1 |  |  | 31 |
| consider-using-set-comprehension | R1718 | 7 | 1 |  |  | 1 |
| useless-return | R1711 | 7 | 1 |  |  | 6 |
| simplifiable-condition | R1726 | 6 | 1 |  |  | 13 |
| too-many-arguments | R0913 | 6 | 1 |  |  | 25 |
| too-many-positional-arguments | R0917 | 6 | 1 |  |  | 11 |
| use-sequence-for-iteration | C0208 | 6 | 1 |  |  | 4 |
| too-many-instance-attributes | R0902 | 6 | 1 | 1 |  | 1 |
| eval-used | W0123 | 5 | 1 |  |  | 4 |
| use-yield-from | R1737 | 5 | 3 | 1 |  | 5 |
| global-variable-not-assigned | W0602 | 5 | 1 |  |  | 4 |
| no-name-in-module | E0611 | 5 | 2 / 0 (0 match) |  |  | 11 / 0 (0 match) |
| exec-used | W0122 | 5 | 2 |  |  | 4 |
| invalid-sequence-index | E1126 | 5 | 1 |  |  | 22 / 20 (20 match) |
| method-hidden | E0202 | 5 | 1 |  |  | 8 / 7 (7 match) |
| comparison-with-itself | R0124 | 4 | 1 |  |  | 17 |
| cell-var-from-loop | W0640 | 4 | 1 |  |  | 16 |
| use-implicit-booleaness-not-len | C1802 | 4 | 1 |  |  | 22 |
| modified-iterating-list | W4701 | 3 | 1 |  |  | 10 |
| using-constant-test | W0125 | 3 | 3 |  |  | 32 |
| useless-parent-delegation | W0246 | 3 | 3 |  |  | 30 |
| use-maxsplit-arg | C0207 | 3 | 1 |  |  | 25 |
| comparison-with-callable | W0143 | 3 | 1 |  |  | 4 |
| unsubscriptable-object | E1136 | 3 | 1 |  |  | 39 / 30 (30 match) |
| unnecessary-dict-index-lookup | R1733 | 3 | 1 |  |  | 24 |
| consider-using-with | R1732 | 2 | 2 | 1 |  | 41 |
| implicit-str-concat | W1404 | 2 | 2 |  |  | 14 |
| import-self | W0406 | 2 |  |  |  | 1 / 0 (0 match) |
| self-cls-assignment | W0642 | 2 | 2 |  |  | 5 |
| unknown-option-value | W0012 | 2 | 1 |  |  | 19 |
| too-many-function-args | E1121 | 2 | 1 |  |  | 22 / 18 (18 match) |
| unnecessary-ellipsis | W2301 | 2 | 1 |  |  | 7 |
| return-in-init | E0101 | 2 | 1 |  |  | 1 |
| consider-using-get | R1715 | 2 | 1 |  | 2 | 4 |
| condition-evals-to-constant | R1727 | 2 | 1 |  |  | 17 |
| try-except-raise | W0706 | 2 | 1 |  |  | 7 / 6 (6 match) |
| super-with-arguments | R1725 | 2 | 2 |  |  | 5 |
| bad-chained-comparison | W3601 | 2 | 2 |  |  | 11 |
| duplicate-argument-name | E0108 | 1 | 1 |  |  | 10 |
| duplicate-key | W0109 | 1 | 1 |  |  | 4 |
| missing-parentheses-for-call-in-test | W0126 | 1 | 1 |  |  | 17 |
| invalid-character-sub | E2512 | 1 | 1 |  |  | 1 |
| continue-in-finally | W0136 | 1 | 1 |  |  | 1 |
| duplicate-value | W0130 | 1 | 1 |  |  | 10 |
| return-in-finally | W0134 | 1 | 2 |  |  | 4 |
| invalid-str-returned | E0307 | 1 | 1 |  |  | 4 |
| pointless-exception-statement | W0133 | 1 | 1 |  |  | 6 |
| lost-exception | W0150 | 1 | 2 |  |  | 2 |
| consider-swap-variables | R1712 | 1 | 1 |  |  | 2 |
| unused-wildcard-import | W0614 | 1 | 2 / 0 (0 match) |  |  | 3 / 0 (0 match) |
| wildcard-import | W0401 | 1 | 2 |  |  | 8 |
| assignment-from-no-return | E1111 | 1 | 2 |  |  | 9 / 8 (8 match) |
| keyword-arg-before-vararg | W1113 | 1 | 1 |  |  | 7 |
| return-outside-function | E0104 | 1 | 1 |  |  | 1 |
| ungrouped-imports | C0412 | 1 | 1 |  |  | 11 |
| unexpected-special-method-signature | E0302 | 1 | 2 |  |  | 16 |
| modified-iterating-dict | E4702 | 1 | 1 |  |  | 4 / 3 (3 match) |
| no-method-argument | E0211 | 1 | 1 |  |  | 4 |
| bad-str-strip-call | E1310 | 1 | 2 |  |  | 3 |
| **Total** | | | 787 / 784 (783 match) | 539 / 538 (537 match) | 1431 / 1337 (1337 match) | 5035 / 4969 (4957 match) |
