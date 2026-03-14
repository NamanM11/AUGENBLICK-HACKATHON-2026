## Task 1 — Tokenization Pipeline

### Summary of the Process

1. **Initialization**  
A BPE tokenizer was trained on a small multilingual corpus to learn vocabulary and merge rules.

2. **Normalization**  
The input text is first normalized so that visually identical Unicode characters have the same representation.

3. **Pre-tokenization**  
The text is then split into smaller chunks using spaces and punctuation.

4. **Model Encoding**  
The BPE model breaks each chunk into characters and merges frequent pairs to form subword tokens, which are mapped to token IDs.

5. **Post-processing**  
Special tokens like `[BOS]` or `[EOS]` may be added to the token sequence.

6. **Decoding**  
During decoding, the token IDs are converted back into text by joining the subword pieces and restoring spaces.

![Tokenization Pipeline](output-images/image6.png)

---

## Task 2

### Responsibility → File/Module Mapping

**Training a tokenizer:**  
`src/abctokz/trainers/`  
This module contains the logic for building vocabularies from raw text using algorithms like BPE or Unigram.

**Using a trained tokenizer to encode:**  
`src/abctokz/tokenizer.py`  
The AugenblickTokenizer class orchestrates the pipeline to turn text into IDs.

**Saving and loading to/from disk:**  
`src/abctokz/tokenizer.py` (via `save()` and `load()` methods) and  
`src/abctokz/vocab/serialization.py`  
It handles the conversion of in-memory models to JSON/TXT files.

**Measuring tokenizer quality:**  
`src/abctokz/eval/`  
This directory contains `metrics.py` for fertility/UNK rates and `benchmark.py` for performance testing.

**Comparing against external tools:**  
`src/abctokz/adapters/`  
These "adapters" wrap HuggingFace and SentencePiece models to make them compatible with the abctokz evaluation suite.

---

## Example of a Clean Module Boundary

One part of the code that felt very clean is the **Normalizer system** inside:

`src/abctokz/normalizers/`

The base class defines a simple function:

Because of this design, different normalizers can be used for different languages without changing the tokenizer or training code.

This makes the system **easy to extend and maintain**.

---

## Example of a Blurry Boundary

The class in:

`src/abctokz/tokenizer.py`

handles many responsibilities such as:

- encoding text
- decoding text
- saving the tokenizer
- loading the tokenizer

Because of this, the file is doing **multiple tasks at once**.

A cleaner design could move the saving/loading logic to a separate module such as:

`src/abctokz/io/`

This would make the tokenizer file focus only on **tokenization logic**, improving the structure of the codebase.


## Task 3 — The National Anthem Test

We tested two tokenizer models (**BPE** and **Unigram**) using the Indian national anthem in two scripts:

- **English transliteration**
- **Devanagari (Hindi)**

Both texts were used to train the tokenizer and then encoded.

---

## BPE Model

### Terminal Output

![BPE](output-images/image-1.png)

## BPE Model

| Script | Words | Tokens | Fertility (tokens ÷ words) |
|------|------|------|------|
| English Transliteration | 35 | 264 | **7.54** |
| Devanagari | 51 | 170 | **3.33** |

### Explanation

The English transliteration produced many more tokens than the Devanagari version.

This happens because BPE splits transliterated words into many small pieces.

Example:

```
bhagya → b + ha + g + ya
adhinayaka → a + dh + ina + ya + ka
```

Devanagari characters already represent sounds in a compact way, so the tokenizer splits them less often.  
This results in fewer tokens.

---

## Unigram Model

### Terminal Output

![Unigram](output-images/image.png)

| Script | Words | Tokens | Fertility (tokens ÷ words) |
|------|------|------|------|
| English Transliteration | 35 | 43 | **1.23** |
| Devanagari | 51 | 51 | **1.00** |

### Explanation

The Unigram tokenizer creates far fewer tokens than BPE.

Instead of merging characters like BPE, Unigram chooses token groups based on probability.  
This allows it to keep longer tokens, often entire words.

As a result, most Hindi words became single tokens, giving a fertility close to **1.0**.

---

## Why the Results Differ

The difference in token counts comes mainly from:

**1. Script type**  
Devanagari characters represent sounds more compactly than Latin transliteration.

**2. Transliteration**  
English uses multiple letters like `bh`, `dh`, `gy`, which causes more splits.

**3. Tokenizer model**  
- **BPE** splits words more aggressively.
- **Unigram** tends to keep longer tokens.

---

## Task 4 — How Does a Config Become a Tokenizer?

The `abctokz` library uses **Pydantic configuration objects** to define how a tokenizer should be built and trained.

### Default Values
Default values come from:

- `src/abctokz/config/schemas.py` → defines default parameters (e.g., `seed = 42`)
- `src/abctokz/config/defaults.py` → helper functions like `bpe_multilingual()` and `unigram_multilingual()` that return ready-to-use configs

### Validation
Validation happens when the config object is created.  
Since configs use **Pydantic**, it automatically checks data types, required fields, and value ranges.  
Invalid configs raise a **ValidationError**.

![Output](image7.png)

## Task 6 — UNK Token Test

To test how the tokenizer handles unknown inputs, I tried encoding different types of text that were not part of the training data.

Examples tested:
- Chinese text
- Arabic text
- Emoji
- Rare symbols

### Observation

The tokenizer did **not produce `<unk>` tokens** for these inputs.  
Instead, the BPE tokenizer split the text into **smaller subword pieces or characters**.

Example: 

![Unk Test](output-images/image-4.png)

---

## Task 7 — Encode → Decode Round Trip

A tokenizer should ideally be **lossless**, meaning that if we encode text into tokens and then decode it, we should get the **same original string**.

We tested this by encoding and decoding several multilingual examples.

### Results

![Round Trip Test](output-images/image-3.png)

### Explanation

- Exact round trips happen when the tokenizer vocabulary contains the required tokens.
- Lossy cases occur due to **whitespace normalization** or **Unicode normalization**.

### Is this a bug?

No. This is an **acceptable design trade-off**. Tokenizers normalize text to keep tokenization consistent.

### `round_trip_success_rate`

The `round_trip_success_rate` metric measures **how often encode → decode returns the exact same string**.

It does **not measure meaning or visual similarity**, only strict string equality.

---

## Task 8 — What Does the Normalizer Actually Do?

We tested how the tokenizer's normalizer processes two Devanagari phrases before tokenization.

**Phrase 1 (Sindhi phrase)**  
`आयो लाल, सभई चायो, झूलेलाल!`

**Phrase 2 (Marathi chant)**  
`गणपती बप्पा मोरया, पुढच्या वर्षी लवकर या!`

Both phrases were passed through the `UnicodeNFKCNormalizer`.

---

### Raw vs Normalized Output

![Comparison Result](output-images/image-2.png)

This means the input strings were already in a standard Unicode form, so the normalizer did not need to modify them.

Normalization still runs as part of the pipeline to ensure consistency across different Unicode representations.

---

## NFC vs NFKC

Unicode provides multiple normalization forms.

**NFC (Normalization Form C)**  
- Combines characters into their standard composed form.

**NFKC (Normalization Form KC)**  
- Performs the same composition as NFC
- Also converts compatibility characters into standard forms.

The tokenizer library uses **NFKC normalization** through `UnicodeNFKCNormalizer`.

---

## Why NFKC is Used

NFKC ensures that visually identical text with different Unicode encodings becomes consistent before tokenization.

Without normalization, the tokenizer might treat the same word as different tokens because the internal Unicode representation differs.

---

## What Happens to Punctuation and Spaces?

Normalization does **not remove punctuation or spaces**.

Example:

```
आयो लाल, सभई चायो, झूलेलाल!
```

Commas, spaces, and the exclamation mark remain unchanged.

During **pre-tokenization**, punctuation and spaces are separated into individual tokens.

Example token split:

```
आयो
लाल
,
सभई
चायो
,
झूलेलाल
!
```

---

## Why This Matters for Hindi, Marathi, and Sindhi

Devanagari-based languages have complex character structures.

### Conjunct Characters

Examples:

```
क्ष
ज्ञ
त्र
```

These characters are formed by combining multiple letters. Normalization ensures they are represented consistently.

---

### ZWJ and ZWNJ Characters

Some text may contain invisible characters such as:

```
ZWJ  (Zero Width Joiner)
ZWNJ (Zero Width Non-Joiner)
```

These characters affect how letters join together but are not visible. If not normalized properly, they can lead to inconsistent tokenization.

---

## Task 19 — BPE vs Unigram vs WordLevel

### BPE Model

BPE (Byte Pair Encoding) works by **iteratively merging the most frequent adjacent character pairs** in the training data.  
It follows a **greedy approach**, merging the most common pairs until the vocabulary size limit is reached.

For example, the word **"Naman"** can be tokenized in different ways depending on how common the word or its parts are in the training data:

- If the word is very common → `Naman`
- If it is partially common → `nam + ##an`
- If it is completely new → `na + ma + n`

Here `##` represents a **continuation prefix**, meaning the token continues from the previous token.

So BPE mainly learns **subword tokens**.

---

### Unigram Model

The Unigram model works differently.  
Instead of building tokens step by step like BPE, it **starts with many possible token pieces** and learns which ones are most useful.

For example, the word **"Naman"** could be segmented in several ways:

- `Na + ma + n`
- `Nama + n`
- `Naman`

Each piece gets a **probability score** based on how frequently it appears in the training data.

The **Viterbi algorithm** then evaluates all possible segmentations and selects the one with the **highest total probability**.

So the tokenizer chooses the segmentation that is **most likely according to the data**.

If the tokenizer encounters something completely unknown, it outputs the **`<unk>` token** so the encoding process does not fail.

### WordLevel Model

The WordLevel tokenizer is the simplest type of tokenizer.  
It treats **entire words as tokens** and stores them directly in the vocabulary.

Example: the word **"Naman"** behaves like this:
- `Naman → Naman`

If the word exists in the training data, it becomes a **single token**.  
If the word is not present in the vocabulary, the tokenizer cannot split it and instead returns `<unk>`.

Implementation : 

![BPE vs Unigram vs WordLevel](output-images/image-5.png)

---

### Key Difference

- **WordLevel** → stores full words and often produces `<unk>` for unseen words.
- **BPE** → splits words into **subword pieces**, so it rarely produces `<unk>`.
- **Unigram** → selects the **most probable segmentation** from multiple possible token pieces.


## Task 20 — Explaining Tokenization

### What are Tokens?

Tokens are the fundamental building blocks of text that a machine learning model or program actually works with. Instead of trying to read and absorb a full sentence all at once—which is incredibly complex—the text is broken down into smaller, digestible units called tokens. 

Consider the sentence: *"I love machine learning"*
- Word-level tokens: `["I", "love", "machine", "learning"]`
- Subword tokens: `["I", "lo", "ve", "mach", "ine", "learn", "ing"]`

### What is Tokenization?

Tokenization is the critical process of converting raw text into these tokens. It is the bridge between human language and computer processing. The standard pipeline is:

`Raw Text → Tokens → Token IDs (Numbers) → Machine Learning Model`

### Why isn’t it just `text.split()`?
While simply splitting by spaces works for basic English, true tokenization is a deeply non-trivial engineering problem because human language is messy:
1. **Punctuation**: "Hello!" and "Hello" shouldn't be treated as entirely different words. 
2. **Agglutinative Languages**: In languages like Finnish or Turkish, a single "word" might contain an entire sentence's worth of grammar (e.g. *muvaffakiyetsezleştiricileştiriveremeyebileceklerimizdenmişsinizcesine*).
3. **Multilingual Complexity**: When tokenizing Devanagari (Hindi, Marathi), characters visually merge to create conjuncts (like क्ष). Tokenizing blindly can physically tear apart these conjuncts, corrupting the text. Furthermore, scripts like Japanese and Chinese don't even use spaces between words!

Modern tokenizers solve this by learning **subword vocabularies** (like BPE or Unigram). By learning common prefixes, roots, and suffixes from data, they can break any unseen word into known sub-components, rather than failing with an "Unknown" error. This ensures a model can process Shakespearean English, modern slang, and complex Sanskrit mantras without rewriting the underlying code.
