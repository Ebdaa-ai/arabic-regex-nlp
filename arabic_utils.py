import re
import string
from typing import Dict, List

TASHKEEL_RE = re.compile(r"[\u064B-\u0652\u0670]")
TATWEEL_RE = re.compile(r"\u0640")
URL_RE = re.compile(r"https?://\S+|www\.\S+")
MENTION_HASHTAG_RE = re.compile(r"(?<!\S)[@#]\w+")
REPEATED_CHAR_RE = re.compile(r"([\u0621-\u064A])\1{2,}")
NON_ARABIC_NUM_RE = re.compile(r"[^\u0621-\u064A0-9\u0660-\u0669\s]")
MULTISPACE_RE = re.compile(r"\s+")

ARABIC_DIGITS_TRANS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
YEMENI_PHONE_RE = re.compile(r"(?<!\d)(?:\+?967)?7[01378][0-9]{7}(?!\d)")
PUNCTUATION_RE = re.compile(f"[{re.escape(string.punctuation)}\u060C\u061B\u061F]")


def normalize_digits(text: str) -> str:
    return text.translate(ARABIC_DIGITS_TRANS)


def remove_diacritics(text: str) -> str:
    text = TASHKEEL_RE.sub("", text)
    return TATWEEL_RE.sub("", text)


def normalize_arabic(text: str) -> str:
    text = re.sub(r"[أإآ]", "ا", text)
    text = re.sub(r"ة", "ه", text)
    text = re.sub(r"ى", "ي", text)
    return text


def remove_punctuation(text: str) -> str:
    return PUNCTUATION_RE.sub("", text)


def clean_arabic(text: str) -> str:
    text = URL_RE.sub("", text)
    text = MENTION_HASHTAG_RE.sub("", text)
    text = remove_diacritics(text)
    text = normalize_arabic(text)
    text = REPEATED_CHAR_RE.sub(r"\1", text)
    text = NON_ARABIC_NUM_RE.sub("", text)
    return MULTISPACE_RE.sub(" ", text).strip()


def extract_yemeni_phones(text: str) -> List[str]:
    normalized = normalize_digits(text)
    return YEMENI_PHONE_RE.findall(normalized)


def count_tweet_elements(tweet: str) -> Dict[str, int]:
    cleaned = URL_RE.sub("", tweet)
    cleaned = remove_diacritics(cleaned)
    return {
        "arabic_words": len(re.findall(r"[\u0621-\u064A]+", cleaned)),
        "english_words": len(re.findall(r"[A-Za-z]+", cleaned)),
        "numbers": len(re.findall(r"[0-9\u0660-\u0669]+", cleaned)),
    }
