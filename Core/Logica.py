import re 
from Util.Constantes import SQL_KEYWORDS

class Token:
    def __init__(self, tipo: str, valor: str):
        self.tipo = tipo
        self.valor = valor
        
    def  __str__(self):
            return f"[{self.tipo}] '{self.valor}'"
            
    
    
class AnalizadorLexico:
    def __init__(self):
        self.reservadas = [("ESPACIO EN BLANCO", r"\s+"),
            ("PALABRA CLAVE", r"\b(?:SELECT|FROM|WHERE|INSERT|UPDATE|DELETE|CREATE|TABLE|VALUES|AND|OR|NOT|LIKE|IN|BETWEEN|JOIN|INNER|LEFT|RIGHT|ON|AS|ORDER|BY|GROUP|HAVING|LIMIT|OFFSET|ASC|DESC|NULL|TRUE|FALSE)\b", re.IGNORECASE),
            ("NUMERO", r"\d+(?:\.\d+)?(?:[eE][+-]?\d+)?"),
            ("STRING", r"'(?:[^'\\]|\\.)*'"),
            ("OPERADOR", r"<=|>=|<>|!=|==|[+\-*/=<>]"),
            ("CARACTER ESPECIAL", r"[(),.;]"),
            ("IDENTIFICADOR", r"[a-zA-Z_][a-zA-Z0-9_]*"),]
        
        

    def analizar(self, codigo:str):
        tokens = []
        errores = []
        pos = 0
        
        while pos < len(codigo):
            match = None
            for tipo, patron, *flags in self.reservadas:
                regex = re.compile(patron, *(flags if flags else []))
                match = regex.match(codigo, pos)
                if match:
                    valor = match.group(0)

                    if tipo == "ESPACIO EN BLANCO":
                        pos += len(valor)
                        break


                    if tipo == "IDENTIFICADOR" and valor.upper() in SQL_KEYWORDS:
                        tipo = "PALABRA CLAVE"

                    tokens.append(Token(tipo, valor))
                    pos += len(valor)
                    break

            if not match:
                caracter = codigo[pos]
                errores.append(f"Error léxico: carácter inesperado '{caracter}'")
                tokens.append(Token("CARACTER DESCONOCIDO", caracter))
                pos += 1

        return tokens, errores
