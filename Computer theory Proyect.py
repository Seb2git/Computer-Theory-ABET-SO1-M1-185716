import regex

keywords = {
    "int"  :"INT",
    "bool" :"BOOL",
    
    "true" :"TRUE",
    "false":"FALSE",
    
    "while":"WHILE",
    
    "if"   :"IF",
    "else" :"ELSE",
    
    "print":"PRINT",
    }

rules = [
    ("VAR"     , r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("NUM"    , r"[0-9]+"),
    
    ("ASSIGN" , r"="),
    
    ("COMPAR" , r"=="),
    ("COMPAR" , r"<"),
    ("COMPAR" , r">"),
    ("COMPAR" , r"<="),
    ("COMPAR" , r">="),
    ("COMPAR" , r"!="),
    
    ("EQUAT"  , r"\+"),
    ("EQUAT"  , r"\-"),
    ("EQUAT"  , r"\*"),
    ("EQUAT"  , r"/"),
    
    ("LOGIC"  , r"\&\&"),
    ("LOGIC"  , r"\|\|"),
    ("LOGIC"  , r"!"),
    
    ("OP_PAR" , r"\("),
    ("CL_PAR" , r"\)"),
    ("OP_BRAC", r"{"),
    ("CL_BRAC", r"}"),
    
    ("COMMA"  , r"\,"),
    ("DOT"    , r"\."),
    ("SEMICOL", r"\;"),
    ("SPACE"  , r"\s")]

def tokenize(text):
    tokens   = []
    position = 0
    
    while position < len(text):
        for token_type, pattern in rules:
            match = regex.match(pattern, text[position:])
            
            if match:
                value = match.group()
                
                if token_type == "SPACE":
                    position = position + 1
                else:
                    if token_type == "VAR":
                        token_type = keywords.get(value, "VAR")
                    elif token_type == "NUM":
                        token_type = keywords.get(value, "NUM")
                
                    elif token_type == "ASSIGN":
                        token_type = keywords.get(value, "ASSIGN")
                
                    elif token_type == "COMPAR":
                        token_type = keywords.get(value, "COMPAR")
                    
                    elif token_type == "EQUAT":
                        token_type = keywords.get(value, "EQUAT")
                    
                    elif token_type == "LOGIC":
                        token_type = keywords.get(value, "LOGIC")
                    
                    elif token_type == "OP_PAR":
                        token_type = keywords.get(value, "OP_PAR")
                    elif token_type == "CL_PAR":
                        token_type = keywords.get(value, "CL_PAR")
                    elif token_type == "OP_BRAC":
                        token_type = keywords.get(value, "OP_BRAC")
                    elif token_type == "CL_BRAC":
                        token_type = keywords.get(value, "CL_BRAC")
                    
                    elif token_type == "COMMA":
                        token_type = keywords.get(value, "COMMA")
                    elif token_type == "DOT":
                        token_type = keywords.get(value, "DOT")
                    elif token_type == "SEMICOL":
                        token_type = keywords.get(value, "SEMICOL")
                    else:
                        print("error en "+str(position))
                        position = position + 1
                        break
                    tokens.append((token_type, value))
                    position = position + len(value)
                    break
                    
    return(tokens)

def parse(tokens):
    parsed = ""
    actual = []
    numlinea = 0
    for token in tokens:
        actual.append(token[0])
        
        if (token[0] == "SEMICOL"):
            accion = actual[0]
            unexpected = True
            
            if accion == "VAR":
                expected = [
                ["VAR","ASSIGN","NUM", "SEMICOL"],
                ["VAR","ASSIGN","BOOL","SEMICOL"]]
                
                for expect in expected:
                    if actual == expect:
                        unexpected = False
                        parsed = parsed + "{'node': 'Assignment', 'target': '"+str(tokens[0][1])+"', 'value': {'node': 'IntegerLiteral', 'value': "+str(tokens[2][1])+"}}"
            
            numlinea = numlinea + 1
            actual = []
            if unexpected:
                raise SyntaxError("Invalid assignment in line "+str(numlinea) )
            
    return parsed


#tests previos
#"x=13;"
testtext = "x=13; y 12;" #borrar cuando se prepare el ultimo test
"""
int x,y;
x = 13;
a = 12;
if (true && x > a || !false){
    print(a)
    }}
"""
testToknz = (tokenize(testtext))
print(testToknz)
print(parse(testToknz))

