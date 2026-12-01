# Evaluation results

22 topics; relevance labels are **drafts, not yet confirmed by supervisors**.

## Retrieval (projects, duplicates folded)

| Topic | Pinecone P@5 | P@10 | R@10 | BM25 P@5 | P@10 | R@10 |
|---|---|---|---|---|---|---|
| hotel | 0.20 | 0.30 | 0.75 | 0.60 | 0.40 | 1.00 |
| fakenews | 0.00 | 0.10 | 0.33 | 0.00 | 0.20 | 0.67 |
| ndvi | 0.40 | 0.20 | 1.00 | 0.20 | 0.20 | 1.00 |
| attendance | 1.00 | 0.60 | 1.00 | 0.60 | 0.40 | 0.67 |
| signlang | 0.80 | 0.50 | 0.83 | 0.80 | 0.50 | 0.83 |
| handwriting | 0.80 | 0.50 | 0.83 | 1.00 | 0.60 | 1.00 |
| stock | 0.20 | 0.20 | 0.67 | 0.60 | 0.30 | 1.00 |
| leaf | 0.40 | 0.20 | 1.00 | 0.40 | 0.20 | 1.00 |
| movierec | 0.60 | 0.50 | 1.00 | 0.60 | 0.30 | 0.60 |
| chatbot | 0.40 | 0.30 | 0.75 | 0.20 | 0.10 | 0.25 |
| ecommerce | 0.60 | 0.50 | 0.62 | 0.20 | 0.20 | 0.25 |
| sentiment | 0.80 | 0.70 | 0.88 | 1.00 | 0.60 | 0.75 |
| plate | 0.60 | 0.30 | 1.00 | 0.60 | 0.30 | 1.00 |
| blood | 0.60 | 0.30 | 1.00 | 0.40 | 0.30 | 1.00 |
| rent | 0.60 | 0.30 | 0.75 | 0.20 | 0.20 | 0.50 |
| music | 0.60 | 0.30 | 1.00 | 0.40 | 0.30 | 1.00 |
| medical | 0.80 | 0.40 | 1.00 | 0.60 | 0.30 | 0.75 |
| exam | 0.80 | 0.50 | 0.62 | 0.60 | 0.30 | 0.38 |
| transport | 0.00 | 0.10 | 0.50 | 0.00 | 0.00 | 0.00 |
| jobs | 1.00 | 0.90 | 0.82 | 1.00 | 0.90 | 0.82 |
| summarize | 0.20 | 0.10 | 0.50 | 0.00 | 0.10 | 0.50 |
| parking | 0.20 | 0.20 | 1.00 | 0.20 | 0.10 | 0.50 |
| **mean** | **0.53** | **0.36** | **0.81** | **0.46** | **0.31** | **0.70** |

_Generation results below are from an earlier run (this run was retrieval-only)._
## Generation (same retrieved context for both models)

| Topic | Model | Checker problems | Cited ids outside retrieved set | Faithfulness | Seconds |
|---|---|---|---|---|---|
| hotel | claude | error: Anthropic authentication failed: no API key or authorization credentials were pr | | | |
| hotel | ollama | 3 | none | - | 559 |
| fakenews | claude | error: Anthropic authentication failed: no API key or authorization credentials were pr | | | |
| fakenews | ollama | 0 | none | - | 618 |

System prompt: 3615 chars, shared by both models.
