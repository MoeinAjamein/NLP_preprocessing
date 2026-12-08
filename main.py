import nltk
import string
import re
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import wordnet
from nltk import pos_tag

# 0. Download NLTK resources (uncomment for first run)
# nltk.download('punkt', quiet=True)
# nltk.download('punkt_tab', quiet=True)
# nltk.download('averaged_perceptron_tagger_eng', quiet=True)
# nltk.download('wordnet', quiet=True)
# nltk.download('omw-1.4', quiet=True)

text = """Hello! My name is Moein Ajamein, and I was born on November 25, 2004.
I am 170 cm tall and weigh 60 kg. You can reach me at moeinajamein@gmail.com.
I am an adventurous and open-minded person who is highly resourceful when solving problems.
My friends describe me as gregarious and witty. I love learning new things 🚀 and sharing bright ideas 💡.
My favorite emoji is 😕. #NLP #DataScience #AI"""

pattern = r'\b(\d+(?:\.\d+)?)\s*(cm|kg|g|m|mm|km|lb|lbs|ft|in|oz)\b'
text_processed = re.sub(pattern, r'\1\2', text, flags=re.IGNORECASE)

# 1. Sentence Splitting
print("--- 1. Sentence Splitting ---")
sentences = sent_tokenize(text_processed)
for i, sent in enumerate(sentences):
    print(f"Sentence {i+1}: {sent}")

# 2. Tokenization
print("\n--- 2. Tokenization ---")
tokens = word_tokenize(text_processed)
print(tokens)

# Clean tokens: Remove punctuation, keep emojis
clean_tokens = [word for word in tokens if word not in string.punctuation ]
# print("\n--- Clean Tokens ---")
# print(clean_tokens)

# 3. Stemming
print("\n--- 3. Stemming ---")
stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in clean_tokens]
print(stemmed_words)

# 4. Lemmatization
print("\n--- 4. Lemmatization ---")

# Get POS tags for all words at once
tagged_tokens = pos_tag(clean_tokens)

lemmatizer = WordNetLemmatizer()
lemmatized_words = []

for word, tag in tagged_tokens:
    # Map NLTK POS tags to WordNet tags
    tag_first_letter = tag[0].upper()
    tag_dict = {"J": wordnet.ADJ, "N": wordnet.NOUN, "V": wordnet.VERB, "R": wordnet.ADV}
    
    # Default to NOUN if tag is unknown
    wordnet_pos = tag_dict.get(tag_first_letter, wordnet.NOUN)
    
    # Apply lemmatization with POS
    lemmatized_word = lemmatizer.lemmatize(word, pos=wordnet_pos)
    lemmatized_words.append(lemmatized_word)

print(lemmatized_words)