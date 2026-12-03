# Day 01 — Dusty Shed

## Objectives

- Part 1: Find the three most frequent IDs.
- Part 2: Find the three least frequent IDs.

## Algorithm evolution

| Version | Approach | Time complexity | Space complexity |
|---|---|---|---|
| V1 | Frequency counting and sorting | O(n + k log k) | O(n + k) |
| V2 | Removal of intermediate structures | O(n + k log k) | O(k) |
| V3 | Linear top-three search | O(n) | O(k) |
| V4 | Linear top-three and bottom-three search | O(n) | O(k) |

Where:
- n is the total number of IDs.
- k is the number of distinct IDs.

Time complexities assume average-case dictionary operations.

## Concepts learned

- Frequency dictionaries
- Tuple manipulation
- Time and space complexity
- Loop invariants
- Top-K and Bottom-K algorithms
- Positive infinity as a sentinel value

## Conclusion

The initial sorting-based approach was progressively optimized into a linear-time algorithm by maintaining only the three best candidates during dictionary traversal.