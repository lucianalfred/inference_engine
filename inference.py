import re
from typing import List, Dict, Tuple, Optional
from copy import deepcopy

VAR_RE = re.compile(r"^[A-Z][A-Za-z0-9_]*$")
ATOM_RE = re.compile(r"(?P<pred>\w+)\((?P<args>.*)\)")


def parse_atom(s: str) -> Tuple[str, List[str]]:
    m = ATOM_RE.match(s.strip())
    if not m:
        raise ValueError(f"Átomo inválido: {s}")
    pred = m.group('pred')
    args = [a.strip() for a in m.group('args').split(',') if a.strip()]
    return pred, args


def is_variable(token: str) -> bool:
    # variável começa por letra maiúscula (ex: X, Pessoa)
    return bool(VAR_RE.match(token))


def unify(x: str, y: str, theta: Dict[str,str]={}) -> Optional[Dict[str,str]]:
    """Unificação simples de dois termos (átomos ou variáveis) retorna substituição ou None."""
    # x e y podem ser átomos: pred(a,b)
    px, ax = parse_atom(x)
    py, ay = parse_atom(y)
    if px != py or len(ax) != len(ay):
        return None
    theta = deepcopy(theta)
    for xi, yi in zip(ax, ay):
        if xi == yi:
            continue
        if is_variable(xi):
            theta[xi] = yi
        elif is_variable(yi):
            theta[yi] = xi
        else:
            return None
    return theta


def apply_substitution(atom: str, theta: Dict[str,str]) -> str:
    pred, args = parse_atom(atom)
    new_args = [theta.get(a, a) for a in args]
    return f"{pred}({', '.join(new_args)})"


class ForwardChainer:
    def __init__(self, kb):
        self.kb = kb  # KnowledgeBase instance

    def step(self) -> List[Dict]:
        """Executa um passo de encadeamento para frente: aplica regras às facts para gerar novas facts.
        Retorna lista de novas inferências com suas justificações.
        Justificação exemplo: {'rule': 'mortal(X) :- humano(X)', 'premises': ['humano(Socrates)'], 'conclusion': 'mortal(Socrates)'}
        """
        new_inferences = []
        facts = self.kb.get_facts()
        rules = self.kb.get_rules()
        for rule in rules:
            # regra no formato: head(...) :- body1(...), body2(...)
            if ':-' in rule:
                head, body = [p.strip() for p in rule.split(':-')]
                bodies = [b.strip() for b in body.split(',')]
            else:
                continue
            # tentamos unificar cada body com facts — abordagem simples: matching por termo correspondente
            for f in facts:
                for b in bodies:
                    theta = unify(b, f)
                    if theta is not None:
                        # aplicar substituição na cabeça
                        concl = apply_substitution(head, theta)
                        if concl not in facts:
                            justification = {'rule': rule, 'premises': [f], 'theta': theta}
                            new_inferences.append({'conclusion': concl, 'justification': justification})
        # adicionar ao KB
        for inf in new_inferences:
            self.kb.add_fact(inf['conclusion'], justification=inf['justification'])
            self.kb.add_inference(inf['conclusion'], inf['justification'])
        return new_inferences

    def run(self, max_iter=10):
        all_new = []
        for i in range(max_iter):
            new = self.step()
            if not new:
                break
            all_new.extend(new)
        return all_new