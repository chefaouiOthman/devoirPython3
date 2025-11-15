import os
import string
def read_file(path:str)->str:
    with open(path,'r',encoding='utf-8') as file:
        return file.read()
def write_file(path:str,lines:list):
    with open(path,'w',encoding='utf-8') as file:
        for line in lines:
            file.write(f"{line}\n")

def list_txt_files(folder:str):
    return[f for f in os.listdir(folder) if f.endswith(".txt")]

def normalize_text(text:str) -> str:
    text=text.lower()
    text=text.translate(str.maketrans("","",string.punctuation))
    return text
def count_words(words:list)->dict:
    counts={}
    for word in words:
        counts[word]=counts.get(word,0)+1
    return counts
def write_glossary(word_dict:dict,output:str):
    with open(output,"w",encoding='utf-8') as f:
        for word in sorted(word_dict.keys()):
            f.write(f"{word}\t{word_dict[word]}\n")
def generate_glossary(folder: str, output: str = "glossary.txt"):
    all_words = []
    for filename in list_txt_files(folder):
        filepath = os.path.join(folder, filename)
        text = read_file(filepath)
        text = normalize_text(text)
        words = text.split()
        all_words.extend(words)

    word_dict = count_words(all_words)
    write_glossary(word_dict, output)

generate_glossary("mon_dossier_txt")
