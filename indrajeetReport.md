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