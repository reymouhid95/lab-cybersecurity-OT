# Cargo System — Du sens du process aux signaux de contrôle

Le lab exécutable se concentre en profondeur sur le Cargo parce que c'est l'endroit le plus simple pour relier :

- la physique du process,
- la logique PLC,
- les I/O,
- Modbus,
- OPC UA,
- les alarmes,
- les données historian,
- l'investigation cyber.

## Histoire de chargement simplifiée

```text
Loading requested
      ↓
transfer permissives true
      ↓
valve opens
      ↓
pump runs
      ↓
flow begins
      ↓
source level falls
destination level rises
      ↓
pressure and feedback update
```

Le modèle de process logiciel calcule ces changements d'état à partir des équations de conservation.

## Correspondance LNG

Le modèle logiciel utilise un système générique de transfert de liquide, car reproduire correctement la thermodynamique cryogénique du LNG demanderait un modèle spécialisé bien plus grand.

La couche de référence marine explique les différences spécifiques au LNG :

- la température cryogénique,
- la conception des réservoirs de cargo,
- le BOG,
- les pompes/vannes spécialisées,
- la reliquéfaction,
- la sécurité du transfert navire/terminal.

Le matériel public de Wärtsilä sur les systèmes de gaz est utilisé comme une référence du monde réel.


## Ancre d'équipement public utilisée par le modèle logiciel

Une référence publique de Wärtsilä pour un tanker LNG typique de 138,000 m³ décrit :

- quatre réservoirs de cargo à membrane,
- deux pompes de cargo immergées électriques de 1700 m³/h dans chaque réservoir.

Le modèle Cargo exécutable utilise donc une **banque agrégée de huit pompes** au débit combiné nominal de :

```text
8 × 1700 m³/h = 13,600 m³/h
```

Cela ne **signifie** pas que le modèle est le jumeau numérique de ce navire. La géométrie des réservoirs, la hauteur manométrique des pompes, le rendement, la thermodynamique cryogénique et la logique de contrôle restent des hypothèses pédagogiques documentées.

L'idée, c'est que l'échelle et la relation aux équipements sont ancrées sur un exemple réel et public de porteur LNG plutôt que choisies uniquement parce que les chiffres ont l'air industriel.
