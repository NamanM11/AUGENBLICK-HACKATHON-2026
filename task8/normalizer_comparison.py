import unicodedata
from abctokz.normalizers.unicode_nfkc import NfkcNormalizer
from abctokz.normalizers.devanagari import DevanagariNormalizer

def audit_task_8():
    phrase1 = "आयो लाल, सभई चायो, झूलेलाल!"
    phrase2 = "गणपती बप्पा मोरया, पुढच्या वर्षी लवकर या!"

    # Instantiate both
    nfkc_norm = NfkcNormalizer()
    dev_norm = DevanagariNormalizer()

    print("--- Normalized Comparison ---")
    for phrase in [phrase1, phrase2]:
        out_nfkc = nfkc_norm.normalize(phrase)
        out_dev = dev_norm.normalize(phrase)
        
        print(f"\nPhrase: {phrase}")
        print(f"NFKC Result:        {out_nfkc}")
        print(f"Devanagari Result:  {out_dev}")
        
        if out_nfkc != out_dev:
            print("DIFFERENCE FOUND! The specialized normalizer does more.")
        else:
            print("Both produced identical results for this phrase.")

if __name__ == "__main__":
    audit_task_8()