# interpreter.py
from tokens import *

class Interpreter:
    def __init__(self):
        # Dilimizin canlı hafızası (Değişkenler burada saklanacak)
        self.hafiza = {}

    def visit(self, node):
        method_name = f'visit_{type(node).__name__}'
        method = getattr(self, method_name)
        return method(node)

    def visit_NumberNode(self, node):
        return node.tok.value

    def visit_VarAssignNode(self, node):
        """Yeni: Hafızaya değişkeni kaydeder"""
        var_name = node.var_name_tok.value
        value = self.visit(node.value_node)
        self.hafiza[var_name] = value
        return value

    def visit_VarAccessNode(self, node):
        """Yeni: Hafızadan değişkeni okur"""
        var_name = node.var_name_tok.value
        if var_name not in self.hafiza:
            raise Exception(f"Tanımsız Değişken Hatası: '{var_name}' adında bir değişken yok!")
        return self.hafiza[var_name]

    def visit_BinOpNode(self, node):
        left = self.visit(node.left_node)
        right = self.visit(node.right_node)

        if node.op_tok.type == TOKEN_PLUS:   return left + right
        elif node.op_tok.type == TOKEN_MINUS: return left - right
        elif node.op_tok.type == TOKEN_MUL:   return left * right
        elif node.op_tok.type == TOKEN_DIV:
            if right == 0: raise Exception("Hata: Sıfıra bölme hatası!")
            return left // right