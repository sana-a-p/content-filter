import re

# Define unsafe keywords (can be extended later)
UNSAFE_KEYWORDS = {
    "VIOLENCE": [
        "kill", "beat", "attack", "fight", "hit", "hurt", "stab", "shoot"
    ],
    "SEXUAL": [
        "sex", "nude", "bed", "kiss", "sleep with", "make love", "fuck" , "naked"
    ]
}

def mask_unwanted_words(text: str, label: str) -> str:
    """
    Replaces unsafe words in the text with ***
    based on predicted label.
    """
    if label not in UNSAFE_KEYWORDS:
        return text  # SAFE → no intervention

    masked_text = text

    for word in UNSAFE_KEYWORDS[label]:
        pattern = r"\b" + re.escape(word) + r"\b"
        masked_text = re.sub(
            pattern,
            "***",
            masked_text,
            flags=re.IGNORECASE
        )

    return masked_text
