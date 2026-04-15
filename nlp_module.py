import string
from collections import Counter

hindi_stopwords = ["है", "और", "को", "में", "का", "की", "के", "मैं"]

def preprocess_text(text):
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = text.split()
    filtered = [word for word in tokens if word not in hindi_stopwords]
    return tokens, filtered

def word_frequency(tokens):
    return Counter(tokens)

def generate_ngrams(tokens, n=2):
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]

def extract_keywords(freq_dict, top_n=3):
    return freq_dict.most_common(top_n)

def char_frequency(text):
    return Counter(text)

def sentence_length(text):
    return len(text.split())

def is_hindi(text):
    for char in text:
        if '\u0900' <= char <= '\u097F':
            return True
    return False

positive_words = [
    "अच्छा", "पसंद", "खुश", "बेहतरीन", "उत्कृष्ट", "शानदार",
    "सुंदर", "मजबूत", "सफल", "प्रसन्न", "आनंद", "संतुष्ट",
    "लाभदायक", "प्रभावी", "उपयोगी", "श्रेष्ठ", "सकारात्मक",
    "रोचक", "आकर्षक", "तेज", "विश्वसनीय", "सरल"
]

negative_words = [
    "बुरा", "नफरत", "खराब", "बेकार", "कमजोर", "असफल",
    "दुखी", "समस्या", "कठिन", "नकारात्मक", "अप्रभावी",
    "अनुपयोगी", "घटिया", "धीमा", "गलत", "भारी",
    "जटिल", "असंतुष्ट", "नुकसान", "त्रुटि", "अव्यवस्थित"
]
def sentiment(text):
    score = 0
    tokens, _ = preprocess_text(text)

    for word in tokens:
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"