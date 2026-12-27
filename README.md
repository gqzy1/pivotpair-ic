# PivotPair

GenLayer coreference judgments create reciprocal links between contrast pairs with opposite answer orders.

[Contract](https://explorer-studio.genlayer.com/address/0xEFFA6D8Fb60aeC00Ddfb7965AFC3a4034C5f59d1) · [Evidence](evidence.json) · [Source](contract.py)

## Build a balanced pronoun challenge

An author who also controls the answer key can introduce answer-position shortcuts or publish examples that do not actually flip. An importer can consume only reciprocal BALANCED links and take both items together. This balances answer order without trusting the submitter to label either example.

Call `curate(frame, first, second, a, b)`. Try:

```text
curate("The trophy could not fit inside the suitcase because it was too _.",
       "large", "small", "trophy", "suitcase")
curate("The truck could not pass under the bridge because it was too _.",
       "low", "tall", "truck", "bridge")
```

Use one underscore, exactly one standalone *it*, and two single-word candidate names appearing as whitespace-delimited tokens in order. The two replacements must be distinct alphabetic words. Canonical sentence pairs ignore order, case and repeated whitespace for replay detection.

## Protocol

Each validator resolves both sentences independently of the contributor. Both, neither and uncertain share the abstention outcome. A/B distinctions survive normalization, including their order. Any abstention gives AMBIGUOUS. Identical confident labels give INVARIANT. Neither can consume a partner.

AB and BA have separate linked stacks. A new flip either becomes QUEUED or consumes the most recent opposite flip, atomically setting both records to BALANCED with reciprocal partner IDs. Read both again after matching. Keep the lower ID only when enumerating pairs. Pairing uses constant map operations. There is no timeout, fairness guarantee or contributor diversity constraint.

This is public dataset curation, unsuitable for secret test sets. Model agreement can still be wrong. Punctuation variants can evade exact deduplication, and a queued example may wait indefinitely. Review the sentences before downstream use.

## Reproduce and verify

Use Node 24 and Python 3.12. From the repository root:

```sh
npm ci --ignore-scripts
npm test
npm run verify
```

Unit tests use a Python host double with controlled model answers. They exercise protocol invariants, not GenVM. The online verifier checks chain 61999, deployed source bytes, decoded calls, signers, successful final receipts, agreement counts and latest recorded state against Stable Studionet. Public test networks can reset.

For an independent deployment run `npm run exercise` once in a clean checkout. It uses ephemeral test accounts and the simulator faucet, writes run.json and leaves the published address unchanged. Model outputs and network availability can vary. Inspect each receipt if a run stops. Never submit secrets. Inputs are public and adversarial text can mislead models.

Read `size()` for the high-water mark and `inspect(number)` for a JSON string (empty for missing IDs). IDs start at 1. The examples assume an isolated deployment. Consensus compares normalized business facts from independent model runs. Malformed responses or disagreement can prevent final execution.

## Finalized calls

| Call | Transaction prefix | Agree votes |
| --- | --- | ---: |
| [deploy](https://explorer-studio.genlayer.com/transactions/0x1453c2b805cccc337c297c12b3dec7193ab9d4b4873f406f23999505f7877cc0) | 0x1453c2b805… | 3 |
| [curate](https://explorer-studio.genlayer.com/transactions/0x50b9ba8e5163ee72e76a6989fe60f82ece9eca9ee05e6a89f64a3f14293825c3) | 0x50b9ba8e51… | 3 |
| [curate](https://explorer-studio.genlayer.com/transactions/0xd9c1e9ac7a8017c7b74f699c99fa5603b93858cae9873b1cd1fd5417bbf8018d) | 0xd9c1e9ac7a… | 3 |
| [curate](https://explorer-studio.genlayer.com/transactions/0x6187d8b71a89d3705d7b961c69465125cfd989cc3f2c88c42313981e32b867f3) | 0x6187d8b71a… | 4 |
