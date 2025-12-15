
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer

nltk.download('punkt', quiet=True)

def summarize_to_slides(text, num_slides=6):
    sentences = nltk.sent_tokenize(text)
    tfidf = TfidfVectorizer(stop_words='english').fit_transform(sentences)
    scores = tfidf.sum(axis=1).A1
    ranked = sorted(((scores[i], s) for i, s in enumerate(sentences)), reverse=True)

    slides = []
    for _, sent in ranked[:num_slides]:
        words = sent.split()
        slides.append({
            'title': ' '.join(words[:10]),
            'bullets': [' '.join(words[10:22])],
            'notes': sent
        })
    return slides
