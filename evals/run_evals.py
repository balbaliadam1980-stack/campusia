"""Banc d'évaluation de CampusIA.

Mesure (1) la qualité de la recherche : hit@k = la source attendue figure-t-elle
parmi les k premiers passages ? et (2) la qualité des réponses : présence des
mots-clés attendus et citation de la bonne source.

Lancement : python -m evals.run_evals            (fournisseur de CAMPUSIA_PROVIDER)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from campusia.agent import TutorAgent  # noqa: E402
from campusia.llm import LLMRouter  # noqa: E402
from campusia.rag import KnowledgeBase  # noqa: E402
from campusia.tools import ToolRegistry  # noqa: E402


def main(k: int = 4) -> dict:
    cases = [json.loads(l) for l in (ROOT / "evals" / "golden.jsonl").read_text("utf-8").splitlines() if l]
    kb = KnowledgeBase()
    agent = TutorAgent(LLMRouter(), ToolRegistry(kb))
    hits = kw_ok = cite_ok = n_retrieval = 0
    cost = 0.0
    for c in cases:
        attendu = c["source_attendue"]
        if attendu:
            n_retrieval += 1
            top = [p.chunk.source for p in kb.search(c["question"], k)]
            hits += attendu in top
        res = agent.run(c["question"])
        cost += res.cost_usd
        txt = res.answer.lower()
        ok_kw = all(m.lower() in txt for m in c["mots_cles"])
        ok_cite = (attendu is None) or any(s.startswith(attendu) for s in res.sources)
        kw_ok += ok_kw
        cite_ok += ok_cite
        statut = "OK " if ok_kw and ok_cite else "KO "
        print(f"{statut} {c['question'][:60]:<60} sources={res.sources[:2]}")
    rapport = {
        "cas": len(cases),
        f"hit@{k}": round(hits / n_retrieval, 3),
        "mots_cles": round(kw_ok / len(cases), 3),
        "citations": round(cite_ok / len(cases), 3),
        "cout_usd": round(cost, 4),
    }
    print(json.dumps(rapport, ensure_ascii=False, indent=2))
    return rapport


if __name__ == "__main__":
    main()
