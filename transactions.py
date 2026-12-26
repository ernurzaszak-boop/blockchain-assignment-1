import json  
import time  
from hash import sha256_borrowed  
from signature import sign_synthetic, verify_synthetic  
from wallet import address_to_key_artificial  


def gen_signing_payload(tx):  
    input_refs = [[inp["tx_id"], inp["out_index"]] for inp in tx["inputs"]]  
    payload = {  
        "type": tx["type"],  
        "inputs": input_refs,  
        "outputs": tx["outputs"],  
        "note": tx["note"],  
    }  
    return json.dumps(payload, sort_keys=True, ensure_ascii=False)  


def gen_compute_tx_id(tx):  
    input_refs = [[inp["tx_id"], inp["out_index"]] for inp in tx["inputs"]]  
    body = {  
        "type": tx["type"],  
        "inputs": input_refs,  
        "outputs": tx["outputs"],  
        "note": tx["note"],  
        "timestamp": tx["timestamp"],  
    }  
    return sha256_borrowed(json.dumps(body, sort_keys=True, ensure_ascii=False))  


def gen_create_system_tx(tx_type, address, amount, locked=False, note=""):  
    tx = {  
        "id": "",  
        "type": tx_type,  
        "inputs": [],  
        "outputs": [{"address": address, "amount": amount, "locked": locked}],  
        "note": note,  
        "timestamp": time.time(),  
    }  
    tx["id"] = gen_compute_tx_id(tx)  
    return tx  


def gen_create_user_tx(tx_type, sender_addr, sender_priv, inputs_refs, outputs, note="machine-made"):  
    tx = {  
        "id": "",  
        "type": tx_type,  
        "inputs": [{"tx_id": r[0], "out_index": r[1], "signature": ""} for r in inputs_refs],  
        "outputs": outputs,  
        "note": note,  
        "timestamp": time.time(),  
    }  
    payload = gen_signing_payload(tx)  
    sig_hex = hex(sign_synthetic(payload, sender_priv))[2:]  
    for inp in tx["inputs"]:  
        inp["signature"] = sig_hex  
    tx["id"] = gen_compute_tx_id(tx)  
    return tx  


def gen_build_utxo(blocks):  
    utxo = {}  
    for block in blocks:  
        for tx in block["transactions"]:  
            for inp in tx["inputs"]:  
                utxo.pop((inp["tx_id"], inp["out_index"]), None)  
            for idx, out in enumerate(tx["outputs"]):  
                utxo[(tx["id"], idx)] = {  
                    "address": out["address"],  
                    "amount": out["amount"],  
                    "locked": out.get("locked", False),  
                }  
    return utxo  


def gen_validate_tx(tx, utxo, pending_txs=None, expected_sender=None):  # generated
    pending_txs = pending_txs or []  # generated
    tx_type = tx["type"]  # generated

    for out in tx["outputs"]:  # generated
        amt = out["amount"]  # generated
        if not isinstance(amt, int) or isinstance(amt, bool) or amt <= 0:  # generated
            return False, "Amount must be a positive whole number"  # generated

    if tx_type in ("faucet", "reward", "genesis"):  # generated
        return True, "OK"  # generated

    if not tx["inputs"]:  # generated
        return False, "User transaction must have at least one input"  # generated

    seen_in_tx = set()  # generated
    pending_used = set()  # generated
    for ptx in pending_txs:  # generated
        for pinp in ptx["inputs"]:  # generated
            pending_used.add((pinp["tx_id"], pinp["out_index"]))  # generated

    input_sum = 0  # generated
    owner_addr = expected_sender  # generated
    payload = gen_signing_payload(tx)  # generated
    unstaked_locked_amount = 0  # generated

    for inp in tx["inputs"]:  # generated
        ref = (inp["tx_id"], inp["out_index"])  # generated
        if ref in seen_in_tx:  # generated
            return False, f"Double spend inside transaction: {ref}"  # generated
        if ref in pending_used:  # generated
            return False, f"Output already used in pending transaction: {ref}"  # generated
        seen_in_tx.add(ref)  # generated

        if ref not in utxo:  # generated
            return False, f"Input does not exist or is already spent: {ref}"  # generated

        utxo_out = utxo[ref]  # generated
        if owner_addr is None:  # generated
            owner_addr = utxo_out["address"]  # generated
        if utxo_out["address"] != owner_addr:  # generated
            return False, "Input does not belong to the sender"  # generated

        if tx_type in ("transfer", "stake") and utxo_out.get("locked", False):  # generated
            return False, "Cannot spend locked output in transfer or stake"  # generated

        if tx_type == "unstake" and utxo_out.get("locked", False):  # generated
            unstaked_locked_amount += utxo_out["amount"]  # generated

        try:  # generated
            sig_int = int(inp["signature"], 16)  # generated
            pub_key = address_to_key_artificial(utxo_out["address"])  # generated
        except Exception:  # generated
            return False, "Wrong signature format"  # generated

        if not verify_synthetic(payload, sig_int, pub_key):  # generated
            return False, "Wrong signature"  # generated

        input_sum += utxo_out["amount"]  # generated

    output_sum = sum(out["amount"] for out in tx["outputs"])  # generated
    if input_sum != output_sum:  # generated
        return False, f"Input sum ({input_sum}) does not equal output sum ({output_sum})"  # generated

    if tx_type == "unstake":  # generated
        total_locked = sum(o["amount"] for o in utxo.values() if o.get("locked", False))  # generated
        if total_locked - unstaked_locked_amount <= 0:  # generated
            return False, "Unstake would leave no locked coins in the system"  # generated

    return True, "OK"  # generated