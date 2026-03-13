from abctokz import Tokenizer
from abctokz.config.defaults import unigram_multilingual
from pathlib import Path

def inspect_unigram_behavior():

    #Setted paths
    data_dir = Path("task3")
    en_path = data_dir / "anthem_en.txt"
    hi_path = data_dir / "anthem_hi.txt"

    #Loaded the text
    en_text = en_path.read_text(encoding="utf-8")
    hi_text = hi_path.read_text(encoding="utf-8")

    #Initialized our tokenizer (Unigram)
    config = unigram_multilingual(vocab_size=300) 
    tokenizer = Tokenizer.from_config(config)

    #Train
    print("\n" + "="*50)
    print("TRAINING UNIGRAM TOKENIZER")
    print("="*50)
    tokenizer.train([str(en_path), str(hi_path)], config)

    #Encode
    enc_en = tokenizer.encode(en_text)
    enc_hi = tokenizer.encode(hi_text)

    print("\n" + "="*50)
    print("TASK 3 — TOKEN INSPECTION (UNIGRAM)")
    print("="*50)

    #ENGLISH SECTION
    words_en = len(en_text.split())
    tokens_en = len(enc_en.ids)

    print("\nENGLISH ANTHEM")
    print("-"*50)
    print(f"Words      : {words_en}")
    print(f"Tokens     : {tokens_en}")
    print(f"Fertility  : {tokens_en/words_en:.2f}")

    print("\nTokens:")
    print(enc_en.tokens)

    #HINDI SECTION
    words_hi = len(hi_text.split())
    tokens_hi = len(enc_hi.ids)

    print("\nHINDI ANTHEM")
    print("-"*50)
    print(f"Words      : {words_hi}")
    print(f"Tokens     : {tokens_hi}")
    print(f"Fertility  : {tokens_hi/words_hi:.2f}")

    print("\nTokens:")
    print(enc_hi.tokens)


if __name__ == "__main__":
    inspect_unigram_behavior()