from sentiment import classify, score


def test_positive():
    assert classify("الفيلم رائع وممتع") == "positive"


def test_negative():
    assert classify("الخدمة سيئة جدا") == "negative"


def test_negation_flips():
    assert classify("الفيلم مش حلو") == "negative"
    assert classify("المطعم مش وحش") == "positive"


def test_neutral():
    assert classify("ذهبت إلى المدرسة") == "neutral"
    assert score("") == 0
