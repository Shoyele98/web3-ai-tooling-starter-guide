# 03 — Your First Project

You have read what Web3 tooling is, and how AI fits in. Now build something small that actually runs.

This project does not need an API key, a wallet, or any money. It uses sample data, so you can run it safely and learn how the pieces work.

## What you will build

A small Python script that reads a list of sample transactions and prints a plain-English summary:

- How many transactions there were
- Total amount in and out
- The largest transaction

That is the same basic idea as a real dashboard: read data, sort it, summarise it.

## What you need

- Python 3.10 or newer
- A phone or laptop with a terminal, or an online Python runner
- No extra libraries — this uses only Python's built-in tools

Check Python with:
python3 --version

If you see a version number, you are ready.

## Step 1 — Create the example file

In this repo, the example lives at:

examples/summarise_transactions.py

We will add that file next. For now, know what it does:

1. It loads sample transactions from a small list inside the file.
2. It adds up the amounts.
3. It prints a short summary.

No real wallet, no real money, no network call.

## Step 2 — Run it

From the project folder, run:

python3 examples/summarise_transactions.py

You should see something like:

Transactions: 5
Total in: 2.50 ETH
Total out: 1.10 ETH
Largest transaction: 1.20 ETH

Your numbers will match the sample data in the file. If they do not, check that you saved the file exactly as given.

## Step 3 — Change one thing

Try changing one sample amount in the file, then run it again. Watch the summary change.

That is how you learn: change one thing, run it, see what happens.

Try these:
- Add a new transaction to the list
- Change a category from "in" to "out"
- Add a print line that shows the average transaction

## Common problems

python3: command not found
Python is not installed, or it is called python on your system. Try python --version instead.

No such file or directory
You are not in the right folder. Make sure you are in the folder that contains examples/.

The numbers look wrong
Check the sample data. A missing comma or a wrong sign will change the totals.

## What this teaches you

- How to read structured data in Python
- How to add it up and summarise it
- How a dashboard starts — not with a fancy chart, but with a correct total

Once this works, you can swap the sample data for real API data. The summary logic stays the same.

## What to learn next

- Add a second example that reads data from a JSON file
- Try calling a public API that does not need a key
- Write your own one-paragraph summary of what your script does, and add it to this guide
