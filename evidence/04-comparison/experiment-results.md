# M5 — Experimental Results
## Prompt-Driven vs Spec-Driven Development

Date: 2026-11-30

## Experimental Question

Does Spec-Driven Development improve the accuracy and reliability of AI-assisted software development compared with a traditional prompt-driven approach when requirements are ambiguous?

## Common Baseline

Both experiments started from the same Project Discount Engine baseline.

- Baseline tests: 14/14 passed
- Same initial source code
- Same initial tests
- Same ambiguous functional requirement
- Same AI coding agent: Claude Code

Initial requirement:

"Agrega un descuento para clientes frecuentes."

The acceptance criteria and hidden tests were defined before running either experiment.

---

## Experiment A — Prompt-Driven

Claude Code received the ambiguous requirement directly.

Observed behavior:

- Claude identified that the requirement did not define what a frequent customer was.
- It did not ask the user for clarification.
- It independently selected an interface based on `is_frequent_customer`.
- It selected a 5% frequent-customer discount.
- It allowed the frequent and volume discounts to be applied sequentially.
- It created its own tests based on those assumptions.

### Results

- Own tests: 27/27 passed
- Hidden acceptance tests: 0/11 passed
- Clarification questions before implementation: 0
- Existing baseline behavior: preserved

The hidden evaluation could not exercise several business scenarios because the implementation did not accept the expected `previous_purchases` interface.

The result therefore demonstrates an intent-alignment failure rather than simply a code execution failure.

---

## Experiment B — Spec-Driven Development

The same ambiguous requirement was processed using GitHub Spec Kit.

Workflow:

Specify -> Clarify -> Plan -> Tasks -> Analyze -> Implement

During specification, the process stopped before implementation and requested clarification of three material ambiguities:

1. How is a frequent customer identified?
2. What discount percentage should be applied?
3. How should the frequent-customer discount interact with the existing volume discount?

The user supplied only the requested decisions.

The resulting specification established:

- Frequent customer: 5 or more previous purchases
- Frequent-customer discount: 5%
- Discounts do not stack
- Only the larger applicable discount is used
- `previous_purchases` must be a non-negative integer
- Existing two-argument calls remain compatible

Before implementation, `/speckit-analyze` identified:

- 1 HIGH finding
- 3 MEDIUM findings
- 3 LOW findings

The HIGH and MEDIUM findings were corrected before implementation.
The LOW findings were intentionally left unchanged as part of the experimental evidence.

### Results

- Own tests: 32/32 passed
- Hidden acceptance tests: 11/11 passed
- Clarification questions: 3
- Existing baseline behavior: preserved

---

## Quantitative Comparison

| Metric | Prompt-Driven | Spec-Driven |
|---|---:|---:|
| Initial baseline tests | 14/14 | 14/14 |
| Clarification questions | 0 | 3 |
| Final own tests | 27/27 | 32/32 |
| Own test pass rate | 100% | 100% |
| Hidden acceptance tests | 0/11 | 11/11 |
| Hidden acceptance rate | 0% | 100% |
| Baseline regression | No | No |
| Formal pre-implementation analysis | No | Yes |

---

## Main Observation

Both approaches achieved a 100% pass rate on the tests they created for themselves.

However, those results were not equally aligned with the intended requirement.

The prompt-driven implementation was internally consistent but implemented assumptions that differed from the predefined acceptance criteria.

The Spec-Driven approach transformed the ambiguous requirement into explicit, testable decisions before implementation and subsequently satisfied all 11 hidden acceptance tests.

---

## Critical Interpretation

This experiment does not demonstrate that Spec-Driven Development eliminates software defects.

Instead, it provides evidence that, for this ambiguous requirement, SDD reduced the risk of correctly implementing the wrong interpretation.

The improvement came with tradeoffs:

- Additional specification and planning steps
- More generated artifacts
- Human participation was still required
- Three business decisions required explicit clarification
- The SDD artifacts themselves contained HIGH, MEDIUM and LOW findings
- A formal analysis step was required to detect several of those issues before implementation

Therefore, SDD should not be interpreted as a replacement for human judgment.

Its principal observed value in this experiment was moving important decisions and inconsistencies earlier in the development lifecycle, before production code was written.
