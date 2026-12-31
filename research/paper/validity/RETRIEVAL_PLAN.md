# Query sensitivity within a single guideline

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FRETRIEVAL_PLAN.md). Please use public evidence only.

The conflict is known. Before scoring, freeze a small factorial query set. Use the English 2025 KDA article, full body JATS paragraphs in document order. No metadata, references or headings added. BM25 k1=1.2, b=.75, positive log IDF, lowercase alphanumeric tokens, one vote per unique term, stable document-order ties. Repeat with b=0, b=1 and a three-paragraph window. Queries cross {EMPA-KIDNEY, empagliflozin, EMPA-KIDNEY empagliflozin}, {kidney, renal}, {risk reduction, primary endpoint, trial eligibility eGFR, composite outcome}. Count exact top passage identities, neither, both and top-five coverage. No numeric terms. Do not infer usage rates or LLM behaviour from a designed query set.
