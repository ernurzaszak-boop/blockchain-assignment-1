import sys 
from blockchain import ( 
    CHAIN_FILE_SUGGESTED, 
    add_record_suggested, 
    check_chain_neural, 
    gen_mine_block, 
    load_chain_suggested, 
) 
from merkle import merkle_proof_synthetic, verify_merkle_proof_synthetic  # auto


def auto_print_menu(miner_name, blocks_count): 
    print("=== My Blockchain ===   author: Yernur Zhassyuzak   interface: automatic") 
    print(f"Miner: {miner_name} | file: {CHAIN_FILE_SUGGESTED} | blocks: {blocks_count}") 
    print("1. Add a record") 
    print("2. Show waiting records") 
    print("3. Mine") 
    print("4. Verify") 
    print("5. Show blocks and block details") 
    print("6. Check a record with a Merkle proof") 
    print("0. Exit") 


def auto_read_number(prompt): 
    text = input(prompt).strip() 
    return int(text) if text.isdecimal() else -1 


def auto_run_client(): # auto
    if len(sys.argv) > 1: # auto
        miner_name = sys.argv[1] # auto
    else: # auto
        miner_name = input("Enter miner name: ").strip() or "Miner1_artificial" # auto

    while True: # auto
        data = load_chain_suggested() # auto
        auto_print_menu(miner_name, len(data["blocks"])) # auto
        choice = input("Choose action: ").strip() # auto

        if choice == "1": # auto
            rec = input("Enter record (e.g. Alice -> Bob: 30): ").strip() # auto
            if rec: # auto
                add_record_suggested(rec) # auto
                print("Record added.") # auto

        elif choice == "2": # auto
            data = load_chain_suggested() # auto
            if not data["pending"]: # auto
                print("No waiting records.") # auto
            else: # auto
                for idx, r in enumerate(data["pending"]): # auto
                    print(f"  [{idx}] {r}") # auto

        elif choice == "3": # auto
            block = gen_mine_block(miner_name) # auto
            print(f"Mined block #{block['header']['index']}") # auto
            print(f"  Records count: {len(block['records'])}") # auto
            print(f"  Merkle root:   {block['header']['merkle_root']}") # auto
            print(f"  Nonce:         {block['header']['nonce']}") # auto
            print(f"  Block hash:    {block['hash']}") # auto

        elif choice == "4": # auto
            ok, msg = check_chain_neural() # auto
            print(msg) # auto

        elif choice == "5": # auto
            data = load_chain_suggested() # auto
            for b in data["blocks"]: # auto
                h = b["header"] # auto
                print(f"\nBlock #{h['index']} | Miner: {h['miner']} | Nonce: {h['nonce']}") # auto
                print(f"  Prev hash:   {h['prev_hash']}") # auto
                print(f"  Merkle root: {h['merkle_root']}") # auto
                print(f"  Hash:        {b['hash']}") # auto
                print(f"  Records ({len(b['records'])}): {b['records']}")  # auto
                

        elif choice == "6":  # auto
            data = load_chain_suggested()  # auto
            b_idx = auto_read_number("Block number: ")  # auto
            if 0 <= b_idx < len(data["blocks"]):  # auto
                block = data["blocks"][b_idx]  # auto
                for i, r in enumerate(block["records"]):  # auto
                    print(f"  [{i}] {r}")  # auto
                r_idx = auto_read_number("Record index: ")  # auto
                if 0 <= r_idx < len(block["records"]):  # auto
                    rec = block["records"][r_idx]  # auto
                    proof = merkle_proof_synthetic(block["records"], r_idx)  # auto
                    valid = verify_merkle_proof_synthetic(rec, proof, block["header"]["merkle_root"])  # auto
                    print(f"Proof: {proof}")  # auto
                    print(f"Belongs to block: {valid}")  # auto
                else:  # auto
                    print("Invalid record index.")  # auto
            else:  # auto
                print("Invalid block number.")  # auto

        elif choice == "0":  # auto
            break  # auto
        else:  # auto
            print("Unknown option.")  # auto


if __name__ == "__main__":  
    auto_run_client()  
