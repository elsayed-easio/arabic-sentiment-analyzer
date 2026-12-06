"""محلل المشاعر العربي - Arabic Sentiment Analyzer

تصنيف نص عربي إلى إيجابي / سلبي / محايد باستخدام قاموس كلمات
مع التعامل مع النفي (مثل: "مش حلو" أو "ليس جيدا").
"""
import re
import sys

POSITIVE = {
    "جميل", "رائع", "ممتاز", "حلو", "جيد", "مفيد", "سعيد", "حب", "احب",
    "أحب", "ممتع", "عظيم", "مذهل", "نجح", "شكرا", "تحفة", "كويس", "جامد", "رائعة", "جميلة", "ممتعة", "مفيدة",
}
NEGATIVE = {
    "سيء", "وحش", "سخيف", "حزين", "ضعيف", "فاشل", "مزعج", "كره", "اكره",
    "أكره", "ممل", "بطيء", "خايب", "رديء", "مشكلة", "خسارة", "سيئة", "سخيفة", "مزعجة", "مملة",
}
NEGATIONS = {"لا", "مش", "ليس", "ما", "لم", "لن", "غير", "مو"}

DIACRITICS = re.compile(r"[ً-ْـ]")
WORD_RE = re.compile(r"[ء-ي]+")


def tokenize(text: str) -> list[str]:
    """يقسم النص إلى كلمات بعد إزالة التشكيل."""
    return WORD_RE.findall(DIACRITICS.sub("", text))


def score(text: str) -> int:
    """يحسب درجة المشاعر: موجب = إيجابي، سالب = سلبي.

    لو جاءت كلمة نفي قبل كلمة مشاعر مباشرة تنعكس قيمتها.
    """
    words = tokenize(text)
    total = 0
    for i, word in enumerate(words):
        value = 1 if word in POSITIVE else -1 if word in NEGATIVE else 0
        if value and i > 0 and words[i - 1] in NEGATIONS:
            value = -value
        total += value
    return total


def classify(text: str) -> str:
    """يرجع: positive أو negative أو neutral."""
    s = score(text)
    return "positive" if s > 0 else "negative" if s < 0 else "neutral"


def main() -> None:
    text = " ".join(sys.argv[1:]) or sys.stdin.read()
    print(f"التصنيف: {classify(text)} (الدرجة: {score(text)})")


if __name__ == "__main__":
    main()
