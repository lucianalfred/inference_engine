import re
from typing import List, Tuple
import spacy

# Por padrão tenta carregar português, cai para inglês se não existir
try:
    nlp = spacy.load("pt_core_news_sm")
except Exception:
    nlp = spacy.load("en_core_web_sm")

FACT_PATTERNS = [
    # Padrões simples: "X é um Y." -> fact: y(x)
]

NAME_NORMALIZE = lambda s: re.sub(r"[^A-Za-z0-9_]","", s).capitalize()


def extract_from_text(text: str) -> Tuple[List[str], List[str]]:
    """Retorna (fatos, regras) extraídos do texto.
    - Fatos como strings: humano(Socrates)
    - Regras como strings Prolog-like: mortal(X) :- humano(X)

    Implementação: combina heurísticas via spaCy: sentenças do tipo
    "A é um B" -> B(A)
    "Todo B é C" / "Todos os B são C" -> C(X) :- B(X)
    "Se ... então ..." detecta regras condicionais.
    """
    facts = []
    rules = []

    doc = nlp(text)
    for sent in doc.sents:
        s = sent.text.strip()
        # heurística 1: "X é um Y" ou "X é Y"
        m = re.match(r"(?i)\s*(?P<subj>[A-ZÁ-Úa-zá-úçÃãõÕ ]+)\s+é\s+(um|uma|um(a)?|um|uma|um(a)?|um)?\s*(?P<pred>[A-Za-zÁ-úç ]+)\.?$", s)
        if m:
            subj = NAME_NORMALIZE(m.group('subj'))
            pred = re.sub(r"\s+","", m.group('pred').lower())
            facts.append(f"{pred}({subj})")
            continue

        # heurística 2: "Todo(s)/Toda(s) B é(m) C" -> regra
        m2 = re.match(r"(?i)\s*Todo[s|a]?\s+(?P<b>[A-Za-zÁ-úç ]+)\s+é[s|m]?\s+(?P<c>[A-Za-zÁ-úç ]+)\.?$", s)
        if m2:
            b = re.sub(r"\s+","", m2.group('b').lower())
            c = re.sub(r"\s+","", m2.group('c').lower())
            rules.append(f"{c}(X) :- {b}(X)")
            continue

        # heurística 3: frases com 'Se' -> 'então'
        m3 = re.match(r"(?i)\s*Se\s+(?P<cond>.+)\s+então\s+(?P<cons>.+)\.?$", s)
        if m3:
            cond = m3.group('cond')
            cons = m3.group('cons')
            # muito simplificado: assumimos "B é C" formas
            # NÃO aborda conjunções/quantificadores complexos
            rules.append(f"{cons.strip().lower()}(X) :- {cond.strip().lower()}(X)")
            continue

    # deduplicar
    facts = list(dict.fromkeys(facts))
    rules = list(dict.fromkeys(rules))
    return facts, rules


if __name__ == '__main__':
    sample = open('eina heurísticas via spaCy: sentenças do tipo"A é um B" -> B(A) "Todo B é C" / "Todos os B são C" -> C(X) :- B(X) "Se ... examples/texto.txt', encoding='utf-8').read()
    f, r = extract_from_text(sample)
    print('Fatos:', f)
    print('Regras:', r)