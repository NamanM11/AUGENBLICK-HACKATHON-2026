import tempfile
from pathlib import Path
from abctokz import Tokenizer
from abctokz.config.defaults import bpe_multilingual

TRAINING_DATA = [
    "ॐ भूर्भुवः स्वः",
    "तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि",
    "धियो यो नः प्रचोदयात्",
    "नमस्ते दुनिया",
    "मशीन लर्निंग मॉडल के लिए टोकनाइज़र"
] * 20 

def perform_task_1():
    with tempfile.TemporaryDirectory() as tmp:
        corpus_path = Path(tmp) / "sanskrit_corpus.txt"
        corpus_path.write_text("\n".join(TRAINING_DATA), encoding="utf-8")

        config = bpe_multilingual(vocab_size=300)
        tokenizer = Tokenizer.from_config(config)

        print("--- Stage 0: Training ---")
        tokenizer.train([str(corpus_path)], config)
        
        mantra = "ॐ भूर्भुवः स्व: तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि धियो यो नः प्रचोदयात् ॥"

        print("\n--- Stage 1-4: Encoding Pipeline ---")
        encoding = tokenizer.encode(mantra)
        
        print(f"Input:   {mantra}")
        print(f"Tokens:  {encoding.tokens}")
        print(f"IDs:     {encoding.ids}")

        print("\n--- Stage 5: Decoding ---")
        reconstructed = tokenizer.decode(encoding.ids)
        print(f"Decoded: {reconstructed}")

if __name__ == "__main__":
    perform_task_1()