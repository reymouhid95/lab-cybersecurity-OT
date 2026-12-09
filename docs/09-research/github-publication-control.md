# Contrôle de publication GitHub

Remote canonique : `https://github.com/Alqaly/lng-carrier-ot-cybersecurity-lab`

GitHub est une frontière de publication et de reproductibilité, pas un substitut à l'acceptation runtime. Le dépôt livre des permissions CI en lecture seule, des GitHub Actions immuables épinglés par SHA, des dépendances Python directes exactes pour la documentation/les tests, Dependabot et CODEOWNERS.

Un commit GitHub est prêt à publier seulement quand :

1. les gates récursives locales passent ;
2. le workflow GitHub `quality` passe, y compris `mkdocs build --strict` ;
3. aucun `.env`, aucune credential réelle, aucune donnée de navire privée ni secret runtime n'est commité ;
4. `release-manifest.json` correspond à l'arbre de source actuel ;
5. les revendications runtime restent `pending_target_server` tant que les Gates A–G ne sont pas conservées comme preuves.

Chaque exécution d'expérimentation doit enregistrer le commit du dépôt afin que la preuve puisse être retracée jusqu'à la source exacte. `./labctl commission start` fige cette identité de source pour une exécution Gates A–G ; `commission record` copie et calcule l'empreinte des preuves en direct ; et `commission finalize` refuse les commits mixtes, les champs PASS sémantiques manquants et les empreintes conservées incohérentes.
