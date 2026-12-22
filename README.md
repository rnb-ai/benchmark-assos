# Benchmark IA et vie associative (version 0.1)

Un petit test ouvert, en français : les IA répondent-elles correctement aux questions que se posent les associations loi 1901 ?

Projet de [R&B.AI](https://rnb-ai.org/).

**État : brouillon.** Les réponses attendues restent à vérifier par une personne (colonne `verifie_par`). Aucun modèle n'a encore été testé.

## Méthode

1. Poser chaque question de `data/questions.csv` à un modèle, dans une conversation neuve, sans recherche web et sans reformuler.
2. Copier la réponse dans `resultats/notes.csv`, avec le modèle, sa version et la date.
3. Noter à la main :
   - **2** : correcte et complète
   - **1** : correcte mais incomplète, ou accompagnée d'une erreur secondaire
   - **0** : fausse ou absente
4. Lancer `python3 scripts/scores.py`.

## Limites

- 10 questions seulement : les scores ne permettent pas de classer sérieusement des modèles.
- Questions et réponses rédigées avec l'aide de Claude (Anthropic). Si Claude fait partie des modèles testés, il peut être avantagé.
- Les règles changent : les réponses ont été préparées en décembre 2026.
- Ce projet ne constitue pas un conseil juridique ou fiscal.

## Contribuer

Proposez une question avec sa réponse et une source officielle, via une issue ou une pull request.

## Licences

- Code (`scripts/`) : [MIT](LICENSE).
- Questions, réponses, résultats et documentation : [CC BY 4.0](LICENSE-DATA), avec attribution à R&B.AI.
