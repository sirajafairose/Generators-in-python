#Lazy Dictionary Translator

# --- Mock translation dictionary ---
translation_dict = {
    "hello": "ஹலோ",
    "world": "உலகம்",
    "cat": "பூனை",
    "dog": "நாய்",
    "love": "காதல்"
}

words_to_translate = ["hello", "world", "apple", "dog", "moon"]

# --- Generator expression for lazy translation ---
def lazy_translate(words):
    for word in words:
        if word not in translation_dict:
            continue  # skip unknown words
        yield word           # yield original word
        yield translation_dict[word]  # yield translated word


# --- Using the generator ---
print("Lazy English → Tamil translation:")
for item in lazy_translate(words_to_translate):
    print(item)

