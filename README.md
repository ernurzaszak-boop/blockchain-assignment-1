# Blockchain Technologies 1: Assignment 1

> **Warning: Learning project only.**  
> This code is simplified and has not been audited. Never use it for real data or real money.

## Files containing machine-generated code
The following files contain code generated or assisted by Gemini:
- `hash.py`
- `merkle.py`
- `blockchain.py`
- `main.py`
- `tests.py`

## Project Structure
- `hash.py` — custom SHA-256 hash function implemented from scratch (no cryptographic libraries).
- `merkle.py` — Merkle tree root calculation, proof generation, and proof verification. Imports `sha256_borrowed` from `hash.py`.
- `blockchain.py` — blocks, genesis block, shared JSON storage (`chain.json`), Proof of Work mining (target prefix `00`), and full chain verification.
- `main.py` — console client supporting multiple simultaneous instances sharing the same `chain.json` file.
- `tests.py` — tests verifying SHA-256 test vectors, avalanche effect, and Merkle roots.
- `PROMPTS.md` — log of prompts used during the assignment.

## Hash Algorithm
**SHA-256** implemented manually using only standard bitwise operations, loops, lists, and integers (without `hashlib` or any other cryptographic/blockchain libraries).

## Merkle Tree Implementation
The Merkle tree code (`merkle.py`) was written with AI assistance (Gemini).

## How to Run
Run two or more console clients in separate terminal windows pointing to the same folder (`chain.json` is created automatically and reloaded before every command):

```bash
python main.py Miner1_artificial
python main.py Miner2_artificial
