# Sécurité du laboratoire

## Objet

Ce laboratoire est conçu uniquement pour un enseignement contrôlé.

## Restrictions obligatoires

- Ne pas utiliser le lab pour attaquer des systèmes réels.
- Ne pas exposer le lab sur Internet.
- Ne pas utiliser les scripts en production.

## Configuration initiale

- Modbus TCP est sans authentification.
- OPC UA est sans authentification au démarrage.
- `OPCUA_ENABLE_AUTH=true` fait **échouer le démarrage** du serveur OPC UA : cette option n'est pas implémentée, et le serveur refuse de fonctionner sans protection plutôt que de la prétendre. Laissez `false` pour le TP.
- MQTT est clair sur le port 1883.
- MQTT ne possède aucun compte au démarrage.
- TLS sur le port 8883 reste optionnel.
- Flask expose une API locale sans authentification.
- Les ports hôtes sont limités à `127.0.0.1`.
- L’interface HMI est publiée uniquement sur `127.0.0.1:8090` et lit les volumes de journaux en lecture seule ; son propre journal est temporaire dans le conteneur.
- La commande de pompe HMI est volontairement sans authentification pour le TP et ne contrôle que le simulateur local.
- Les journaux Docker restent consultables avec `docker compose logs` ; le tableau HMI lit une copie de logs applicatifs et les journaux Zeek.

## Exceptions de durcissement

- `mqtt` ne peut pas utiliser `cap_drop: ALL` : l'entrypoint `eclipse-mosquitto` remet les droits de ses volumes nommés au démarrage et **boucle en crash** sans `CAP_CHOWN`/`CAP_SETGID` (constaté le 2026-12-12). Ce service garde `no-new-privileges`, un healthcheck et une limite mémoire ; l'exception est codée dans `tools/security_gate.py` (`CAP_DROP_EXEMPT`).

## Points de sécurité

- Ne pas relier le lab à une usine réelle.
- Ne pas saisir de secret dans `.env`.
- Ne pas utiliser de mot de passe réel.
- Ne pas importer de certificat de production.
- Ne pas laisser Docker Desktop exposé sur toutes les interfaces.
- Ne pas lancer d’attaque depuis ce lab vers Internet.
- Ne pas considérer une alerte Zeek comme une preuve définitive.
- Ne pas utiliser les scripts comme mécanismes de défense en production.
- Ne pas confondre le simulateur Python avec un contrôleur industriel qualifié.
- Ne pas copier des données opérationnelles dans les exercices.
- Toute utilisation doit être autorisée, locale et documentée.

## Vulnérabilités étudiées

- absence d’intégrité Modbus ;
- absence d’authentification Modbus ;
- absence de chiffrement MQTT ;
- absence d’authentification MQTT ;
- absence d’authentification OPC UA ;
- confiance accordée aux valeurs ;
- faux positifs possibles dans Zeek ;
- absence de détection OPC UA native.

## Architecture sûre

Avant un déploiement OT réel : segmenter les réseaux, restreindre les flux, authentifier les clients, utiliser TLS, signer les configurations, conserver les journaux, sauvegarder les données et définir une réponse aux incidents.
