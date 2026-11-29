# All methods compared, per question

## [txt] sandbox_01 - s01: What is a container in Docker?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 8] | sandbox_01 7590-8770 |
| fixed_256_10__bm25 | [1, 2, 4, 5, 6, 8, 9, 10] | sandbox_01 7590-8770 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 7, 8] | sandbox_01 7590-8770 |
| fixed_256_10__hybrid_rerank | [1, 2, 4, 7, 9, 10] | sandbox_01 7590-8770 |
| recursive_256_10__dense | [1, 2, 4, 5, 7, 8, 9, 10] | sandbox_01 0-493 |
| recursive_256_10__bm25 | [1, 2, 4, 5, 6, 7, 8, 9] | sandbox_01 7234-8267 |
| recursive_256_10__hybrid | [1, 2, 4, 5, 6, 7, 8, 9] | sandbox_01 7234-8267 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 7, 9, 10] | sandbox_01 7234-8267 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 9, 10] | sandbox_01 7662-8256 |
| semantic_256_0__bm25 | [1, 2, 4, 5, 6, 7, 8, 9, 10] | sandbox_01 7662-8256 |
| semantic_256_0__hybrid | [1, 2, 4, 5, 6, 7, 8, 10] | sandbox_01 7662-8256 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 7, 9] | sandbox_01 7662-8256 |

## [txt] sandbox_01 - s02: Who developed Docker and when was it first released?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 10] | sandbox_01 0-1159 |
| fixed_256_10__bm25 | [1, 2, 4, 5, 10] | sandbox_01 0-1159 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 9, 10] | sandbox_01 0-1159 |
| fixed_256_10__hybrid_rerank | [1, 7, 8, 10] | sandbox_01 0-1159 |
| recursive_256_10__dense | [1, 2, 4, 6, 7, 9] | sandbox_01 0-493 |
| recursive_256_10__bm25 | [1, 2, 3, 5, 7, 9] | sandbox_01 0-493 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 9, 10] | sandbox_01 0-493 |
| recursive_256_10__hybrid_rerank | [1, 2, 9, 10] | sandbox_01 0-493 |
| semantic_256_0__dense | [1, 2, 3, 4, 7, 8, 10] | sandbox_01 493-1353 |
| semantic_256_0__bm25 | [1, 2, 3, 6, 7, 8] | sandbox_01 0-493 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 8, 10] | sandbox_01 0-493 |
| semantic_256_0__hybrid_rerank | [1, 2, 4, 9] | sandbox_01 0-493 |

## [txt] sandbox_02 - s03: Who created Git and why?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1295 |
| fixed_256_10__bm25 | [1, 2, 3, 5, 7, 8, 10] | sandbox_02 0-1295 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 10] | sandbox_02 0-1295 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1295 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1206 |
| recursive_256_10__bm25 | [1, 2, 5, 6, 7, 9, 10] | sandbox_02 0-1206 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1206 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1206 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1290 |
| semantic_256_0__bm25 | [2, 3, 4, 5, 6, 9, 10] | sandbox_05 7086-7468 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 7, 8, 9, 10] | sandbox_02 0-1290 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1290 |

## [txt] sandbox_02 - s04: What is a branch in Git?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 16225-17228 |
| fixed_256_10__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_02 24924-26147 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24924-26147 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1295 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-26129 |
| recursive_256_10__bm25 | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_02 24909-26129 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-26129 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1206 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-25500 |
| semantic_256_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_02 24909-25500 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 24909-25500 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 0-1290 |

## [txt] sandbox_03 - s05: What does Kubernetes do?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 19193-20344 |
| fixed_256_10__bm25 | [5, 9] | sandbox_02 10934-12110 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 10] | sandbox_03 11550-12753 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 0-1125 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 3399-4573 |
| recursive_256_10__bm25 | [5, 7, 8, 9] | sandbox_02 10953-12035 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 3399-4573 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 0-625 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 3399-4573 |
| semantic_256_0__bm25 | - | sandbox_02 10953-12062 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 10] | sandbox_03 3399-4573 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 0-315 |

## [txt] sandbox_03 - s06: What is a pod in Kubernetes?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10428-11643 |
| fixed_256_10__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 11550-12753 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10428-11643 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 0-1125 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10019-11219 |
| recursive_256_10__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10019-11219 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10019-11219 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10019-11219 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10637-11219 |
| semantic_256_0__bm25 | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_03 10637-11219 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10637-11219 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_03 10637-11219 |

## [txt] sandbox_04 - s07: Who created the Python programming language?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 1054-2245 |
| fixed_256_10__bm25 | [1, 2, 5, 6, 8, 10] | sandbox_04 3114-4283 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_04 0-1177 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 6, 7, 8, 9, 10] | sandbox_04 36612-37893 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 1135-2161 |
| recursive_256_10__bm25 | [1, 3, 5, 6, 8, 10] | sandbox_04 0-1135 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 6, 7, 9, 10] | sandbox_04 0-1135 |
| recursive_256_10__hybrid_rerank | [1, 2, 4, 5, 7, 8, 9] | sandbox_04 1135-2161 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_04 1135-2060 |
| semantic_256_0__bm25 | [1, 2, 3, 5, 7, 9] | sandbox_04 0-1135 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 7, 8, 10] | sandbox_04 0-1135 |
| semantic_256_0__hybrid_rerank | [1, 2, 5, 6, 9, 10] | sandbox_04 1135-2060 |

## [txt] sandbox_04 - s08: Which programming paradigms does Python support?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 3114-4283 |
| fixed_256_10__bm25 | [1, 2, 3, 4, 5, 7, 8] | sandbox_04 3114-4283 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_04 3114-4283 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_04 18964-20189 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 3800-5139 |
| recursive_256_10__bm25 | [1, 2, 3, 5, 6, 7, 9, 10] | sandbox_04 3800-5139 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_04 3800-5139 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_04 3800-5139 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 3712-5054 |
| semantic_256_0__bm25 | [1, 2, 3, 4, 5, 9] | sandbox_04 3712-5054 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_04 3712-5054 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_04 3712-5054 |

## [txt] sandbox_05 - s09: Who started the Linux kernel?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 0-1222 |
| fixed_256_10__bm25 | [1, 2, 3, 4, 5, 6, 7, 9] | sandbox_05 14128-15131 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 5506-6781 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 5506-6781 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 10] | sandbox_05 1916-3119 |
| recursive_256_10__bm25 | [1, 2, 4, 5, 6, 7, 8, 9] | sandbox_05 14890-15909 |
| recursive_256_10__hybrid | [1, 2, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 9327-10254 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 7, 9, 10] | sandbox_05 1916-3119 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 7, 8, 9] | sandbox_05 1916-3119 |
| semantic_256_0__bm25 | [1, 3, 4, 5, 6, 7, 8, 9] | sandbox_05 9621-10586 |
| semantic_256_0__hybrid | [2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_02 1650-2651 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_05 5417-6661 |

## [txt] sandbox_05 - s10: What is a Linux distribution?

| Combination | Expected doc at ranks | Top-1 chunk |
|---|---|---|
| fixed_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 33131-34499 |
| fixed_256_10__bm25 | [1, 2, 7, 9, 10] | sandbox_05 31955-33239 |
| fixed_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 31955-33239 |
| fixed_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_05 0-1222 |
| recursive_256_10__dense | [1, 2, 3, 4, 5, 6, 7, 9, 10] | sandbox_05 645-1931 |
| recursive_256_10__bm25 | [1, 2, 3, 6, 8, 10] | sandbox_05 31023-32461 |
| recursive_256_10__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9] | sandbox_05 31023-32461 |
| recursive_256_10__hybrid_rerank | [1, 2, 3, 4, 5, 6, 8, 9, 10] | sandbox_05 0-645 |
| semantic_256_0__dense | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 33166-34488 |
| semantic_256_0__bm25 | [1, 2, 3, 4, 5, 8] | sandbox_05 1214-1916 |
| semantic_256_0__hybrid | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 33166-34488 |
| semantic_256_0__hybrid_rerank | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] | sandbox_05 0-1214 |
