import re


CATEGORY_RULES = {
    "Groceries": [r"d-?mart", r"reliance fresh", r"grocery", r"vegetable", r"supermart"],
    "Food & Dining": [r"swiggy", r"zomato", r"restaurant", r"cafe", r"coffee", r"lunch", r"dinner"],
    "Transport": [r"uber", r"ola", r"metro", r"fuel", r"petrol", r"diesel", r"bus", r"ride"],
    "Bills & Utilities": [r"electricity", r"water", r"wifi", r"broadband", r"mobile recharge", r"dth"],
    "Shopping": [r"amazon", r"flipkart", r"myntra", r"ajio", r"order", r"clothing"],
    "Entertainment": [r"netflix", r"prime", r"spotify", r"cinema", r"bookmyshow", r"movie"],
    "Education": [r"course", r"book", r"certification", r"tuition", r"exam"],
    "Health": [r"pharmacy", r"doctor", r"medicine", r"health", r"hospital"],
    "Rent": [r"rent", r"hostel", r"apartment"],
    "Savings": [r"sip", r"emergency fund", r"recurring deposit", r"savings"],
    "Income": [r"salary", r"payout", r"refund", r"reimbursement"],
}


def classify_transaction(description: str, amount: float) -> str:
    if amount > 0:
        return "Income"

    text = str(description).lower()
    for category, patterns in CATEGORY_RULES.items():
        if any(re.search(pattern, text) for pattern in patterns):
            return category
    return "Uncategorized"
