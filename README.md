# tidy-arabic

Small, dependency-free Python library and CLI for cleaning and normalizing Arabic text.

Raw Arabic text collected from the web, PDFs or user input often comes with
decorative tatweel (kashida) characters, inconsistent digit styles, mixed
letter forms and messy whitespace. `tidy-arabic` fixes that in one call, so
downstream tools (search, NLP pipelines, databases) see clean, consistent text.

## Features

- Remove tatweel/kashida (`ـ`), including inside words
- Optionally strip Arabic diacritics (tashkeel: harakat, tanween, shadda, sukun)
- Convert Arabic-Indic digits (`٠١٢٣٤٥٦٧٨٩`) to Western digits and back
- Fold letter variants: alef forms (`أ إ آ ٱ`) to bare `ا`, taa marbuta (`ة`) to `ه`,
  alef maqsura (`ى`) to `ي`
- Keep Arabic letters only: drop Latin text, digits, punctuation and symbols in one pass
- Convert punctuation between Arabic (`، ؛ ؟ ٪`) and Western (`, ; ? %`) styles
- Normalize whitespace runs into single spaces
- Works as a Python library and as a command line tool
- No dependencies; Python 3.10+

## Installation

```bash
pip install tidy-arabic
```

Or clone the repo and use it in place: it is a plain package with no dependencies.

## Library usage

```python
from tidy_arabic import clean

clean("  بِسْمِ اللَّهِ  العــدد: ٧٨٩  ", diacritics=True, digits="western")
# 'بسم الله العدد: 789'

clean("أهلاً بك، كيف حالك؟", alef=True, punctuation="western")
# 'اهلاً بك, كيف حالك?'
```

Individual helpers:

```python
from tidy_arabic import (
    remove_tatweel,             # العــربية -> العربية
    strip_diacritics,           # بِسْمِ -> بسم
    eastern_to_western_digits,  # ٤٢ -> 42
    western_to_eastern_digits,  # 42 -> ٤٢
    normalize_alef,             # أ إ آ ٱ -> ا
    normalize_taa_marbuta,      # ة -> ه
    normalize_alef_maqsura,     # ى -> ي
    normalize_letters,          # all of the three, each optional
    keep_arabic_letters,        # مرحبا hello! -> مرحبا
    normalize_punctuation,      # ؛ ؟ ، <-> ; ? ,
    normalize_whitespace,       # "أ   ب" -> "أ ب"
)
```

`clean()` options:

| Option | Values | Default | Effect |
| --- | --- | --- | --- |
| `strip_tatweel` | bool | `True` | remove tatweel/kashida |
| `diacritics` | bool | `False` | strip tashkeel |
| `digits` | `None`, `"western"`, `"eastern"` | `None` | convert digit style |
| `normalize_spaces` | bool | `True` | collapse whitespace runs |
| `alef` | bool | `False` | fold `أ إ آ ٱ` to `ا` |
| `taa_marbuta_to_haa` | bool | `False` | fold `ة` to `ه` |
| `alef_maqsura_to_yaa` | bool | `False` | fold `ى` to `ي` |
| `arabic_only` | bool | `False` | keep only Arabic letters and whitespace |
| `punctuation` | `None`, `"western"`, `"arabic"` | `None` | convert punctuation style |

## CLI usage

```bash
$ echo "العــربية  ١٢٣" | tidy-arabic --digits western
العربية 123

$ echo "أهلاً، بالعالم؟" | tidy-arabic --normalize-alef --punctuation western
اهلاً, بالعالم?

$ tidy-arabic --diacritics --digits western input.txt > clean.txt
```

Flags: `--diacritics` strip tashkeel, `--keep-tatweel`, `--digits western|eastern|keep`,
`--normalize-alef`, `--taa-marbuta-to-haa`, `--alef-maqsura-to-yaa`,
`--normalize-letters` (all three), `--arabic-only`, `--punctuation western|arabic|keep`,
`--no-normalize-spaces`. With no file arguments it reads standard input.

## Running the tests

```bash
pip install pytest
python -m pytest
```

Tests also run in GitHub Actions on every push (Python 3.10-3.13).

## License

MIT, see [LICENSE](LICENSE). Maintained by Mahmoud Fakhry (Prof027@gmail.com).

---

<div dir="rtl">

# tidy-arabic بالعربية

مكتبة بايثون صغيرة وأداة سطر أوامر لتنظيف النصوص العربية وتنسيقها، بدون أي اعتماديات.

النصوص العربية المأخوذة من الويب أو ملفات PDF أو مدخلات المستخدمين تأتي غالبًا
بحروف التطويل (الكشيدة) وبالأرقام بصيغ مختلفة وبأشكال حروف غير موحدة وبمسافات غير منتظمة.
هذه المكتبة تنظّف كل ذلك باستدعاء واحد.

## المميزات

- إزالة التطويل/الكشيدة (ـ) حتى داخل الكلمات
- حذف التشكيل العربي عند الطلب (الحركات والتنوين والشدة والسكون)
- تحويل الأرقام العربية المشرقية (٠١٢٣٤٥٦٧٨٩) إلى الأرقام الغربية وبالعكس
- توحيد أشكال الحروف: أشكال الألف (أ إ آ ٱ) إلى ا، والتاء المربوطة (ة) إلى ه، والألف المقصورة (ى) إلى ي
- الإبقاء على الحروف العربية فقط: حذف الحروف اللاتينية والأرقام وعلامات الترقيم دفعة واحدة
- تحويل علامات الترقيم بين العربية (، ؛ ؟ ٪) والغربية (, ; ? %)
- توحيد المسافات المتكررة إلى مسافة واحدة
- تعمل كمكتبة بايثون وكأداة سطر أوامر

## مثال

```python
from tidy_arabic import clean

clean("  بِسْمِ اللَّهِ  العــدد: ٧٨٩  ", diacritics=True, digits="western")
# 'بسم الله العدد: 789'

clean("أهلاً بك، كيف حالك؟", alef=True, punctuation="western")
# 'اهلاً بك, كيف حالك?'
```

ومن سطر الأوامر:

```bash
$ echo "العــربية  ١٢٣" | tidy-arabic --digits western
العربية 123

$ echo "أهلاً، بالعالم؟" | tidy-arabic --normalize-alef --punctuation western
اهلاً, بالعالم?
```

الرخصة: MIT. يطوّرها محمود فخري (Prof027@gmail.com).

</div>
