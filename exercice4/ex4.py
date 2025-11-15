import re
def is_valid_email(email:str)->bool:
    pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern,email) is not None
def extract_domain(email:str)->str:
    return email.split('@')[1] if '@' in email else None
def extract_username(email:str)->str:
    return email.split('@')[0] if '@' in email else None
def find_emails_in_file(path:str)->list:
    pattern=r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9_]+\.[a-zA-Z]{2,}'
    emails=[]
    with open(path,'r',encoding='utf-8') as f:
        text=f.read()
        emails=re.findall(pattern,text)
    return emails
emails=find_emails_in_file("email.txt")
valid_emails=[e for e in emails if is_valid_email(e)]
domains={}
for e in valid_emails:
    domain=extract_domain(e)
    if domain not in domains:
        domains[domain]=[]
    domains[domain].append(e)
for domain,ems in domains.items():
    with open(f'{domain}.txt','w',encoding='utf-8') as f:
        for e in ems:
            f.write(e+"\n")
