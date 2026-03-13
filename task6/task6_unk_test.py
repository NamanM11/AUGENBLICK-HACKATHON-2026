from abctokz import Tokenizer
from abctokz.config.defaults import bpe_multilingual

def task6():

    config = bpe_multilingual(vocab_size=200)
    tokenizer = Tokenizer.from_config(config)

    # train tokenizer
    tokenizer.train(["task3/anthem_en.txt", "task3/anthem_hi.txt"], config)

    tests = [
        ("Chinese", "你好世界"),
        ("Arabic", "مرحبا"),
        ("Emoji", "🚀🔥"),
        ("Rare Symbols", "ΩΛ")
    ]

    print("\n===== TASK 6 : UNK TOKEN TEST =====\n")

    for name, text in tests:

        enc = tokenizer.encode(text)

        print(name)
        print("Input  :", text)
        print("Tokens :", enc.tokens)
        print("UNK present :", "<unk>" in enc.tokens)
        print()


if __name__ == "__main__":
    task6()