# Preuves

Créer un dossier par exercice.

Structure recommandée :

```text
evidence/
  2026-08-26-cargo-normal-transfer/
    notes.md
    modbus.pcap
    opcua.pcap
    openplc.log
    io.log
    plant.log
    alarm-history.json
    grafana.png
```

Pour chaque investigation, annoter la séquence :

```text
operator/controller intent
→ protocol evidence
→ I/O state
→ process response
→ alarm/event state
→ historian timeline
```

Ne pas committer de captures de paquets ni de journaux contenant des informations sensibles issues du monde réel.

## Exécutions d'acceptation sur le serveur cible

Utiliser l'orchestrateur reprenable plutôt que d'assembler manuellement les noms de fichiers des gates A–G :

```bash
./labctl commission start
./labctl commission status evidence/commissioning/<run>
./labctl commission resume evidence/commissioning/<run>
./labctl commission finalize evidence/commissioning/<run>
```

Chaque exécution de mise en service capture l'instantané du commit/arbre Git propre et des contrats qui la régissent. Les sorties automatiques sont écrites dans cette exécution. Les preuves PLC/HMI/redémarrage/restauration en direct ne sont acceptées que via `commission record`, qui copie les fichiers dans `attachments/` et enregistre leurs empreintes SHA-256. `acceptance-dossier.json` n'est écrit que par la finalisation et reste en échec tant qu'un artefact requis, un PASS sémantique, une liaison de commit ou une empreinte conservée fait défaut.

Voir `docs/04-build/commissioning-orchestrator.md` pour la séquence complète sur la machine cible.
