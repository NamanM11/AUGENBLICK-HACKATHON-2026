from abctokz import Tokenizer
from abctokz.config.defaults import (
    wordlevel_multilingual,
    bpe_multilingual,
    unigram_multilingual
)

def task19():

    corpus = ["task3/anthem_en.txt", "task3/anthem_hi.txt"]
    vocab_size = 200

    # Create tokenizers
    wordlevel_tok = Tokenizer.from_config(wordlevel_multilingual(vocab_size=vocab_size))
    bpe_tok = Tokenizer.from_config(bpe_multilingual(vocab_size=vocab_size))
    unigram_tok = Tokenizer.from_config(unigram_multilingual(vocab_size=vocab_size))

    # Train all models on the same corpus
    wordlevel_tok.train(corpus, wordlevel_multilingual(vocab_size=vocab_size))
    bpe_tok.train(corpus, bpe_multilingual(vocab_size=vocab_size))
    unigram_tok.train(corpus, unigram_multilingual(vocab_size=vocab_size))

    # Test sentences
    sentences = [
        ("Easy English", "Hello world"),
        ("Complex English", "internationalization"),
        ("Simple Hindi", "नमस्ते दुनिया"),
        ("Complex Hindi", "लोकतांत्रिक व्यवस्था"),
        ("Mixed Script", "Hello नमस्ते")
    ]

    print("\n===== TASK 19 : MODEL COMPARISON =====\n")

    for name, text in sentences:

        wl_tokens = wordlevel_tok.encode(text).tokens
        bpe_tokens = bpe_tok.encode(text).tokens
        uni_tokens = unigram_tok.encode(text).tokens

        print("Sentence:", name)
        print("Input   :", text)
        print("WordLevel:", wl_tokens)
        print("BPE      :", bpe_tokens)
        print("Unigram  :", uni_tokens)
        print("-" * 50)


if __name__ == "__main__":
    task19()