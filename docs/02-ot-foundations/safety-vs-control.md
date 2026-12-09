# Sécurité vs contrôle

## Visite guidée

Lis les guides SIGTTO sur les systèmes ESD en parallèle de ce chapitre : https://www.sigtto.org/publications/esd-systems/

**Remarque :** l'arrêt d'urgence (emergency shutdown) existe pour amener le transfert vers un état sûr et n'est pas la même chose que le contrôle de séquence ordinaire. **Correspondance dans le lab :** l'état de sécurité pédagogique retire l'autorisation de transfert. **Limite :** le lab n'est pas un ESD/SIS certifié.

Le contrôle normal cherche à faire fonctionner le processus.

La logique de sécurité cherche à amener le processus vers une condition sûre lorsqu'il existe une condition dangereuse.

## Contrôle ordinaire

```text
Operator requests transfer
→ PLC checks permissives
→ valve opens
→ pump starts
```

## Action protectrice

```text
hazard condition
→ safety logic
→ trip latched
→ pump stopped
→ valve commanded closed
```

Dans une conception de sécurité marine réelle, l'indépendance, la redondance, la certification et l'ingénierie cause-conséquence peuvent être bien plus sophistiquées.

Le lab logiciel utilise un service de sécurité logiquement indépendant pour enseigner la séparation, mais ce n'est **pas** un système de sécurité fonctionnelle.
