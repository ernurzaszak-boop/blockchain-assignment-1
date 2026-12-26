# tests.py
from rsa_crypto import decrypt_lm, encrypt_lm, generate_keys_lm  
from signature import sign_synthetic, verify_synthetic  
from blockchain import choose_validator_bot  
from hash import sha256_borrowed  

# 1. RSA textbook test[cite: 5]
assert encrypt_lm(65, (17, 3233)) == 2790  
assert decrypt_lm(2790, (2753, 3233)) == 65  

pub1, priv1 = generate_keys_lm(512)  
pub2, _ = generate_keys_lm(512)  
ct = encrypt_lm("hello blockchain", pub1)  
assert decrypt_lm(ct, priv1) == "hello blockchain"  

# 2. Digital signature: 3 cases[cite: 6]
sig = sign_synthetic("Alice->Bob:30", priv1)  
assert verify_synthetic("Alice->Bob:30", sig, pub1) is True  
assert verify_synthetic("Alice->Bob:99", sig, pub1) is False  
assert verify_synthetic("Alice->Bob:30", sig, pub2) is False  

# 3. 100-block PoS experiment (stakes 50, 30, 20)[cite: 7]
utxo_exp = {  # [AI]
    ("g", 0): {"address": "A", "amount": 50, "locked": True},  # [AI]
    ("g", 1): {"address": "B", "amount": 30, "locked": True},  # [AI]
    ("g", 2): {"address": "C", "amount": 20, "locked": True},  # [AI]
}  # [AI]
counts = {"A": 0, "B": 0, "C": 0}  # [AI]
prev_h = "0" * 64  # [AI]
for b_num in range(1, 101):  # [AI]
    winner = choose_validator_bot(prev_h, b_num, utxo_exp)  # [AI]
    counts[winner] += 1  # [AI]
    prev_h = sha256_borrowed(f"{prev_h}{b_num}{winner}")  # [AI]

print("All tests passed!")  # [AI]
print("100-block PoS experiment (stakes 50/30/20):", counts)  # [AI]