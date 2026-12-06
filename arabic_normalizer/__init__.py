"""Lightweight Arabic text normalization."""
import re

__version__ = "0.1.0"

_DIACRITICS = re.compile(r"[\u0617-\u061A\u064B-\u0652\u0670]")
_ALEF = re.compile(r"[إأآٱ]")
_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def remove_diacritics(text: str) -> str:
    """Remove tashkeel (fatha, damma, kasra, shadda, sukun...)."""
    return _DIACRITICS.sub("", text)


def remove_tatweel(text: str) -> str:
    """Remove tatweel (ـ) used for stretching words."""
    return text.replace("\u0640", "")


def normalize_alef(text: str) -> str:
    """Unify أ إ آ ٱ into ا."""
    return _ALEF.sub("ا", text)


def normalize_yaa(text: str) -> str:
    """Convert ى to ي."""
    return text.replace("ى", "ي")


def normalize_taa_marbuta(text: str) -> str:
    """Convert ة to ه."""
    return text.replace("ة", "ه")


def convert_digits(text: str) -> str:
    """Convert Arabic-Indic and Persian digits to 0-9."""
    return text.translate(_DIGITS)


def normalize(text: str, taa_marbuta: bool = False) -> str:
    """Apply all common normalization steps."""
    text = remove_diacritics(text)
    text = remove_tatweel(text)
    text = normalize_alef(text)
    text = normalize_yaa(text)
    text = convert_digits(text)
    if taa_marbuta:
        text = normalize_taa_marbuta(text)
    return " ".join(text.split())
