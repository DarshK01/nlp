import re

sample_text = """Natural Language Processing (NLP) is a fascinating field of Artificial Intelligence. It allows computers to understand, interpret, and
generate human language.
From chatbots like Siri and Alexa, to translation services like Google Translate- NLP is everywhere! Can machines truly understand us? That's a question
researchers are still working on.
Every time we send a message, write an email, or post on social media, NLP is at play. It helps filter spam, detect hate speech, and even predict the next word
we're going to type.
In customer service, NLP powers automated replies, ticket sorting, and sentiment analysis. Doctors use NLP to analyze patient records; lawyers use it to scan
thousands of documents.
But NLP isn't perfect. Sarcasm, cultural nuances, and mixed languages pose a challenge. How can a machine understand tone? Or humor? What about local
expressions and dialects?"""

# 1. Sentence Tokenization
sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', sample_text) if s.strip()]
print("Sentence Tokenization:\n", sentences)
print("\nNumber of sentences:", len(sentences))

# 2. Word Tokenization
words = re.findall(r'\b\w+\b', sample_text)
print("\nWord Tokenization:\n", words[:20], "... (truncated)")
print("\nNumber of words:", len(words))

# 3. Line Tokenization
lines = sample_text.split('\n')
print("\nNumber of lines:", len(lines))

# 4. Punctuation Tokenization
punctuations = re.findall(r'[^\w\s]', sample_text)
print("\nNumber of punctuation marks:", len(punctuations))

# 5. Space Tokenization
space_tokens = sample_text.split(' ')
print("\nNumber of space tokens:", len(space_tokens))

# --- TYPE-TOKEN RATIO (TTR) ---
ttr_corpus = """Python is a popular programming language for data science and
machine learning. The football match last night was intense and full of surprises.
Artificial intelligence is transforming industries across the world. I love
watching movies on weekends with my family. Regular exercise and a balanced diet
are essential for good health. The new smartphone model has amazing features and
great performance. Cricket is considered a religion in many countries. Space
exploration helps us understand the universe better. Music has the power to heal
and connect people emotionally. E-commerce has changed the way people shop for
products."""

text_clean = ttr_corpus.lower()
text_clean = re.sub(r'[^a-z\s]', '', text_clean)
tokens = text_clean.split()
types = set(tokens)
ttr = len(types) / len(tokens)

print("\n--- TTR Analysis ---")
print("Total tokens:", len(tokens))
print("Unique types:", len(types))
print("Type-Token Ratio (TTR):", round(ttr, 3))
