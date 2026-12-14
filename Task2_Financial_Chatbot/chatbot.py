"""
Simple rule-based Financial Chatbot (prototype)
Data: 10-K filings of Microsoft, Tesla and Apple (2023-2025), USD millions.
"""

# ---------- Data (from Task 1 analysis) ----------
# order: revenue, net income, total assets, total liabilities, operating cash flow
DATA = {
    "microsoft": {2023: (211915, 72361, 411976, 205753, 87582),
                  2024: (245122, 88136, 512163, 243686, 118548),
                  2025: (281724, 101832, 619003, 275524, 136162)},
    "tesla":     {2023: (96773, 14974, 106618, 43009, 13256),
                  2024: (97690, 7153, 122070, 48390, 14923),
                  2025: (94827, 3855, 137806, 54941, 14747)},
    "apple":     {2023: (383285, 96995, 352583, 290437, 110543),
                  2024: (391035, 93736, 364980, 308030, 118254),
                  2025: (416161, 112010, 359241, 285508, 111482)},
}
REV, NI, TA, TL, CF = range(5)
LATEST, PREVIOUS = 2025, 2024


def billions(x):
    return f"${x / 1000:,.1f}B"


def find_company(text):
    for name in DATA:
        if name in text:
            return name
    return None


def find_year(text):
    for y in (2023, 2024, 2025):
        if str(y) in text:
            return y
    return LATEST


def simple_chatbot(user_query):
    q = user_query.lower().strip().rstrip("?.! ")
    company = find_company(q)
    year = find_year(q)

    if q in ("help", "hi", "hello"):
        return ("I can answer 5 types of questions about Microsoft, Tesla and Apple (2023-2025):\n"
                "  1. What is the total revenue of <company>?\n"
                "  2. How has net income changed over the last year for <company>?\n"
                "  3. What is the profit margin of <company>?\n"
                "  4. What is the debt ratio of <company>?\n"
                "  5. What is the operating cash flow of <company>?\n"
                "You can add a year (2023/2024/2025). Default year is 2025.")

    if company is None:
        return "Please mention a company: Microsoft, Tesla or Apple. Type 'help' to see examples."

    d = DATA[company]
    name = company.capitalize()

    if "revenue" in q:
        return f"{name}'s total revenue in {year} was {billions(d[year][REV])}."

    elif "net income" in q and ("change" in q or "changed" in q or "last year" in q):
        new, old = d[LATEST][NI], d[PREVIOUS][NI]
        pct = (new - old) / old * 100
        word = "increased" if new > old else "decreased"
        return (f"{name}'s net income has {word} by {billions(abs(new - old))} "
                f"({abs(pct):.1f}%) over the last year, from {billions(old)} in {PREVIOUS} "
                f"to {billions(new)} in {LATEST}.")

    elif "profit margin" in q or "margin" in q:
        m = d[year][NI] / d[year][REV] * 100
        return f"{name}'s profit margin in {year} was {m:.1f}%."

    elif "debt" in q:
        r = d[year][TL] / d[year][TA]
        return f"{name}'s debt ratio (liabilities / assets) in {year} was {r:.2f}."

    elif "cash flow" in q:
        return f"{name}'s operating cash flow in {year} was {billions(d[year][CF])}."

    else:
        return "Sorry, I can only provide information on predefined queries. Type 'help' to see them."


if __name__ == "__main__":
    print("Financial Chatbot (type 'help' for examples, 'exit' to quit)")
    while True:
        try:
            text = input("\nYou: ")
        except EOFError:
            break
        if text.strip().lower() in ("exit", "quit"):
            print("Bot: Goodbye!")
            break
        print("Bot:", simple_chatbot(text))