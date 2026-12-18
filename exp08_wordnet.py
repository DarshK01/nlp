# Install first: pip install nltk
from nltk.corpus import wordnet
import nltk

# Download WordNet data (only needed once)
nltk.download('wordnet')

# Take user input
word = input("Enter a word:")

# Get all synsets (word senses)
synsets = wordnet.synsets(word)

if not synsets:
    print("No entries found for this word.")
else:
    print(f"\nWordNet Information for '{word}':\n")
    print(f"Polysemy: The word '{word}' has {len(synsets)} different meanings.\n")
    for i, syn in enumerate(synsets, 1):
        print(f"Synset: {syn.name()}")
        print(f"Definition: {syn.definition()}")
        examples = syn.examples()
        if examples:
            print(f"Examples: {examples}")
        print()

    # Collect synonyms and antonyms
    synonyms = set()
    antonyms = set()
    for syn in synsets:
        for lemma in syn.lemmas():
            synonyms.add(lemma.name())
            if lemma.antonyms():
                antonyms.add(lemma.antonyms()[0].name())
    print("Synonyms: ", ",".join(synonyms) if synonyms else "None found")
    print("Antonyms: ", ",".join(antonyms) if antonyms else "None found")

    # Explore hypernyms and hyponyms for the first meaning
    main_synset = synsets[0]
    print(f"\nHypernyms (broader terms for '{word}'):")
    for hyper in main_synset.hypernyms():
        print("-", hyper.name(), ":", hyper.definition())
    print(f"\nHyponyms (narrower terms for '{word}'):")
    for hypo in main_synset.hyponyms():
        print("-", hypo.name(), ":", hypo.definition())

    # Explore meronymy
    print(f"\nMeronyms (parts of '{word}'):")
    for mero in main_synset.part_meronyms():
        print("-", mero.name(), ":", mero.definition())
