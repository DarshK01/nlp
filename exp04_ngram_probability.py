from collections import defaultdict
import math

def generate_ngrams(tokens, n):
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]

def count_ngrams(tokens, n):
    ngrams = generate_ngrams(tokens, n)
    freq = defaultdict(int)
    for gram in ngrams:
        freq[gram] += 1
    return freq

def calculate_ngram_probability(sentence, corpus, n):
    sentence_tokens = sentence.lower().split()
    corpus_tokens = corpus.lower().split()
    vocab = set(corpus_tokens)
    vocab_size = len(vocab)

    ngram_counts = count_ngrams(corpus_tokens, n)
    n_minus1_counts = count_ngrams(corpus_tokens, n-1) if n > 1 else None

    sentence_ngrams = generate_ngrams(sentence_tokens, n)
    prob_log_sum = 0.0

    for gram in sentence_ngrams:
        count_ngram = ngram_counts[gram]
        if n == 1:
            total_unigrams = sum(ngram_counts.values())
            prob = (count_ngram + 1) / (total_unigrams + vocab_size)
        else:
            prefix = gram[:-1]
            count_prefix = n_minus1_counts[prefix] if prefix in n_minus1_counts else 0
            prob = (count_ngram + 1) / (count_prefix + vocab_size)
        prob_log_sum += math.log(prob)

    return math.exp(prob_log_sum)

user_corpus = "I love travelling and I want to go to this year's IV."
user_sentence = "I will go to the IV if they go to kerela this time."
n = 2

probability = calculate_ngram_probability(user_sentence, user_corpus, n)
print("=== N-gram Sentence Probability Calculator ===")
print("Corpus:", user_corpus)
print("Sentence to evaluate:", user_sentence)
print(f"Calculated {n}-gram probability of the sentence:")
print(f"-> Probability: {probability:.16e}")
