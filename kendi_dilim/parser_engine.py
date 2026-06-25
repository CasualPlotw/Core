# parser_engine.py
from tokens import *

# Yeni Düğümler (Node'lar)
class VarAssignNode:
    """Değişken atama düğümü: degisken isim = değer"""
    def __init__(self, var_name_tok, value_node):
        self.var_name_tok = var_name_tok
        self.value_node = value_node
    def __repr__(self):
        return f'(SET {self.var_name_tok.value} = {self.value_node})'

class VarAccessNode:
    """Değişkeni çağırma düğümü: x"""
    def __init__(self, var_name_tok):
        self.var_name_tok = var_name_tok
    def __repr__(self):
        return f'(GET {self.var_name_tok.value})'

class NumberNode:
    def __init__(self, tok): self.tok = tok
    def __repr__(self): return f'{self.tok.value}'

class BinOpNode:
    def __init__(self, left_node, op_tok, right_node):
        self.left_node = left_node
        self.op_tok = op_tok
        self.right_node = right_node
    def __repr__(self):
        return f'({self.left_node} {self.op_tok.type} {self.right_node})'

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.tok_idx = -1
        self.advance()

    def advance(self):
        self.tok_idx += 1
        if self.tok_idx < len(self.tokens):
            self.current_tok = self.tokens[self.tok_idx]
        return self.current_tok

    def parse(self):
        return self.expr()

    def factor(self):
        tok = self.current_tok

        if tok.type == TOKEN_INT:
            self.advance()
            return NumberNode(tok)
            
        elif tok.type == TOKEN_IDENTIFIER: # Yeni: Hafızadan değişken değerini çağırma
            self.advance()
            return VarAccessNode(tok)
            
        elif tok.type == TOKEN_LPAREN:
            self.advance()
            expr = self.expr()
            if self.current_tok.type == TOKEN_RPAREN:
                self.advance()
                return expr
            else:
                raise Exception("Hata: Sağ parantez ')' eksik!")

        raise Exception(f"Sözdizimi Hatası: Beklenmeyen token '{tok.type}'")

    def term(self):
        left = self.factor()
        while self.current_tok.type in (TOKEN_MUL, TOKEN_DIV):
            op_tok = self.current_tok
            self.advance()
            right = self.factor()
            left = BinOpNode(left, op_tok, right)
        return left

    def expr(self):
        # Yeni: Eğer satır 'degisken' anahtar kelimesiyle başlıyorsa atama moduna geç
        if self.current_tok.type == TOKEN_IDENTIFIER and self.current_tok.value == "degisken":
            self.advance() # 'degisken' kelimesini geç

            if self.current_tok.type != TOKEN_IDENTIFIER:
                raise Exception("Hata: 'degisken' kelimesinden sonra bir isim gelmeli!")
            
            var_name = self.current_tok
            self.advance() # İsmi geç

            if self.current_tok.type != TOKEN_EQUALS:
                raise Exception("Hata: Değişken tanımında '=' eksik!")
            
            self.advance() # '=' işaretini geç
            value = self.expr() # Atanacak değeri hesapla
            return VarAssignNode(var_name, value)

        # Değişken atama değilse normal matematik işlemidir
        left = self.term()
        while self.current_tok.type in (TOKEN_PLUS, TOKEN_MINUS):
            op_tok = self.current_tok
            self.advance()
            right = self.term()
            left = BinOpNode(left, op_tok, right)
        return left