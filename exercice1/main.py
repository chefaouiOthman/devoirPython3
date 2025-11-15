from textutils import *
with open("input.txt","r",encoding="utf-8") as f:
    #encoding pour bien lire les accents...
    text1=f.read()
cleaned=clean_text(text1)
word_count=count_words(cleaned)
top_words=most_common_words(cleaned)
report_content=f"""
Nombre de mots: {word_count}
Top 5 des mots: {top_words}
Texte nettoye:{cleaned}
"""
save_report("report.txt",report_content)