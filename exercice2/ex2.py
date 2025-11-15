def render_template(template:str,output_path:str,context:dict):
    lines=[]
    with open(template, 'r') as f:
        for line in f:
            for key,value in context.items():
                line = line.replace(f"{{{{{key}}}}}",str(value))
            lines.append(line)
    with open(output_path, 'w') as f:
        for line in lines:
            f.write(f'{line}\n')
render_template("template.txt","after.txt",{"nom":"othman","age":20})
