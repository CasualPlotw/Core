# lexer.py
from tokens import *

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = -1
        self.current_char = None
        self.advance()

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def make_tokens(self):
        tokens = []

        while self.current_char is not None:
            if self.current_char in ' \t':
                self.advance()
            elif self.current_char.isdigit():
                tokens.append(self.make_number())
            elif self.current_char.isalpha(): # Yeni: Eğer harf ile başlıyorsa kelime oku
                tokens.append(self.make_identifier())
            elif self.current_char == '+':
                tokens.append(Token(TOKEN_PLUS)); self.advance()
            elif self.current_char == '-':
                tokens.append(Token(TOKEN_MINUS)); self.advance()
            elif self.current_char == '*':
                tokens.append(Token(TOKEN_MUL)); self.advance()
            elif self.current_char == '/':
                tokens.append(Token(TOKEN_DIV)); self.advance()
            elif self.current_char == '=': # Yeni: Eşittir token'ı
                tokens.append(Token(TOKEN_EQUALS)); self.advance()
            elif self.current_char == '(':
                tokens.append(Token(TOKEN_LPAREN)); self.advance()
            elif self.current_char == ')':
                tokens.append(Token(TOKEN_RPAREN)); self.advance()
            else:
                char = self.current_char
                raise Exception(f"Geçersiz Karakter Hatası: '{char}'")

        tokens.append(Token(TOKEN_EOF))
        return tokens

    def make_number(self):
        num_str = ''
        while self.current_char is not None and self.current_char.isdigit():
            num_str += self.current_char
            self.advance()
        return Token(TOKEN_INT, int(num_str))

    def make_identifier(self):
        """Yeni: Harfleri yan yana getirerek değişken adı veya 'degisken' kelimesini yakalar"""
        id_str = ''
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            id_str += self.current_char
            self.advance()
        return Token(TOKEN_IDENTIFIER, id_str)