from arabic_normalizer import (
    convert_digits,
    normalize,
    normalize_alef,
    normalize_taa_marbuta,
    normalize_yaa,
    remove_diacritics,
    remove_tatweel,
)


def test_remove_diacritics():
    assert remove_diacritics("مُحَمَّدٌ") == "محمد"


def test_remove_tatweel():
    assert remove_tatweel("مـــرحبا") == "مرحبا"


def test_normalize_alef():
    assert normalize_alef("أإآٱ") == "اااا"


def test_normalize_yaa():
    assert normalize_yaa("مستشفى") == "مستشفي"


def test_normalize_taa_marbuta():
    assert normalize_taa_marbuta("مدرسة") == "مدرسه"


def test_convert_digits():
    assert convert_digits("٢٠٢٦ و ۱۴") == "2026 و 14"


def test_normalize_full():
    assert normalize("أَهْلاً بِكُمْ فِي الرِّيَاضِ ٢٠٢٦") == "اهلا بكم في الرياض 2026"


def test_normalize_whitespace():
    assert normalize("  مرحبا    بكم  ") == "مرحبا بكم"


def test_normalize_taa_option():
    assert normalize("مدرسة", taa_marbuta=True) == "مدرسه"
    assert normalize("مدرسة") == "مدرسة"
