# All methods compared, per question

## [txt] sandbox_01 - s01: What is a container in Docker?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 5] | sandbox_01 7232-9705 |
| fixed_512_0__bm25 | [1, 2, 3, 5, 6] | sandbox_01 9706-12142 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 6] | sandbox_01 7232-9705 |
| recursive_512_0__dense | [1, 2, 3, 6, 7, 8] | sandbox_01 4873-7326 |
| recursive_512_0__bm25 | [1, 2, 3, 5, 6, 7] | sandbox_01 8872-11307 |
| recursive_512_0__hybrid | [1, 2, 3, 4, 6, 8, 10] | sandbox_01 7326-8872 |
| semantic_512_0__dense | [1, 2, 3, 4, 7, 9, 10] | sandbox_01 7662-8256 |
| semantic_512_0__bm25 | [1, 2, 4, 5, 6, 7, 8, 9] | sandbox_01 7662-8256 |
| semantic_512_0__hybrid | [1, 2, 4, 5, 6, 7, 9] | sandbox_01 7662-8256 |

## [txt] sandbox_01 - s02: Who developed Docker and when was it first released?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5] | sandbox_01 0-2379 |
| fixed_512_0__bm25 | [1, 3, 4, 6] | sandbox_01 0-2379 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 7] | sandbox_01 0-2379 |
| recursive_512_0__dense | [1, 2, 3, 5, 7] | sandbox_01 0-2299 |
| recursive_512_0__bm25 | [1, 3, 4, 6, 10] | sandbox_01 0-2299 |
| recursive_512_0__hybrid | [1, 2, 3, 5, 6] | sandbox_01 0-2299 |
| semantic_512_0__dense | [1, 2, 3, 6, 9] | sandbox_01 493-1353 |
| semantic_512_0__bm25 | [1, 2, 3, 5, 8, 9] | sandbox_01 0-493 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 6, 9] | sandbox_01 0-493 |

## [txt] sandbox_02 - s03: Who created Git and why?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-2572 |
| fixed_512_0__bm25 | [1, 2, 3, 4, 6, 8, 10] | sandbox_02 0-2572 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_02 0-2572 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_02 0-1650 |
| recursive_512_0__bm25 | [1, 2, 4, 5, 6, 7, 8, 10] | sandbox_02 0-1650 |
| recursive_512_0__hybrid | [1, 2, 3, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1650 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1650 |
| semantic_512_0__bm25 | [1, 3, 4, 5, 7, 9, 10] | sandbox_02 0-1650 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_02 0-1650 |

## [txt] sandbox_02 - s04: What is a branch in Git?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-2572 |
| fixed_512_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 12132-14409 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 12132-14409 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 16009-17879 |
| recursive_512_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_02 24909-26794 |
| recursive_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-26794 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-25500 |
| semantic_512_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-25500 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-25500 |

## [txt] sandbox_03 - s05: What does Kubernetes do?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 14101-16541 |
| fixed_512_0__bm25 | [5, 7, 8, 9, 10] | sandbox_02 9657-12131 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 28943-31119 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 14486-15971 |
| recursive_512_0__bm25 | [4, 6, 7, 8, 9] | sandbox_02 9904-12035 |
| recursive_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 11219-12941 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 3399-4573 |
| semantic_512_0__bm25 | [5, 10] | sandbox_02 2651-3488 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 11219-13559 |

## [txt] sandbox_03 - s06: What is a pod in Kubernetes?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 14101-16541 |
| fixed_512_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 10] | sandbox_03 11649-14101 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 9416-11648 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 14486-15971 |
| recursive_512_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_03 11219-12941 |
| recursive_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 11219-12941 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10637-11219 |
| semantic_512_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 11219-13559 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10637-11219 |

## [txt] sandbox_04 - s07: Who created the Python programming language?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 0-2359 |
| fixed_512_0__bm25 | [2, 3, 5, 6, 7, 10] | sandbox_05 4929-7413 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 6, 7, 8, 9, 10] | sandbox_04 0-2359 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 0-2161 |
| recursive_512_0__bm25 | [2, 3, 5, 7, 9] | sandbox_05 9621-11721 |
| recursive_512_0__hybrid | [1, 2, 3, 5, 6, 7, 8, 9] | sandbox_04 0-2161 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 10] | sandbox_04 1135-2060 |
| semantic_512_0__bm25 | [1, 3, 4, 5, 7, 8] | sandbox_04 0-1135 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 6, 9, 10] | sandbox_04 0-1135 |

## [txt] sandbox_04 - s08: Which programming paradigms does Python support?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 2359-4707 |
| fixed_512_0__bm25 | [1, 2, 3, 4, 7, 9, 10] | sandbox_04 2359-4707 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 6, 7, 8, 9, 10] | sandbox_04 2359-4707 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 3800-6206 |
| recursive_512_0__bm25 | [1, 2, 3, 4, 5, 7, 8, 9] | sandbox_04 3800-6206 |
| recursive_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_04 3800-6206 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 3712-5054 |
| semantic_512_0__bm25 | [1, 2, 3, 4, 5, 8, 10] | sandbox_04 3712-5054 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_04 3712-5054 |

## [txt] sandbox_05 - s09: Who started the Linux kernel?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 0-2503 |
| fixed_512_0__bm25 | [1, 3, 4, 5, 6, 7, 8, 9] | sandbox_05 4929-7413 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_05 4929-7413 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 8, 9, 10] | sandbox_05 1931-4396 |
| recursive_512_0__bm25 | [1, 2, 3, 5, 6, 8, 9, 10] | sandbox_05 6420-7468 |
| recursive_512_0__hybrid | [1, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 6420-7468 |
| semantic_512_0__dense | [1, 2, 3, 4, 6, 7, 9, 10] | sandbox_05 1916-4083 |
| semantic_512_0__bm25 | [1, 2, 4, 5, 6, 8, 9, 10] | sandbox_05 5417-7086 |
| semantic_512_0__hybrid | [1, 3, 4, 5, 6, 7, 8, 9] | sandbox_05 5417-7086 |

## [txt] sandbox_05 - s10: What is a Linux distribution?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 31866-34580 |
| fixed_512_0__bm25 | [1, 2, 3, 8, 9] | sandbox_05 31866-34580 |
| fixed_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 31866-34580 |
| recursive_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 0-1931 |
| recursive_512_0__bm25 | [1, 2, 3, 5, 8, 10] | sandbox_05 29884-32461 |
| recursive_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 0-1931 |
| semantic_512_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 31750-32132 |
| semantic_512_0__bm25 | [1, 2, 3, 4, 5, 6] | sandbox_05 32132-34778 |
| semantic_512_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 31750-32132 |
