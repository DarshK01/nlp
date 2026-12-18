# Install first: pip install spacy
#                python -m spacy download en_core_web_sm
import spacy

# Load the pre-trained English model
nlp = spacy.load('en_core_web_sm')

# Take input from the user
text = input("Enter a sentence or a paragraph: ")

# Process the input text
doc = nlp(text)

# Check if entities were found
if doc.ents:
    print("\n Named Entities, Phrases, and Labels:\n")
    for ent in doc.ents:
        print(f"{ent.text} ({ent.label_})")
else:
    print("\nNo entities found in the input.")
