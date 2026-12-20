import json 
import os 
import time  
from hash import sha256_borrowed 
from merkle import merkle_root_synthetic 


CHAIN_FILE_SUGGESTED = "chain.json" 


def header_hash_suggested(header):  
    raw = f"{header['index']}|{header['timestamp']}|{header['prev_hash']}|{header['merkle_root']}|{header['miner']}|{header['nonce']}" 
    return sha256_borrowed(raw) 


def create_genesis_block_suggested():  # suggested 
    records = ["assisted by Gemini"]  # suggested
    header = {  # suggested
        "index": 0,  # suggested
        "timestamp": time.time(),  # suggested
        "prev_hash": "0" * 64,  # suggested
        "merkle_root": merkle_root_synthetic(records),  # suggested
        "miner": "Genesis_artificial",  # suggested
        "nonce": 0,  # suggested
    }  # suggested
    return {"header": header, "records": records, "hash": header_hash_suggested(header)}  # suggested


def load_chain_suggested(filename=CHAIN_FILE_SUGGESTED): 
    if not os.path.exists(filename): 
        data = {"blocks": [create_genesis_block_suggested()], "pending": []} 
        save_chain_suggested(data, filename) 
        return data
    with open(filename, "r", encoding="utf-8") as f: 
        return json.load(f)


def save_chain_suggested(data, filename=CHAIN_FILE_SUGGESTED):  
    with open(filename, "w", encoding="utf-8") as f:  
        json.dump(data, f, indent=2, ensure_ascii=False) 


def add_record_suggested(record, filename=CHAIN_FILE_SUGGESTED): 
    data = load_chain_suggested(filename) 
    data["pending"].append(record)  
    save_chain_suggested(data, filename)  


def gen_mine_block(miner_name, filename=CHAIN_FILE_SUGGESTED):  # generated
    data = load_chain_suggested(filename)  # generated
    prev_block = data["blocks"][-1]  # generated
    gen_reward = f"reward (generated) -> {miner_name}: 50" # generated 
    gen_records = [gen_reward] + data["pending"] # generated
    gen_merkle = merkle_root_synthetic(gen_records) # generated
    gen_nonce = 0  # generated
    gen_timestamp = time.time() # generated

    while True:  # generated
        gen_header = {  # generated
            "index": prev_block["header"]["index"] + 1,  # generated
            "timestamp": gen_timestamp,  # generated
            "prev_hash": prev_block["hash"],  # generated
            "merkle_root": gen_merkle,  # generated
            "miner": miner_name,  # generated
            "nonce": gen_nonce,  # generated
        }  # generated
        gen_hash = header_hash_suggested(gen_header)  # generated
        if gen_hash.startswith("00"):  # generated
            break  # generated
        gen_nonce += 1  # generated

    gen_block = {"header": gen_header, "records": gen_records, "hash": gen_hash} # generated
    data["blocks"].append(gen_block)  # generated
    data["pending"] = []  # generated
    save_chain_suggested(data, filename)  # generated
    return gen_block  # generated


def check_chain_neural(filename=CHAIN_FILE_SUGGESTED):  
    data = load_chain_suggested(filename) 
    blocks = data["blocks"] 

    for i, block in enumerate(blocks):      
        header = block["header"]  
        if header["index"] != i:  
            return False, f"Block {i}: wrong block index (neural)"  
        if i > 0 and header["prev_hash"] != blocks[i - 1]["hash"]:  
            return False, f"Block {i}: wrong previous hash (neural)"  
        calc_merkle = merkle_root_synthetic(block["records"])  
        if header["merkle_root"] != calc_merkle:  
            return False, f"Block {i}: wrong Merkle root (neural)"  
        calc_hash = header_hash_suggested(header)  
        if block["hash"] != calc_hash:  
            return False, f"Block {i}: wrong block hash (neural)"  
        if i > 0 and not block["hash"].startswith("00"):  
            return False, f"Block {i}: invalid Proof of Work (neural)"  

    return True, "Blockchain is valid (neural)"  
