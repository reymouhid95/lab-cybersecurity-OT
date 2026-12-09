# Scénario — Événement de sécurité

Le banc d'essai logiciel inclut un état de sécurité distinct.

Une condition de haut processus peut verrouiller une demande d'arrêt.

## Action attendue

```text
process high-high
→ safety condition
→ transfer permit removed
→ pump output removed
→ valve closes
```

L'exercice enseigne la causalité et la séparation.

Il ne doit pas être confondu avec un système de sécurité homologué ou noté SIL.
