from hash import sha256_borrowed  
from rsa_crypto import mod_pow_lm  


def sign_synthetic(message_synthetic, private_key_synthetic):  
    d_synthetic, n_synthetic = private_key_synthetic  
    h_synthetic = int(sha256_borrowed(message_synthetic), 16) % n_synthetic  
    return mod_pow_lm(h_synthetic, d_synthetic, n_synthetic)  


def verify_synthetic(message_synthetic, signature_synthetic, public_key_synthetic):  
    e_synthetic, n_synthetic = public_key_synthetic  
    h_synthetic = int(sha256_borrowed(message_synthetic), 16) % n_synthetic  
    recovered_synthetic = mod_pow_lm(signature_synthetic, e_synthetic, n_synthetic)  
    return recovered_synthetic == h_synthetic  