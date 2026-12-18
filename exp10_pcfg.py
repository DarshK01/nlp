# Install first: pip install nltk
import nltk
from nltk import PCFG
from nltk.parse import ViterbiParser

# Define a Probabilistic Context-Free Grammar (PCFG)
grammar = PCFG.fromstring("""
S -> NP VP [1.0]
NP -> Det Noun [0.6] | Name [0.4]
VP -> Verb NP [0.5] | Verb [0.5]
Det -> 'a' [0.5] | 'the' [0.5]
Noun -> 'dog' [0.5] | 'cat' [0.5]
Name -> 'John' [1.0]
Verb -> 'sees' [1.0]
""")

# Create a parser using the ViterbiParser algorithm (finds most probable parse)
parser = ViterbiParser(grammar)

# Input sentence
sentence = ['John', 'sees', 'a', 'dog']
print("Sentence:", ' '.join(sentence))
print("\nParsing and Probability Calculation:\n")

# Parse the sentence
for tree in parser.parse(sentence):
    print("Most Probable Parse Tree:")
    print(tree)
    print("\nPretty Printed Tree:")
    tree.pretty_print()

    # Calculate probability of the tree
    probability = tree.prob()
    print(f"\nProbability of this parse tree: {probability:.8f}")
