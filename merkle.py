from hash import sha256_borrowed 


def merkle_root_synthetic(records):  
    if not records:  
        return sha256_borrowed("") 
    level = [sha256_borrowed(r) for r in records]  
    while len(level) > 1: 
        if len(level) % 2 == 1:  
            level.append(level[-1]) 
        next_level = []  
        for i in range(0, len(level), 2):  
            next_level.append(sha256_borrowed(level[i] + level[i + 1])) 
        level = next_level 
    return level[0]  



def merkle_proof_synthetic(records, index): # synthetic 
    if index < 0 or index >= len(records):  # synthetic
        return []  # synthetic
    proof = []  # synthetic
    level = [sha256_borrowed(r) for r in records]  # synthetic
    idx = index  # synthetic
    while len(level) > 1:  # synthetic
        if len(level) % 2 == 1:  # synthetic
            level.append(level[-1])  # synthetic
        if idx % 2 == 0:  # synthetic
            sibling = level[idx + 1]  # synthetic
            proof.append(("right", sibling))  # synthetic
        else:  # synthetic
            sibling = level[idx - 1]  # synthetic
            proof.append(("left", sibling))  # synthetic
        next_level = []  # synthetic
        for i in range(0, len(level), 2):  # synthetic
            next_level.append(sha256_borrowed(level[i] + level[i + 1]))  # synthetic
        level = next_level  # synthetic
        idx //= 2  # synthetic
    return proof  # synthetic


def verify_merkle_proof_synthetic(record, proof, root):  
    current = sha256_borrowed(record) 
    for side, sibling in proof:  
        if side == "left": 
            current = sha256_borrowed(sibling + current)  
        else:  
            current = sha256_borrowed(current + sibling) 
    return current == root  
