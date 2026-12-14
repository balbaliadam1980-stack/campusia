# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 17, section 17.1 — page 191

$ CAMPUSIA_PROVIDER=mock python -m evals.run_evals
OK  Combien d'adresses d'hôtes sont utilisables dans un réseau / sources=[...]
OK  Quelle est la différence entre TCP et UDP ? sources=[...]
...
OK  Qui a gagné la Coupe du monde 1998 ?                       sources=[]
{
  "cas": 12,
  "hit@4": 1.0,
  "mots_cles": 1.0,
  "citations": 1.0,
  "cout_usd": 0.0
}
