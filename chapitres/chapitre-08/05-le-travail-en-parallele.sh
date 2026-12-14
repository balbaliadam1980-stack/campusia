# Livre « L’IA générative moderne avec Claude et les modèles OpenAI »
# Chapitre 8, section 8.9 — page 87

for f in $(cat fichiers-a-migrer.txt); do
  claude -p "Migre $f de JavaScript vers TypeScript, puis lance les tests." \
    --allowedTools "Edit,Bash(npm test:*)" &
done
wait
