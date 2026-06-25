# Core v2.0 - Kendi Programlama Dilimiz 🚀

Python kullanılarak sıfırdan geliştirilmiş, Türkçe anahtar kelimeler barındıran ve canlı bir bellek (hafıza) yönetimine sahip hafif siklet bir yorumlayıcı (interpreter) projesi.

## ✨ Özellikler
* **Lexical Analysis (Lexer):** Girdileri karakter karakter inceleyerek anlamlı Token'lara böler.
* **Abstract Syntax Tree (Parser):** Matematiksel işlem önceliklerini (çarpma/bölme, parantezler) hiyerarşik bir ağaç yapısına dönüştürür.
* **Hafıza Yönetimi (Interpreter):** `degisken` anahtar kelimesiyle dinamik olarak bellek ataması yapabilir ve bu değişkenleri matematiksel işlemlerde kullanabilir.

## 🛠️ Dil Yapısı ve Örnek Kullanım

Dilimizi çalıştırdıktan sonra terminal üzerinden doğrudan değişken tanımlayabilir ve işlem öncelikli matematiksel hesaplamalar yapabilirsiniz:

```text
Core > degisken x = 15
Sonuç: 15

Core > degisken y = 5
Sonuç: 5

Core > (x + y) * 2
Sonuç: 40
