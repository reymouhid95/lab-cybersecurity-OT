# 08 — Sécurité, HMI et conception des alarmes

## Pourquoi c'est important

Un tableau de bord séduisant peut être une mauvaise interface pour l'opérateur. Une alarme peut être techniquement correcte et rester pourtant inutile sur le plan opérationnel si elle oscille en boucle ou si elle noie l'opérateur sous les messages.

## Visite visuelle

Étudie :

- SIGTTO ESD Systems: https://www.sigtto.org/publications/esd-systems/
- SIGTTO Cargo Control Room HMI guidance: https://www.sigtto.org/publications/recommendations-for-cargo-control-room-hmi/
- Panneau opérateur Kongsberg K-Chief: https://www.kongsberg.com/globalassets/kongsberg-maritime/km-products/product-documents/343101_tcp_datasheet_kchief600.pdf

## Accroche mémoire

```text
CONTROL asks “how do we operate?”
SAFETY asks “how do we stop/protect?”
HMI asks “what must the human understand now?”
ALARM asks “what requires attention/action?”
```

## Vue opérateur contre vue ingénieur

L'opérateur doit d'abord voir le sens du processus :

- autorisation,
- commande,
- retour,
- débit/niveau/fréquence/RPM,
- condition anormale active,
- action requise.

L'ingénieur peut en plus voir :

- NodeId,
- registre,
- mise à l'échelle brute,
- état du protocole,
- détails de diagnostic.

## Rationalisation des alarmes

Chaque alarme importante possède :

- un déclencheur,
- un délai d'activation,
- une priorité,
- une conséquence,
- la réponse de l'opérateur,
- un comportement d'effacement.

La **Teaching Alarm Chronicle** est un service indépendant de preuve et de chronologie. Elle ne doit pas être confondue avec un système d'alarme de navire certifié.

## Exemple résolu — pas de débit

Un délai empêche la montée en charge transitoire de créer immédiatement une fausse alarme. Seul un désaccord persistant entre le retour pompe/vanne et le débit doit déclencher l'alarme pédagogique.

## Action de laboratoire

Pendant un run de défaillance Cargo, capture :

1. l'écran opérateur FUXA,
2. la chronologie des alarmes,
3. les preuves des paquets Modbus,
4. la chronologie de l'état du processus.

Vérifie que l'histoire visuelle et l'histoire des preuves concordent.

## Explique-le en 60 secondes

Pourquoi un analyste en sécurité ne devrait-il pas concevoir la HMI de l'opérateur autour des adresses IP et des numéros de registre ?

## Pour aller plus loin

- [Système HMI et alarmes](../04-build/hmi-and-alarm-system.md)
- [Rationalisation des alarmes](../04-build/alarm-rationalization.md)
- [Sécurité contre contrôle](../02-ot-foundations/safety-vs-control.md)
