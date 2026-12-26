import json  
import os  
import time  
from hash import sha256_borrowed  
from merkle import merkle_root_synthetic  
from signature import sign_synthetic  
from transactions import gen_build_utxo, gen_create_system_tx, gen_validate_tx  
from wallet import get_private_key_artificial  

CHAIN_FILE_BOT = "chain_v2.json"  


def header_hash_bot(header_bot):  
    raw_bot = (  
        f"{header_bot['index']}|{header_bot['timestamp']}|"  
        f"{header_bot['prev_hash']}|{header_bot['merkle_root']}|"  
        f"{header_bot['validator']}"  
    )  
    return sha256_borrowed(raw_bot)  


def get_stakes_bot(utxo_bot):  
    stakes_bot = {}  
    for out_bot in utxo_bot.values():  
        if out_bot.get("locked", False):  
            addr_bot = out_bot["address"]  
            stakes_bot[addr_bot] = stakes_bot.get(addr_bot, 0) + out_bot["amount"]  
    return stakes_bot  


def choose_validator_bot(prev_hash_bot, block_num_bot, utxo_bot):  
    stakes_bot = get_stakes_bot(utxo_bot)  
    total_stake_bot = sum(stakes_bot.values())  
    if total_stake_bot <= 0:  
        return None  
    seed_bot = int(sha256_borrowed(f"{prev_hash_bot}{block_num_bot}"), 16)  
    ticket_bot = seed_bot % total_stake_bot  
    running_bot = 0  
    for addr_bot in sorted(stakes_bot.keys()):  
        running_bot += stakes_bot[addr_bot]  
        if running_bot > ticket_bot:  
            return addr_bot  
    return None  


def create_genesis_block_bot(genesis_name_bot, genesis_addr_bot):  
    gen_tx_bot = gen_create_system_tx(  
        "genesis", genesis_addr_bot, 50, locked=True, note="Genesis stake"  
    )  
    txs_bot = [gen_tx_bot]  
    merkle_bot = merkle_root_synthetic([json.dumps(t, sort_keys=True) for t in txs_bot])  
    header_bot = {  
        "index": 0,  
        "timestamp": time.time(),  
        "prev_hash": "0" * 64,  
        "merkle_root": merkle_bot,  
        "validator": genesis_addr_bot,  
        "signature": "",  
    }  
    return {  
        "header": header_bot,  
        "transactions": txs_bot,  
        "hash": header_hash_bot(header_bot),  
    }  


def init_chain_bot(genesis_name_bot, genesis_addr_bot, filename_bot=CHAIN_FILE_BOT):  
    data_bot = {  
        "blocks": [create_genesis_block_bot(genesis_name_bot, genesis_addr_bot)],  
        "pending": [],  
        "accounts": {genesis_addr_bot: genesis_name_bot},  
        "starting_validator": genesis_addr_bot,  
    }  
    save_chain_bot(data_bot, filename_bot)  
    return data_bot  


def load_chain_bot(filename_bot=CHAIN_FILE_BOT):  
    if not os.path.exists(filename_bot):  
        return None  
    with open(filename_bot, "r", encoding="utf-8") as f_bot:  
        return json.load(f_bot)  


def save_chain_bot(data_bot, filename_bot=CHAIN_FILE_BOT):  
    with open(filename_bot, "w", encoding="utf-8") as f_bot:  
        json.dump(data_bot, f_bot, indent=2, ensure_ascii=False)  


def register_account_faucet_bot(name_bot, addr_bot, filename_bot=CHAIN_FILE_BOT):  # bot
    data_bot = load_chain_bot(filename_bot)  # bot
    data_bot["accounts"][addr_bot] = name_bot  # bot
    faucet_tx_bot = gen_create_system_tx("faucet", addr_bot, 100, locked=False, note="Initial faucet")  # bot
    data_bot["pending"].append(faucet_tx_bot)  # bot
    save_chain_bot(data_bot, filename_bot)  # bot
    return faucet_tx_bot  # bot


def add_pending_tx_bot(tx_bot, filename_bot=CHAIN_FILE_BOT):  # bot
    data_bot = load_chain_bot(filename_bot)  # bot
    utxo_bot = gen_build_utxo(data_bot["blocks"])  # bot
    ok_bot, msg_bot = gen_validate_tx(tx_bot, utxo_bot, data_bot["pending"])  # bot
    if not ok_bot:  # bot
        return False, msg_bot  # bot
    data_bot["pending"].append(tx_bot)  # bot
    save_chain_bot(data_bot, filename_bot)  # bot
    return True, "Transaction added to waiting list."  # bot


def create_block_bot(filename_bot=CHAIN_FILE_BOT, wallet_file_bot="wallet_artificial.json"):  # bot
    data_bot = load_chain_bot(filename_bot)  # bot
    prev_block_bot = data_bot["blocks"][-1]  # bot
    block_num_bot = prev_block_bot["header"]["index"] + 1  # bot
    utxo_bot = gen_build_utxo(data_bot["blocks"])  # bot
    chosen_addr_bot = choose_validator_bot(prev_block_bot["hash"], block_num_bot, utxo_bot)  # bot
    if not chosen_addr_bot:  # bot
        return False, "No validator with locked stake found."  # bot

    priv_key_bot = get_private_key_artificial(chosen_addr_bot, wallet_file_bot)  # bot
    chosen_name_bot = data_bot["accounts"].get(chosen_addr_bot, chosen_addr_bot[:8])  # bot
    if priv_key_bot is None:  # bot
        return False, f"It is {chosen_name_bot}'s turn to create block #{block_num_bot}, key not in this wallet."  # bot

    reward_tx_bot = gen_create_system_tx("reward", chosen_addr_bot, 10, locked=False, note="Validator reward")  # bot
    txs_bot = [reward_tx_bot] + data_bot["pending"]  # bot
    merkle_bot = merkle_root_synthetic([json.dumps(t, sort_keys=True) for t in txs_bot])  # bot
    header_bot = {  # bot
        "index": block_num_bot,  # bot
        "timestamp": time.time(),  # bot
        "prev_hash": prev_block_bot["hash"],  # bot
        "merkle_root": merkle_bot,  # bot
        "validator": chosen_addr_bot,  # bot
        "signature": "",  # bot
    }  # bot
    b_hash_bot = header_hash_bot(header_bot)  # bot
    sig_int_bot = sign_synthetic(b_hash_bot, priv_key_bot)  # bot
    header_bot["signature"] = hex(sig_int_bot)[2:]  # bot

    block_bot = {"header": header_bot, "transactions": txs_bot, "hash": b_hash_bot}  # bot
    data_bot["blocks"].append(block_bot)  # bot
    data_bot["pending"] = []  # bot
    save_chain_bot(data_bot, filename_bot)  # bot
    return True, block_bot  # bot
