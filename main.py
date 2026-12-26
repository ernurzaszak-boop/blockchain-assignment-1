from blockchain import (  
    CHAIN_FILE_BOT,  
    add_pending_tx_bot,  
    create_block_bot,  
    init_chain_bot,  
    load_chain_bot,  
    register_account_faucet_bot,  
)  
from transactions import gen_build_utxo, gen_create_user_tx  
from verification import check_full_chain_llm  
from wallet import (  
    create_account_artificial,  
    get_account_by_name_artificial,  
    get_balances_artificial,  
    get_private_key_artificial,  
    short_address_artificial,  
)  


def va_select_coins(utxo, addr, amount, need_locked=False):  
    selected = []  
    total = 0  
    for ref, out in utxo.items():  
        if out["address"] == addr and bool(out.get("locked", False)) == need_locked:  
            selected.append(ref)  
            total += out["amount"]  
            if total >= amount:  
                return selected, total  
    return selected, total  


def va_show_menu(data):  
    print("\n=== Blockchain v2 (PoS + UTXO) ===")  
    print(f"File: {CHAIN_FILE_BOT} | Blocks: {len(data['blocks'])} | Pending: {len(data['pending'])}")  
    print("1. Create account (+100 faucet)")  
    print("2. Show accounts and balances")  
    print("3. Send coins")  
    print("4. Stake coins")  
    print("5. Unstake coins")  
    print("6. Create block (PoS)")  
    print("7. Verify chain")  
    print("8. Inspect block details")  
    print("9. Search transaction by ID")  
    print("0. Exit")  
    print("View: virtual assistant")  


def va_run():  # assistant
    data = load_chain_bot()  # assistant
    if data is None:  # assistant
        v_name = input("Starting validator name (default Victor_bot): ").strip() or "Victor_bot"  # assistant
        acc = create_account_artificial(v_name)  # assistant
        data = init_chain_bot(v_name, acc["address"])  # assistant
        print(f"Genesis created for {v_name} ({short_address_artificial(acc['address'])}) with 50 locked coins.")  # assistant

    while True:  # assistant
        data = load_chain_bot()  # assistant
        va_show_menu(data)  # assistant
        choice = input("Choose: ").strip()  # assistant

        if choice == "1":  # assistant
            name = input("New account name: ").strip()  # assistant
            if name:  # assistant
                acc = create_account_artificial(name)  # assistant
                register_account_faucet_bot(name, acc["address"])  # assistant
                print(f"Created {name} ({short_address_artificial(acc['address'])}). Faucet +100 added to pending.")  # assistant

        elif choice == "2":  # assistant
            utxo = gen_build_utxo(data["blocks"])  # assistant
            for addr, name in data["accounts"].items():  # assistant
                avail, locked = get_balances_artificial(utxo, addr)  # assistant
                print(f"{name} ({short_address_artificial(addr)}) | Available: {avail} | Locked: {locked}")  # assistant
            print("View: virtual assistant")  # assistant

        elif choice in ("3", "4", "5"):  # assistant
            sender_name = input("Sender name: ").strip()  # assistant
            acc = get_account_by_name_artificial(sender_name)  # assistant
            if not acc:  # assistant
                print("Account not found in local wallet.")  # assistant
                continue  # assistant
            amount = int(input("Amount: ").strip())  # assistant
            utxo = gen_build_utxo(data["blocks"])  # assistant
            priv = get_private_key_artificial(acc["address"])  # assistant

            if choice == "3":  # assistant
                recv_name = input("Receiver name: ").strip()  # assistant
                recv_addr = next((a for a, n in data["accounts"].items() if n == recv_name), None)  # assistant
                if not recv_addr:  # assistant
                    print("Receiver not found.")  # assistant
                    continue  # assistant
                note = input("Note: ").strip() or "machine-made"  # assistant
                refs, total = va_select_coins(utxo, acc["address"], amount, need_locked=False)  # assistant
                outputs = [{"address": recv_addr, "amount": amount, "locked": False}]  # assistant
                if total > amount:  # assistant
                    outputs.append({"address": acc["address"], "amount": total - amount, "locked": False})  # assistant
                tx = gen_create_user_tx("transfer", acc["address"], priv, refs, outputs, note)  # assistant

            elif choice == "4":  # assistant
                refs, total = va_select_coins(utxo, acc["address"], amount, need_locked=False)  # assistant
                outputs = [{"address": acc["address"], "amount": amount, "locked": True}]  # assistant
                if total > amount:  # assistant
                    outputs.append({"address": acc["address"], "amount": total - amount, "locked": False})  # assistant
                tx = gen_create_user_tx("stake", acc["address"], priv, refs, outputs, "stake")  # assistant

            else:  # assistant
                refs, total = va_select_coins(utxo, acc["address"], amount, need_locked=True)  # assistant
                outputs = [{"address": acc["address"], "amount": amount, "locked": False}]  # assistant
                if total > amount:  # assistant
                    outputs.append({"address": acc["address"], "amount": total - amount, "locked": True})  # assistant
                tx = gen_create_user_tx("unstake", acc["address"], priv, refs, outputs, "unstake")  # assistant

            ok, msg = add_pending_tx_bot(tx)  # assistant
            print(msg)  # assistant

        elif choice == "6":  # assistant
            ok, res = create_block_bot()  # assistant
            if ok:  # assistant
                print(f"Created block #{res['header']['index']} | Hash: {res['hash'][:16]}...")  # assistant
            else:  # assistant
                print(res)  # assistant

        elif choice == "7":  # assistant
            ok, msg = check_full_chain_llm(data)  # assistant
            print(msg)  # assistant

        elif choice == "8":  # assistant
            idx = int(input("Block number: ").strip())  # assistant
            if 0 <= idx < len(data["blocks"]):  # assistant
                b = data["blocks"][idx]  # assistant
                h = b["header"]  # assistant
                v_name = data["accounts"].get(h["validator"], h["validator"][:8])  # assistant
                print(f"Block #{h['index']} | Time: {h['timestamp']} | Validator: {v_name}")  # assistant
                print(f"Hash: {b['hash']}\nPrev: {h['prev_hash']}\nMerkle: {h['merkle_root']}")  # assistant
                for t in b["transactions"]:  # assistant
                    print(f"  [{t['type']}] id={t['id'][:12]}... outputs={len(t['outputs'])} note={t['note']}")  # assistant
            print("View: virtual assistant")  # assistant

        elif choice == "9":  # assistant
            tid = input("Transaction ID: ").strip()  # assistant
            found = False  # assistant
            for b in data["blocks"]:  # assistant
                for t in b["transactions"]:  # assistant
                    if t["id"] == tid:  # assistant
                        print(f"Confirmed in Block #{b['header']['index']} | Type: {t['type']} | Note: {t['note']}")  # assistant
                        found = True  # assistant
            for t in data["pending"]:  # assistant
                if t["id"] == tid:  # assistant
                    print(f"Waiting (pending) | Type: {t['type']} | Note: {t['note']}")  # assistant
                    found = True  # assistant
            if not found:  # assistant
                print("Transaction not found.")  # assistant
            print("View: virtual assistant")  # assistant

        elif choice == "0":  # assistant
            break  # assistant


if __name__ == "__main__":  
    va_run()  