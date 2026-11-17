"""Kanıt betiği: katı ayrıştırıcı için ön süzgeç (2026-11-18).

Bu ürün kodu değildir. Mimari §6.10'daki ayrıştırıcı sınırlarının uygulanabilir olduğunu gösterir:
`ast.parse` derin tekli operatör ve üs zincirlerinde `MemoryError` verir (3.12 ve 3.14'te ~5.975 tekli
operatör, ~2.989 üs). Özyinelemesiz `tokenize` ile yapılan ön süzgeç bu girdileri `ast.parse`'tan önce
reddeder. Çalıştırma: `python3 -I ayristirici_onsuzgec_kaniti.py` (çıkış kodu 0 = bütün vakalar doğru).
"""
import ast, io, tokenize

MAX_LEN, MAX_DIGITS, MAX_PAREN, MAX_UNARY_RUN, MAX_POW_CHAIN, MAX_DEPTH = 10_000, 4_000, 100, 8, 8, 200
UNARY = {"+", "-", "~"}

class Reject(Exception):
    def __init__(self, code, why): super().__init__(f"{code}: {why}"); self.code = code

def prefilter(src: str) -> None:
    if len(src) > MAX_LEN: raise Reject("RESOURCE_LIMIT", f"uzunluk {len(src)} > {MAX_LEN}")
    if not src.isascii(): raise Reject("PARSE_REJECTED", "ASCII dışı karakter")
    depth = unary_run = pow_chain = 0
    prev = None  # önceki anlamlı belirteç
    try:
        toks = tokenize.generate_tokens(io.StringIO(src).readline)
        for t in toks:
            if t.type in (tokenize.NEWLINE, tokenize.NL, tokenize.ENDMARKER, tokenize.INDENT, tokenize.DEDENT): continue
            s = t.string
            if t.type == tokenize.NUMBER:
                digits = sum(c.isdigit() for c in s)
                if digits > MAX_DIGITS: raise Reject("RESOURCE_LIMIT", f"sayı {digits} basamak > {MAX_DIGITS}")
            if s in "([{": depth += 1
            elif s in ")]}": depth -= 1
            if depth > MAX_PAREN: raise Reject("RESOURCE_LIMIT", f"parantez derinliği > {MAX_PAREN}")
            # tekli operatör: başta, açılış parantezinden, ikili operatörden ya da 'not'tan sonra gelen + - ~ / 'not'
            after_op = prev is None or prev in "([{," or (prev in {"+","-","*","/","**","//","%","==","<=",">=","<",">","!=","not","and","or"})
            is_unary = (s in UNARY and after_op) or s == "not"
            unary_run = unary_run + 1 if is_unary else 0
            if unary_run > MAX_UNARY_RUN: raise Reject("RESOURCE_LIMIT", f"ardışık tekli operatör > {MAX_UNARY_RUN}")
            if s == "**": pow_chain += 1
            elif t.type in (tokenize.NUMBER, tokenize.NAME) or s in ")]}": pass
            elif s not in UNARY: pow_chain = 0 if s not in "([{" else pow_chain
            if s in {"+", "-", "*", "/", "//", "%", ",", "==", "<", ">", "<=", ">=", "!="} and not is_unary: pow_chain = 0
            if pow_chain > MAX_POW_CHAIN: raise Reject("RESOURCE_LIMIT", f"üs zinciri > {MAX_POW_CHAIN}")
            prev = s
    except tokenize.TokenError as e:
        raise Reject("PARSE_REJECTED", f"belirteç hatası: {e.args[0]}")

def parse(src: str) -> ast.Expression:
    prefilter(src)
    try:
        tree = ast.parse(src, mode="eval")
    except SyntaxError as e:
        raise Reject("PARSE_REJECTED", f"sözdizimi: {e.msg}")
    except (MemoryError, RecursionError) as e:   # ikinci savunma hattı; ön süzgeç doğruysa buraya gelinmez
        raise Reject("RESOURCE_LIMIT", f"ayrıştırıcı sınırı: {type(e).__name__}")
    # yinelemeli derinlik ölçümü; birleşmeli + ve * zincirleri düzleştirilmiş sayılır
    stack = [(tree.body, 1)]
    while stack:
        node, d = stack.pop()
        if d > MAX_DEPTH: raise Reject("RESOURCE_LIMIT", f"ağaç derinliği > {MAX_DEPTH}")
        for child in ast.iter_child_nodes(node):
            flat = (isinstance(node, ast.BinOp) and isinstance(child, ast.BinOp)
                    and type(node.op) is type(child.op) and isinstance(node.op, (ast.Add, ast.Mult)) and child is node.left)
            stack.append((child, d if flat else d + 1))
    return tree


def _self_test() -> int:
    import sys, time
    bad = {
     "10.000 karakter tekli eksi": "-"*9_999+"1",
     "5.975 tekli eksi (çökme eşiği)": "-"*5_975+"1",
     "not zinciri": "not "*2_400+"x",
     "üs zinciri 2.989": "**".join(["2"]*2_989),
     "201 iç içe parantez": "("*201+"1"+")"*201,
     "101 iç içe çağrı": "f("*101+"1"+")"*101,
     "4.001 basamak": "9"*4_001,
     "uzunluk 10.001": "1+"*5_000+"1",
     "ASCII dışı ｘ": "ｘ+1",
     "kapanmamış parantez": "(1+2",
     "ardışık 9 tekli": "-"*9+"x",
     "9'luk üs zinciri": "**".join(["2"]*10),
    }
    good = {
     "ikinci derece": "x**2 - 5*x + 6 == 0",
     "çift eksi": "--x + -(-y)",
     "4.000 basamak": "9"*4_000,
     "uzun toplam (2.500 terim)": "+".join(["x"]*2_500),
     "uzun çarpım (2.500 çarpan)": "*".join(["2"]*2_500),
     "derin ama izinli parantez (100)": "("*100+"x"+")"*100,
     "üs zinciri 2**3**2": "2**3**2",
     "fonksiyon": "sqrt(x**2 + y**2) <= r",
    }
    fail = 0
    t = time.time()
    for k, s in bad.items():
        try: parse(s); print("HATA: kabul edildi ->", k); fail += 1
        except Reject as e: print(f"red  [{e.code}] {k}: {e}")
        except BaseException as e: print("HATA: yakalanmamış", type(e).__name__, k); fail += 1
    for k, s in good.items():
        try: parse(s); print("kabul", k)
        except BaseException as e: print("HATA: reddedildi ->", k, e); fail += 1
    print(f"sonuç: {len(bad)+len(good)} vaka, {fail} hata, {time.time()-t:.2f}s, Python {sys.version.split()[0]}")
    def worst(levels):
        return ("-" * 8 + "2**" * 7 + "2**(") * levels + "1" + ")" * levels
    try:
        parse(worst(100)); print("HATA: birleşik saldırı kabul edildi"); fail += 1
    except Reject as e:
        print(f"red  [{e.code}] birleşik saldırı (100 düzey): {e}")
    return 1 if fail else 0


if __name__ == "__main__":
    raise SystemExit(_self_test())
