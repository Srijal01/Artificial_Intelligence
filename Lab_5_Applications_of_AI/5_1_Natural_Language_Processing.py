#Use library tools like NLTK to illustrate concepts of Natural Language Processing. 
import nltk 
from nltk.tokenize import word_tokenize 
from nltk import pos_tag 
# Download only if not already present 
try: 
    nltk.data.find('tokenizers/punkt') 
except LookupError: 
    nltk.download('punkt') 
try: 
    nltk.data.find('taggers/averaged_perceptron_tagger_eng') 
except LookupError: 
    nltk.download('averaged_perceptron_tagger_eng') 
# Sample sentence 
sentence = "The quick brown fox jumps over the lazy dog." 
# Tokenize the sentence 
tokens = word_tokenize(sentence) 
print("Tokens:", tokens) 
# Part-of-Speech Tagging 
pos_tags = pos_tag(tokens) 
print("POS Tags:", pos_tags)