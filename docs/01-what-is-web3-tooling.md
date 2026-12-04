# 01 — What Is Web3 Tooling?

Web3 tooling is the set of tools developers use to build apps that talk to a blockchain.

You do not need to understand everything about blockchains to start. You need to understand the pieces, and how they fit together.

## Web3 in one paragraph

In a normal web app, your app talks to a server owned by a company. That server stores the data.

In a Web3 app, your app talks to a blockchain network instead. The network is shared, no single company owns it, and the important data and rules live on that network.

Tooling is what makes that practical to build with.

## The 5 main pieces

### 1. The blockchain network
This is where the data and rules live. Examples are Ethereum, Solana, and Polygon.

Think of it as a shared database that many computers keep in sync.

### 2. A wallet
A wallet is how a user proves who they are and approves actions, like sending a transaction.

It holds their keys. It does not hold their coins in the way a physical wallet holds cash — the coins live on the network, and the wallet proves ownership.

### 3. Smart contracts
A smart contract is a small program that lives on the blockchain. It runs the same way for everyone, and no one can quietly change it after it is deployed.

Example: a contract that says "if X pays Y, then release Z."

You do not need to write one to start learning. You need to know what they do.

### 4. APIs and SDKs
An API or SDK is the bridge between your normal code and the blockchain.

Instead of talking to the network directly, your app calls a library. For example, in Python or TypeScript you might call a function to read a balance, instead of building that request from scratch.

This is the part I work with most — building SDKs, APIs, and data integrations so other apps can use Web3 data more easily.

### 5. Indexers and dashboards
Blockchains store a lot of raw data. An indexer reads it, organises it, and makes it searchable.

A dashboard then shows that data in a useful way — balances, transactions, activity over time. This is how teams monitor what is happening without reading raw blockchain data by hand.

## How they fit together

A simple flow looks like this:

1. A user opens your app and connects their wallet.
2. Your app uses an SDK to ask the blockchain for data.
3. If the user takes an action, your app asks the smart contract to run it.
4. The wallet asks the user to approve it.
5. An indexer picks up the result, and your dashboard shows it.

You do not need all five pieces for a first project. Start with reading data, then add the rest.

## What Web3 tooling is not

- It is not a way to get rich quickly.
- It is not magic. It is normal software, with extra steps for security and ownership.
- It is not only about coins and trading. It is also about apps, data, and automation.

## Common beginner mistakes

1. Trying to learn everything at once — start with one piece.
2. Copying code without understanding what it approves in the wallet.
3. Skipping the basics of APIs and data — most Web3 work is still normal API work.
4. Building a smart contract before you need one.

## What to learn next

Next guide: `02-how-ai-fits-in.md` — how AI, APIs, and automation fit into this picture.
