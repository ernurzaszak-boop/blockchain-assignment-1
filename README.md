# Blockchain Technologies 1: Assignment 2

> **Warning: Learning project only.**  
> This code is simplified and has not been audited. Keys are small and the program must never be used for real data or real money.

## Files containing machine-generated code
The following files contain code generated or assisted by Gemini:
- `hash.py` (imported from Assignment 1)
- `merkle.py` (imported from Assignment 1)
- `rsa_crypto.py` (`_lm`, `# from model`)
- `signature.py` (`_synthetic`, `# synthetic`)
- `wallet.py` (`_artificial`, `# artificial`)
- `transactions.py` (`gen_`, `# generated`)
- `blockchain.py` (`_bot`, `# bot`)
- `verification.py` (`check..._llm`, `# llm`)
- `main.py` (`va_`, `# assistant`)
- `tests.py` (`# [AI]`)

## Project Structure
- `hash.py` — custom SHA-256 hash function imported from Assignment 1 (no cryptographic libraries).
- `merkle.py` — Merkle tree root calculation, proof generation, and proof verification imported from Assignment 1.
- `rsa_crypto.py` — 512-bit RSA asymmetric encryption implemented from scratch (modular exponentiation, Euclidean algorithm, Miller–Rabin primality test).
- `signature.py` — digital signature (`sign` and `verify`) importing `sha256_borrowed` from `hash.py` and `mod_pow_lm` from `rsa_crypto.py`.
- `wallet.py` — account creation and local wallet storage (`wallet_artificial.json`, excluded from Git via `.gitignore`) with UTXO-based balance calculation (`available` and `locked`).
- `transactions.py` — transaction structure (`genesis`, `faucet`, `reward`, `transfer`, `stake`, `unstake`), signing payload, UTXO builder, and all 8 validation/rejection rules.
- `blockchain.py` — Proof of Stake block creation, deterministic validator selection weighted by locked stake, block signing, and shared JSON storage (`chain_v2.json`).
- `verification.py` — full chain and UTXO verification split into separate checks (headers, validator selection & signature, transaction rules, faucet/reward rules, and total coin supply).
- `main.py` — console client and explorer supporting accounts, balances, transfers, staking/unstaking, block creation, verification, block inspection, and transaction search by ID.
- `tests.py` — tests verifying RSA textbook example, 3 digital signature cases, and a 100-block Proof of Stake distribution experiment.
- `PROMPTS.md` — log of prompts used during the assignment.

## Asymmetric Algorithm
**RSA** (512-bit modulus $n$ in Python) implemented from scratch using only standard integer arithmetic and bit operations, without `pow(a, b, m)`, `math.gcd`, `hashlib`, or other cryptographic/blockchain libraries.

## Known Limits
- Small key size (512-bit RSA) is not secure for real-world use.
- Hashing modulo $n$ ($h \bmod n$) reduces the effective hash range when $h \ge n$ (especially in 64-bit versions).
- No real peer-to-peer network — multiple clients synchronize locally through the shared `chain_v2.json` file.
- No graphical interface or smart contracts.

## How to Run
Run tests and the 100-block Proof of Stake experiment:

```bash
py tests.py