Écris en Python 3.12 une fonction `valider_iban(iban: str) -> bool`
qui vérifie un IBAN selon l'algorithme ISO 13616 (modulo 97).
- Accepte les espaces et les minuscules dans l'entrée.
- N'utilise que la bibliothèque standard.
- Ajoute une docstring et des annotations de type.
- Fournis des tests pytest couvrant : un IBAN français valide,
  un IBAN avec une erreur de clé, une chaîne trop courte, des
  caractères invalides.
