# Sample transactions only - no real wallet, no real money.
transactions = [
    {"direction": "in", "amount": 1.20, "label": "payment received"},
    {"direction": "in", "amount": 0.80, "label": "payment received"},
    {"direction": "in", "amount": 0.50, "label": "refund"},
    {"direction": "out", "amount": 0.70, "label": "payment sent"},
    {"direction": "out", "amount": 0.40, "label": "fee"},
]

total_in = sum(t["amount"] for t in transactions if t["direction"] == "in")
total_out = sum(t["amount"] for t in transactions if t["direction"] == "out")
largest = max(t["amount"] for t in transactions)

print(f"Transactions: {len(transactions)}")
print(f"Total in: {total_in:.2f} ETH")
print(f"Total out: {total_out:.2f} ETH")
print(f"Largest transaction: {largest:.2f} ETH")
