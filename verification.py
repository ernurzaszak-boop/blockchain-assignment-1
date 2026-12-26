import json  
from blockchain import choose_validator_bot, header_hash_bot  
from merkle import merkle_root_synthetic  
from signature import verify_synthetic  
from transactions import gen_compute_tx_id, gen_validate_tx  
from wallet import address_to_key_artificial  


def check_block_header_llm(i_llm, block_llm, prev_block_llm):  
    header_llm = block_llm["header"]  
    if header_llm["index"] != i_llm:  
        return False, f"Block {i_llm}: wrong block index (llm)"  
    if i_llm > 0 and header_llm["prev_hash"] != prev_block_llm["hash"]:  
        return False, f"Block {i_llm}: wrong previous hash (llm)"  

    calc_merkle_llm = merkle_root_synthetic(  
        [json.dumps(t, sort_keys=True) for t in block_llm["transactions"]]  
    )  
    if header_llm["merkle_root"] != calc_merkle_llm:  
        return False, f"Block {i_llm}: wrong Merkle root (llm)"  

    calc_hash_llm = header_hash_bot(header_llm)  
    if block_llm["hash"] != calc_hash_llm:  
        return False, f"Block {i_llm}: wrong block hash (llm)"  
    return True, "OK"  


def check_block_validator_llm(i_llm, block_llm, prev_block_llm, utxo_before_llm):  
    if i_llm == 0:  
        return True, "OK"  
    header_llm = block_llm["header"]  
    expected_val_llm = choose_validator_bot(prev_block_llm["hash"], i_llm, utxo_before_llm)  
    if header_llm["validator"] != expected_val_llm:  
        return False, f"Block {i_llm}: wrong validator (llm)"  

    try:  
        sig_int_llm = int(header_llm["signature"], 16)  
        pub_llm = address_to_key_artificial(header_llm["validator"])  
    except Exception:  
        return False, f"Block {i_llm}: invalid block signature format (llm)"  

    if not verify_synthetic(block_llm["hash"], sig_int_llm, pub_llm):  
        return False, f"Block {i_llm}: wrong block signature (llm)"  
    return True, "OK"  


def check_tx_valid_llm(i_llm, tx_llm, utxo_llm):  
    if tx_llm["id"] != gen_compute_tx_id(tx_llm):  
        return False, f"Block {i_llm}: transaction ID mismatch (llm)"  

    ok_llm, reason_llm = gen_validate_tx(tx_llm, utxo_llm)  
    if not ok_llm:  
        return False, f"Block {i_llm}: {reason_llm} (llm)"  
    return True, "OK"  


def check_faucet_and_reward_llm(i_llm, tx_llm, starting_val_llm, faucet_counts_llm):  # llm
    if tx_llm["type"] == "faucet":  # llm
        recv_llm = tx_llm["outputs"][0]["address"]  # llm
        if recv_llm == starting_val_llm:  # llm
            return False, f"Block {i_llm}: starting validator cannot receive faucet (llm)", 0  # llm
        if tx_llm["outputs"][0]["amount"] != 100:  # llm
            return False, f"Block {i_llm}: faucet amount must be 100 (llm)", 0  # llm
        faucet_counts_llm[recv_llm] = faucet_counts_llm.get(recv_llm, 0) + 1  # llm
        if faucet_counts_llm[recv_llm] > 1:  # llm
            return False, f"Block {i_llm}: duplicate faucet for account (llm)", 0  # llm
        return True, "OK", 0  # llm

    if tx_llm["type"] == "reward":  # llm
        if i_llm == 0 or tx_llm["outputs"][0]["amount"] != 10:  # llm
            return False, f"Block {i_llm}: invalid reward transaction (llm)", 0  # llm
        return True, "OK", 1  # llm

    return True, "OK", 0  # llm


def check_total_coins_llm(utxo_llm, faucet_counts_llm, blocks_count_llm):  
    total_coins_llm = sum(o["amount"] for o in utxo_llm.values())  
    expected_coins_llm = 50 + 100 * len(faucet_counts_llm) + 10 * (blocks_count_llm - 1)  
    if total_coins_llm != expected_coins_llm:  
        return False, f"Total coins mismatch: got {total_coins_llm}, expected {expected_coins_llm} (llm)"  
    return True, "OK"  


def check_full_chain_llm(data_llm):  # llm
    blocks_llm = data_llm["blocks"]  # llm
    if not blocks_llm:  # llm
        return False, "Block 0: empty chain (llm)"  # llm

    utxo_llm = {}  # llm
    faucet_counts_llm = {}  # llm
    starting_val_llm = data_llm.get("starting_validator")  # llm

    for i_llm, block_llm in enumerate(blocks_llm):  # llm
        prev_block_llm = blocks_llm[i_llm - 1] if i_llm > 0 else None  # llm

        ok_llm, msg_llm = check_block_header_llm(i_llm, block_llm, prev_block_llm)  # llm
        if not ok_llm:  # llm
            return False, msg_llm  # llm

        ok_llm, msg_llm = check_block_validator_llm(i_llm, block_llm, prev_block_llm, utxo_llm)  # llm
        if not ok_llm:  # llm
            return False, msg_llm  # llm

        reward_count_llm = 0  # llm
        for tx_llm in block_llm["transactions"]:  # llm
            ok_llm, msg_llm = check_tx_valid_llm(i_llm, tx_llm, utxo_llm)  # llm
            if not ok_llm:  # llm
                return False, msg_llm  # llm

            ok_llm, msg_llm, r_inc_llm = check_faucet_and_reward_llm(  # llm
                i_llm, tx_llm, starting_val_llm, faucet_counts_llm  # llm
            )  # llm
            if not ok_llm:  # llm
                return False, msg_llm  # llm
            reward_count_llm += r_inc_llm  # llm

            for inp_llm in tx_llm["inputs"]:  # llm
                utxo_llm.pop((inp_llm["tx_id"], inp_llm["out_index"]), None)  # llm
            for idx_llm, out_llm in enumerate(tx_llm["outputs"]):  # llm
                utxo_llm[(tx_llm["id"], idx_llm)] = {  # llm
                    "address": out_llm["address"],  # llm
                    "amount": out_llm["amount"],  # llm
                    "locked": out_llm.get("locked", False),  # llm
                }  # llm

        if i_llm > 0 and reward_count_llm != 1:  # llm
            return False, f"Block {i_llm}: must have exactly one reward transaction (llm)"  # llm

    ok_llm, msg_llm = check_total_coins_llm(utxo_llm, faucet_counts_llm, len(blocks_llm))  # llm
    if not ok_llm:  # llm
        return False, msg_llm  # llm

    return True, "Blockchain is valid (llm)"  # llm