import random  


def mod_pow_lm(base_lm, exp_lm, mod_lm):  
    result_lm = 1  
    base_lm = base_lm % mod_lm  
    while exp_lm > 0:  
        if exp_lm & 1:  
            result_lm = (result_lm * base_lm) % mod_lm  
        exp_lm >>= 1  
        base_lm = (base_lm * base_lm) % mod_lm  
    return result_lm  


def gcd_lm(a_lm, b_lm):  
    while b_lm != 0:  
        a_lm, b_lm = b_lm, a_lm % b_lm  
    return a_lm  


def extended_gcd_lm(a_lm, b_lm):  
    old_r_lm, r_lm = a_lm, b_lm  
    old_s_lm, s_lm = 1, 0  
    old_t_lm, t_lm = 0, 1  
    while r_lm != 0:  
        q_lm = old_r_lm // r_lm  
        old_r_lm, r_lm = r_lm, old_r_lm - q_lm * r_lm  
        old_s_lm, s_lm = s_lm, old_s_lm - q_lm * s_lm  
        old_t_lm, t_lm = t_lm, old_t_lm - q_lm * t_lm  
    return old_r_lm, old_s_lm, old_t_lm  


def mod_inverse_lm(e_lm, phi_lm):  
    g_lm, x_lm, _ = extended_gcd_lm(e_lm, phi_lm)  
    if g_lm != 1:  
        raise ValueError("Modular inverse does not exist")  
    return x_lm % phi_lm  


def is_prime_lm(n_lm, rounds_lm=20):  
    if n_lm < 2:  
        return False  
    small_primes_lm = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]  
    for p_lm in small_primes_lm:  
        if n_lm == p_lm:  
            return True  
        if n_lm % p_lm == 0:  
            return False  
    d_lm = n_lm - 1  
    s_lm = 0  
    while d_lm % 2 == 0:  
        d_lm //= 2  
        s_lm += 1  
    for _ in range(rounds_lm):  
        a_lm = random.randrange(2, n_lm - 1)  
        x_lm = mod_pow_lm(a_lm, d_lm, n_lm)  
        if x_lm == 1 or x_lm == n_lm - 1:  
            continue  
        for _ in range(s_lm - 1):  
            x_lm = mod_pow_lm(x_lm, 2, n_lm)  
            if x_lm == n_lm - 1:  
                break  
        else:  
            return False  
    return True  


def generate_prime_lm(bits_lm):  
    while True:  
        candidate_lm = random.getrandbits(bits_lm)  
        candidate_lm |= (1 << (bits_lm - 1)) | 1  
        if is_prime_lm(candidate_lm):  
            return candidate_lm  


def generate_keys_lm(bits_lm=512):  
    half_lm = bits_lm // 2  
    p_lm = generate_prime_lm(half_lm)  
    q_lm = generate_prime_lm(half_lm)  
    while q_lm == p_lm:  
        q_lm = generate_prime_lm(half_lm)  
    n_lm = p_lm * q_lm  
    phi_lm = (p_lm - 1) * (q_lm - 1)  
    e_lm = 65537  
    if gcd_lm(e_lm, phi_lm) != 1:  
        e_lm = 3  
        while gcd_lm(e_lm, phi_lm) != 1:  
            e_lm += 2  
    d_lm = mod_inverse_lm(e_lm, phi_lm)  
    return (e_lm, n_lm), (d_lm, n_lm)  


def encrypt_lm(message_lm, public_key_lm):  
    e_lm, n_lm = public_key_lm  
    if isinstance(message_lm, int):  
        if message_lm >= n_lm:  
            raise ValueError("Integer message must be smaller than n")  
        return mod_pow_lm(message_lm, e_lm, n_lm)  
    data_lm = message_lm.encode("utf-8")  
    chunk_size_lm = max(1, (n_lm.bit_length() - 1) // 8)  
    blocks_lm = []  
    for i_lm in range(0, len(data_lm), chunk_size_lm):  
        chunk_lm = data_lm[i_lm:i_lm + chunk_size_lm]  
        m_lm = int.from_bytes(chunk_lm, "big")  
        blocks_lm.append(mod_pow_lm(m_lm, e_lm, n_lm))  
    return blocks_lm  


def decrypt_lm(ciphertext_lm, private_key_lm):  
    d_lm, n_lm = private_key_lm  
    if isinstance(ciphertext_lm, int):  
        return mod_pow_lm(ciphertext_lm, d_lm, n_lm)  
    out_lm = bytearray()  
    for c_lm in ciphertext_lm:  
        m_lm = mod_pow_lm(c_lm, d_lm, n_lm)  
        byte_len_lm = max(1, (m_lm.bit_length() + 7) // 8)  
        out_lm.extend(m_lm.to_bytes(byte_len_lm, "big"))  
    return out_lm.decode("utf-8", errors="replace")  