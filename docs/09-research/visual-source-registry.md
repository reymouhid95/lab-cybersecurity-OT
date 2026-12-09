# Registre des preuves visuelles

Le cours public **n'utilise pas** de schémas blocs génériques maison comme visuels
pédagogiques principaux.

La source de vérité est `visual-manifest.json`, qui assigne de vraies références
visuelles aux chapitres 1–10.

## Ordre de publication

Privilégier :

1. visuel officiel du fabricant / de l'industrie,
2. figure académique sous licence ouverte,
3. capture d'écran du lab en cours d'exécution,
4. sortie de capture de paquets / Wireshark / Zeek,
5. preuve de navigateur OPC UA,
6. tendance HMI / historian,
7. figure explicative personnalisée uniquement si aucun des éléments ci-dessus ne
   peut enseigner le concept.

Chaque visuel externe doit être accompagné de quatre annotations :

**Source** — d'où vient la figure.  
**Ce qu'il faut remarquer** — les deux ou trois détails que l'apprenant doit
inspecter.  
**Mapping vers le lab** — quel composant exécutable enseigne le même concept.  
**Limitation** — ce que le lab ne reproduit pas.

## Jeu de visuels LNGC sous licence ouverte

K. Lee, *Development of Hardware-in-the-Loop Simulation Test Bed to Verify and
Validate Power Management System for LNG Carriers*, JMSE 2024, est sous licence
CC BY 4.0.

Utiliser ces figures là où elles améliorent la leçon :

- Figure 3 — simulateur HIL et concept du système cible.
- Figure 9 — banc d'essai PMS-HIL intégré.
- Figure 10 — configuration réseau.
- Figure 11 — interface graphique de surveillance d'état.

Article officiel : https://www.mdpi.com/2077-1312/12/7/1236

## Preuves visuelles du runtime

Le dépôt ne doit pas livrer de captures d'écran inventées. Pendant la mise en
service, capturer :

- les valeurs en ligne OpenPLC pour chaque domaine,
- l'affichage opérateur FUXA,
- le navigateur OPC UA avec les NodeIds et la Quality exacts,
- les tendances Grafana de l'expérience en cours,
- le décodage de transaction Modbus Wireshark,
- la preuve `conn.log` / Modbus de Zeek,
- la chronologie des alarmes,
- la chronologie des événements inter-domaines.

Les stocker dans le répertoire d'exécution de l'expérience et utiliser ces
captures d'écran dans la publication finale du site/Notion.
