# Financial Chatbot: Documentation

## Overview
A simple rule-based chatbot (prototype) that answers predefined financial questions about
**Microsoft, Tesla and Apple** for 2023-2025. The data comes from the companies' 10-K filings
(SEC EDGAR), collected and analyzed in Task 1 with pandas. All amounts are in USD.

## How it works
1. The user's question is converted to lowercase and cleaned.
2. The bot looks for a **company name** (Microsoft / Tesla / Apple) and an optional **year** (2023-2025, default 2025).
3. `if / elif / else` statements match keywords in the question to one of the predefined queries.
4. The bot calculates the answer from the stored data and returns a sentence.

## Predefined queries
| # | Example question | What it returns |
|---|------------------|-----------------|
| 1 | What is the total revenue of Apple? | Total revenue for the year |
| 2 | How has net income changed over the last year for Tesla? | Increase/decrease in net income, 2024 vs 2025 |
| 3 | What is the profit margin of Microsoft? | Net income / revenue (%) |
| 4 | What is the debt ratio of Tesla? | Total liabilities / total assets |
| 5 | What is the operating cash flow of Apple in 2024? | Cash flow from operating activities |

Type `help` to see these examples inside the chatbot.

## How to run
```
python chatbot.py
```
Type a question and press Enter. Type `exit` to quit. Run `python test_chatbot.py` to reproduce the test results.

## Test results
See `test_results.txt`. All 5 predefined queries returned correct answers, checked against the Task 1 analysis
(for example Tesla net income -46.1% in 2025 and Microsoft profit margin 36.1%).
Unsupported questions and questions without a company name return a polite fallback message.

## Limitations
- Only **5 query types** and **3 companies** are supported; anything else returns a fallback message.
- It uses **keyword matching**, not real language understanding, so unusual wording may not be recognized.
- Data is **hard-coded** for 2023-2025 and does not update automatically.
- The net income change query only compares 2025 with 2024.
- No memory of earlier questions in the conversation.

## Future improvements
- Use an NLP model or an LLM for flexible question understanding.
- Load data directly from the CSV / SEC filings and cover more companies and metrics.
- Add comparison questions ("Who has the higher margin, Apple or Microsoft?") and a web interface (Flask).
