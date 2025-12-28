import sys
from pprint import pprint

sys.path.append('c:/SherlockCipherGame')

import playfair_cipher as p
import cases as cs


def check_cases():
    mismatches = []
    for c in cs.CASES:
        cid = c["id"]
        mode = c["mode"]
        key = c["key"]
        ct = c.get("ciphertext", "")
        pt = c.get("plaintext", "")

        if mode == "decrypt":
            dec_pt = p.playfair_decrypt(ct, key)
            enc_ct = p.playfair_encrypt(pt, key)
            ok_dec = (dec_pt == pt)
            ok_enc = (enc_ct == ct)
            if not (ok_dec and ok_enc):
                mismatches.append({
                    "id": cid,
                    "mode": mode,
                    "key": key,
                    "given_plaintext": pt,
                    "given_ciphertext": ct,
                    "decrypt(ciphertext)": dec_pt,
                    "encrypt(plaintext)": enc_ct,
                    "ok_dec": ok_dec,
                    "ok_enc": ok_enc,
                })
        else:  # encrypt mode
            enc_ct = p.playfair_encrypt(pt, key)
            dec_pt = p.playfair_decrypt(ct, key)
            ok_enc = (enc_ct == ct)
            ok_dec = (dec_pt == pt)
            if not (ok_enc and ok_dec):
                mismatches.append({
                    "id": cid,
                    "mode": mode,
                    "key": key,
                    "given_plaintext": pt,
                    "given_ciphertext": ct,
                    "decrypt(ciphertext)": dec_pt,
                    "encrypt(plaintext)": enc_ct,
                    "ok_dec": ok_dec,
                    "ok_enc": ok_enc,
                })
    return mismatches


def main():
    mismatches = check_cases()
    if not mismatches:
        print("All cases are consistent with Playfair implementation.")
    else:
        print("Mismatches found (suggested corrections included):")
        for m in mismatches:
            print("-"*72)
            for k, v in m.items():
                print(f"{k:22}: {v}")

if __name__ == "__main__":
    main()
