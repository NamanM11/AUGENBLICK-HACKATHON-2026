import unicodedata
from abctokz import Tokenizer
from abctokz.config.defaults import bpe_multilingual

def task7_roundtrip():

    config = bpe_multilingual(vocab_size=200)
    tokenizer = Tokenizer.from_config(config)

    tests = [
        ("English", "Hello world"),
        ("Hindi", "नमस्ते दुनिया"),
        ("Mixed Script", "Hello नमस्ते"),
        ("Whitespace Case", "Hello   world"),
        ("Decomposed Unicode (NFD)", unicodedata.normalize("NFD", "पेड़"))
    ]

    # create small corpus for training
    with open("task7_train.txt", "w", encoding="utf-8") as f:
        for _, text in tests:
            for _ in range(20):
                f.write(text + "\n")

    tokenizer.train(["task7_train.txt"], config)

    print("\n===== TASK 7 : ROUND TRIP TEST =====")

    for label, text in tests:

        enc = tokenizer.encode(text)
        decoded = tokenizer.decode(enc.ids)

        print("\n---------------------------")
        print("Case     :", label)
        print("Original :", text)
        print("Decoded  :", decoded)
        print("Match    :", text == decoded)

if __name__ == "__main__":
    task7_roundtrip()