# Génie de la détection

La détection doit combiner les preuves de protocole avec le contexte de processus.

## Exemple 1

```text
PLC writes pump ON
AND
pump feedback remains OFF
```

Causes possibles :
- défaillance processus/équipement,
- défaillance du mapping I/O,
- défaillance de communication,
- commande non autorisée ou inattendue.

## Exemple 2

```text
Modbus write occurs
FROM unexpected source
```

C'est plus directement pertinent du point de vue cyber parce que la source viole le conduit attendu.

## Couches de détection

- source/destination réseau
- opération de protocole
- variable du contrôleur
- retour de l'équipement
- réponse du processus
- séquence du historian

Une bonne détection explique **pourquoi l'événement compte sur le plan opérationnel**.

## Retiens-le

**Le réseau te dit qui/quoi a communiqué. Le processus te dit si l'opération avait un sens physique. Les preuves inter-couches racontent l'histoire.**

## Explique-le en 60 secondes

Explique pourquoi une source Modbus inattendue et un résidu de processus sans débit répondent à des questions d'investigation différentes.
