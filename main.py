from src.text_tokenize import tokenize
from src.ngram_counts import build_bigram_counts
from src.probabilities import conditional_distribution
from src.predict import predict_greedy, predict_sample

text = "the dog barks . the dog runs ."
tokens = tokenize(text)

bigrams = build_bigram_counts(tokens)

dist = conditional_distribution(bigrams, "dog")
print("Distribution:", dist)

print("Greedy:", predict_greedy(dist))
print("Sample:", predict_sample(dist))
