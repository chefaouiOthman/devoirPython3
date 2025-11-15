import string
def clean_text(text:str):
    cleaned=""
    for char in text:
        if char not in string.punctuation:
            cleaned += char
    cleaned=cleaned.lower()
    cleaned=" ".join(cleaned.split())
    return cleaned
def count_words(text:str):
    words = text.split()
    return len(words)
def most_common_words(texxt:str,top: int =5):
    words = texxt.split()
    freq={}
    for w in words:
        if w in freq.keys():
            freq[w]+=1
        else:
            freq[w]=1
    sorted_words=sorted(freq.items(),key=lambda x:x[1],reverse=True)
    return sorted_words[:top]
def save_report(filename:str,content:str):
    with open(filename,"w",encoding="utf-8") as f:
        #on fait encoding pour bien lire les accents , emojis..
        f.write(content)
