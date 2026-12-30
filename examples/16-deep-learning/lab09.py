from transformers import AutoTokenizer
t=AutoTokenizer.from_pretrained("distilbert/distilbert-base-uncased")
print(t.tokenize("Hello AI school"))
