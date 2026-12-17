# Arabic Regex - NLP Lecture 2

تطبيق عملي لمحاضرة التعابير النمطية (Regular Expressions) لمعالجة النصوص العربية باستخدام مكتبة `re` في بايثون، بالإضافة إلى حلول التمارين العملية.

## هيكل الملفات

- `arabic_regex_nlp.ipynb`: دفتر Jupyter يحتوي على تطبيق أمثلة المحاضرة وحلول التمارين الخمسة مع المخرجات.
- `arabic_utils.py`: وحدة بايثون منظمة تضم دوال التنظيف والتوحيد والاستخراج الجاهزة للاستيراد وإعادة الاستخدام.

## التشغيل

يمكن تشغيل الدفتر مباشرة عبر Jupyter Notebook أو Google Colab، أو استيراد الدوال من `arabic_utils.py`:

```python
from arabic_utils import clean_arabic, extract_yemeni_phones, count_tweet_elements

print(clean_arabic("تطبييييق عملي على معالجة اللغـات! #NLP"))
print(extract_yemeni_phones("تواصل عبر ٧٧١٢٣٤٥٦٧ أو +967735112233"))
```

## المتطلبات

- Python 3.8+ (يعتمد الكود على المكتبات القياسية `re` و `string` فقط بدون حزم خارجية).
