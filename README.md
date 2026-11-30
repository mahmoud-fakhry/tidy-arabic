# tidy-arabic

Small, dependency-free Python library and CLI for cleaning and normalizing Arabic text.

Raw Arabic text collected from the web, PDFs or user input often comes with
decorative tatweel (kashida) characters, inconsistent digit styles and messy
whitespace. `tidy-arabic` fixes that in one call, so downstream tools (search,
NLP pipelines, databases) see clean, consistent text.

## Features

- Remove tatweel/kashida (`ـ`), including inside words
- Optionally strip Arabic diacritics (tashkeel: harakat, tanween, shadda, sukun)
- Convert Arabic-Indic digits (`٠١٢٣٤٥٦٧٨٩`) to Western digits and back
- Normalize whitespace runs into single spaces
- Works as a Python library and as a command line tool
- No dependencies; Python 3.10+

## Installation

```bash
pip install git+https://github.com/mahmoud-fakhry/tidy-arabic.git
```

Or clone the repo and use it in place: it is a plain package with no dependencies.

## Library usage

```python
from tidy_arabic import clean

clean("  بِسْمِ اللَّهِ  العــدد: ٧٨٩  ", diacritics=True, digits="western")
# 'بسم الله العدد: 789'
```

Individual helpers:

```python
from tidy_arabic import (
    remove_tatweel,            # العــربية -> العربية
    strip_diacritics,          # بِسْمِ -> بسم
    eastern_to_western_digits, # ٤٢ -> 42
    western_to_eastern_digits, # 42 -> ٤٢
    normalize_whitespace,      # "أ   ب" -> "أ ب"
)
```

`clean()` options: `strip_tatweel=True`, `diacritics=False`,
`digits=None | "western" | "eastern"`, `normalize_spaces=True`.

## CLI usage

```bash
$ echo "العــربية  ١٢٣" | tidy-arabic --digits western
العربية 123

$ tidy-arabic --diacritics --digits western input.txt > clean.txt
```

Flags: `--diacritics` strip tashkeel, `--keep-tatweel`, `--digits western|eastern|keep`,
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
بحروف التطويل (الكشيدة) وبالأرقام بصيغ مختلفة وبمسافات غير منتظمة.
هذه المكتبة تنظّف كل ذلك باستدعاء واحد.

## المميزات

- إزالة التطويل/الكشيدة (ـ) حتى داخل الكلمات
- حذف التشكيل العربي عند الطلب (الحركات والتنوين والشدة والسكون)
- تحويل الأرقام العربية المشرقية (٠١٢٣٤٥٦٧٨٩) إلى الأرقام الغربية وبالعكس
- توحيد المسافات المتكررة إلى مسافة واحدة
- تعمل كمكتبة بايثون وكأداة سطر أوامر

## مثال

```python
from tidy_arabic import clean

clean("  بِسْمِ اللَّهِ  العــدد: ٧٨٩  ", diacritics=True, digits="western")
# 'بسم الله العدد: 789'
```

ومن سطر الأوامر:

```bash
$ echo "العــربية  ١٢٣" | tidy-arabic --digits western
العربية 123
```

الرخصة: MIT. يطوّرها محمود فخري (Prof027@gmail.com).

</div>
