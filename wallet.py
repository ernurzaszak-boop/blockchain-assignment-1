import json 
import os 
from rsa_crypto import generate_keys_lm 

WALLET_FILE_ARTIFICIAL = "wallet_artificial.json" 


def key_to_address_artificial(public_key_artificial): 
    e_art, n_art = public_key_artificial 
    return f"{e_art:x}:{n_art:x}" 


def address_to_key_artificial(address_artificial): 
    e_hex, n_hex = address_artificial.split(":") 
    return int(e_hex, 16), int(n_hex, 16) 


def short_address_artificial(address_artificial):  
    _, n_hex = address_artificial.split(":")  
    return f"{n_hex[:4]}...{n_hex[-4:]}"  


def load_wallet_artificial(filename=WALLET_FILE_ARTIFICIAL):  
    if not os.path.exists(filename):  
        return {"accounts": {}}  
    with open(filename, "r", encoding="utf-8") as f:  
        return json.load(f)  


def save_wallet_artificial(wallet_data, filename=WALLET_FILE_ARTIFICIAL):  
    with open(filename, "w", encoding="utf-8") as f:  
        json.dump(wallet_data, f, indent=2, ensure_ascii=False)  


def create_account_artificial(name_artificial, filename=WALLET_FILE_ARTIFICIAL):  # artificial
    wallet_data = load_wallet_artificial(filename)  # artificial
    if name_artificial in wallet_data["accounts"]:  # artificial
        raise ValueError(f"Account '{name_artificial}' already exists")  # artificial
    pub_art, priv_art = generate_keys_lm(512)  # artificial
    addr_art = key_to_address_artificial(pub_art)  # artificial
    wallet_data["accounts"][name_artificial] = {  # artificial
        "name": name_artificial,  # artificial
        "address": addr_art,  # artificial
        "public_key": [str(pub_art[0]), str(pub_art[1])],  # artificial
        "private_key": [str(priv_art[0]), str(priv_art[1])],  # artificial
    }  # artificial
    save_wallet_artificial(wallet_data, filename)  # artificial
    return wallet_data["accounts"][name_artificial]  # artificial


def get_private_key_artificial(address_artificial, filename=WALLET_FILE_ARTIFICIAL):  # artificial
    wallet_data = load_wallet_artificial(filename)  # artificial
    for acc in wallet_data["accounts"].values():  # artificial
        if acc["address"] == address_artificial:  # artificial
            return int(acc["private_key"][0]), int(acc["private_key"][1])  # artificial
    return None  # artificial


def get_account_by_name_artificial(name_artificial, filename=WALLET_FILE_ARTIFICIAL):  
    wallet_data = load_wallet_artificial(filename)  
    return wallet_data["accounts"].get(name_artificial)  


def get_balances_artificial(utxo_set, address_artificial):  
    available = 0  
    locked = 0  
    for out in utxo_set.values():  
        if out["address"] == address_artificial:  
            if out.get("locked", False):  
                locked += out["amount"]  
            else:  
                available += out["amount"]  
    return available, locked  