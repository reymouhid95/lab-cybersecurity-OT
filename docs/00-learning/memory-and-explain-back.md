# Apprends-le, retiens-le, explique-le

Le cours est conçu pour le **transfert**, pas pour la reconnaissance.

La recherche sur l'apprentissage soutient les exemples détaillés, la pratique de
récupération, les exemples concrets, le double codage, l'espacement et des
consignes progressivement estompées. Ce cours transforme ces idées en un pattern
d'ingénierie.

## Le modèle de mémoire en cinq lignes

Pour chaque concept OT, retiens :

```text
PURPOSE → SIGNAL → DECISION → ACTION → EVIDENCE
```

Exemple — flux Cargo :

```text
PURPOSE   move cargo during the selected unloading profile
SIGNAL    measured flow + valve/pump feedback
DECISION  PLC permissive/interlock logic
ACTION    valve/pump command
EVIDENCE  Modbus + PLC state + process response + historian
```

## Apprentissage en trois passes

### Passe 1 — je te le montre
Lis un exemple entièrement détaillé avec le visuel du système réel et la chaîne
de preuves exacte du lab.

### Passe 2 — on le fait ensemble
Suis le guide pas à pas, mais prédis le prochain état avant de le révéler.

### Passe 3 — tu l'expliques
Ferme la page et réponds :

1. Quel problème ce composant résout-il ?
2. Quel signal entre-t-il en lui ?
3. Quelle décision est prise ?
4. Quelle action physique/opérationnelle suit ?
5. Quelle preuve prouverait que c'est arrivé ?

Si tu ne peux pas répondre à ces cinq questions, refais l'exemple détaillé plutôt
que de mémoriser du vocabulaire.

## Le modèle de mémoire des protocoles

Pour chaque protocole, retiens :

```text
WHERE → WHO TALKS → MESSAGE → MEANING → PROOF
```

Pour Modbus dans ce lab :

```text
WHERE    PLC ↔ remote I/O conduit
WHO      client requests; server responds
MESSAGE  MBAP + function + address + data
MEANING  address is mapped to an I/O/process point
PROOF    capture packet + correlate with tag/process change
```

## La norme de re-explication (explain-back)

À la fin de chaque chapitre majeur, donne une explication de 60 secondes à un
ingénieur qui ne l'a pas lu. Évite le jargon que tu ne peux pas définir
immédiatement.
