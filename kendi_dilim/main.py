# main.py
from lexer import Lexer
from parser_engine import Parser
from interpreter import Interpreter

def main():
    print("--- Core v2.0 (Hafıza Desteği aktif) ---")
    
    # Interpreter'ı dışarıda kuruyoruz ki hafıza silinmesin
    interpreter = Interpreter()

    while True:
        try:
            text = input("Core > ")
            if text.strip() == "exit": break
            if not text.strip(): continue

            lexer = Lexer(text)
            tokens = lexer.make_tokens()

            parser = Parser(tokens)
            ast = parser.parse()

            result = interpreter.visit(ast)
            print("Sonuç:", result)

        except Exception as e:
            print(e)

if __name__ == "__main__":
    main()