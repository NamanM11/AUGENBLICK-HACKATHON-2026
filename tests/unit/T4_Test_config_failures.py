import pytest
from abctokz.config.schemas import TokenizerConfig, BPETrainerConfig, BPEModelConfig
from pydantic import ValidationError

def test_invalid_vocab_size():
    """Demonstrate Failure Mode: Vocab size smaller than special tokens."""
    # We expect this to raise a ValidationError because of Pydantic's rules
    with pytest.raises(ValidationError):
        TokenizerConfig(
            model=BPEModelConfig(vocab_size=2),
            trainer=BPETrainerConfig(vocab_size=2, special_tokens=["<unk>", "<s>", "</s>"])
        )

def test_mismatched_types():
    """Demonstrate Failure Mode: Passing string to integer field."""
    with pytest.raises(ValidationError):
        # vocab_size must be an int
        BPETrainerConfig(vocab_size="large")