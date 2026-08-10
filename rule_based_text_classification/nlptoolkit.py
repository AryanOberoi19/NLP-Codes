import math
import string
from collections import Counter


def to_lower(text):
    return text.lower()


def remove_punctuation(text):
    for mark in string.punctuation:
        text = text.replace(mark, " ")
    return text


def remove_numbers(text):
    for digit in "0123456789":
        text = text.replace(digit, " ")
    return text


def clean_text(text):
    text = to_lower(text)
    text = remove_numbers(text)
    text = remove_punctuation(text)
    return " ".join(text.split())



def sent_tokenize(text):
    sentences = []
    sentence = ""
    for character in text:
        sentence = sentence + character
        if character in ".!?":
            sentences.append(sentence.strip())
            sentence = ""
    if sentence.strip():
        sentences.append(sentence.strip())
    return sentences


def word_tokenize(text):
    words = []
    for word in text.split():
        word = word.strip(string.punctuation)
        if word:
            words.append(word)
    return words



STOPWORDS = {
    "about", "after", "again", "against", "all", "also", "and", "any", "are",
    "back", "because", "been", "before", "being", "between", "both", "but",
    "came", "can", "come", "could", "did", "didn", "does", "doing", "don",
    "down", "during", "each", "even", "few", "first", "for", "from",
    "further", "get", "had", "has", "have", "having", "her", "here", "him",
    "himself", "his", "how", "into", "its", "itself", "just", "know", "last",
    "like", "made", "make", "many", "may", "might", "more", "most", "much",
    "must", "new", "not", "now", "off", "old", "once", "one", "only", "other",
    "our", "out", "over", "own", "people", "said", "same", "say", "says",
    "see", "she", "should", "since", "some", "still", "such", "take", "than",
    "that", "the", "their", "them", "themselves", "then", "there", "these",
    "they", "think", "this", "those", "three", "through", "time", "told",
    "too", "two", "under", "until", "very", "was", "way", "well", "were",
    "what", "when", "where", "which", "while", "who", "why", "will", "with",
    "would", "year", "years", "you", "your",
}



def remove_stopwords(words):
    return [w for w in words if w not in STOPWORDS and len(w) > 2]



SUFFIXES = [("ization", ""), ("ational", ""), ("iveness", ""), ("ation", ""),
            ("ments", ""), ("ness", ""), ("ment", ""), ("tion", ""), ("ing", ""),
            ("ies", "y"), ("ers", ""), ("est", ""), ("ful", ""), ("ous", ""),
            ("ive", ""), ("ity", ""), ("ed", ""), ("es", ""), ("er", ""),
            ("ly", ""), ("s", "")]


def stem(word):
    for _ in range(2):
        for suffix, replacement in SUFFIXES:
            if word.endswith(suffix) and len(word) - len(suffix) >= 4:
                word = word[:-len(suffix)] + replacement
                break
    if len(word) > 3 and word[-1] == word[-2]:
        word = word[:-1]
    return word


def stem_words(words):
    return [stem(w) for w in words]



def word_frequency(words):
    return Counter(words)



def preprocess(text):
    words = word_tokenize(clean_text(text))
    words = remove_stopwords(words)
    return stem_words(words)



def accuracy(y_true, y_pred):
    correct = sum(1 for a, b in zip(y_true, y_pred) if a == b)
    return correct / len(y_true)



def one_hot_encode(document, vocabulary):
    one_hot_vector = [0] * len(vocabulary)
    for i, word in enumerate(vocabulary):
        if word in document:
            one_hot_vector[i] = 1
    return one_hot_vector


def label_encode_document(document, label_map):
    return [label_map[word] for word in document if word in label_map]


def bag_of_words_encode(document, vocabulary):
    bow_vector = [0] * len(vocabulary)
    for word in document:
        if word in vocabulary:
            bow_vector[vocabulary.index(word)] += 1
    return bow_vector



def tf(word, document):
    return document.count(word) / len(document)


def idf(word, documents):
    return math.log(len(documents) / sum(1 for document in documents if word in document))


def tf_idf(word, document, documents):
    return tf(word, document) * idf(word, documents)