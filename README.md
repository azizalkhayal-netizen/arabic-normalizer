# arabic-normalizer

A lightweight Python library for cleaning and normalizing Arabic text, with no dependencies.

## Installation
```
pip install arabic-normalizer
```

## Features
- Remove diacritics (tashkeel) and tatweel
- Unify alef forms (أ إ آ → ا) and ى → ي
- Convert Arabic-Indic digits (٠١٢) to 0-9
- Optional ة → ه normalization

## Usage
```python
from arabic_normalizer import normalize

normalize("أَهْلاً بِكُمْ فِي الرِّيَاضِ ٢٠٢٦")
# 'اهلا بكم في الرياض 2026'
```

## License
MIT
