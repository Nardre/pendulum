# Pendule Inversé — Algorithme Génétique

Simulation d'un pendule inversé sur chariot, équilibré automatiquement par un réseau de neurones entraîné via un algorithme génétique.

## Démonstration

100 pendules évoluent en parallèle. À chaque génération, les meilleurs réseaux sont sélectionnés, copiés et mutés pour la génération suivante.

## Fonctionnement

### Réseau de neurones
Architecture fully connected : **4 entrées → 3 neurones cachés → 1 sortie**

| Entrée | Description |
|---|---|
| `(θ - π) / π` | Angle du pendule normalisé |
| `vitesse / 0.8` | Vitesse angulaire normalisée |
| `(x - WIDTH/2) / (WIDTH/2)` | Position du chariot normalisée |
| `vitesse_chariot / 12` | Vitesse du chariot normalisée |

La sortie (entre -1 et 1 via `tanh`) détermine la force et le sens appliqués au chariot.

### Algorithme génétique
- **Population** : 100 réseaux
- **Sélection** : les 5 meilleurs sont conservés à chaque génération
- **Mutation** : les poids et biais des copies sont perturbés proportionnellement à leur score (`k = 1 - score/max`)
- **Génération** : 300 pas de simulation par génération

### Fonction de score
Le score récompense le pendule quand il est proche de la position verticale haute (θ ≈ π), avec un bonus `dt` cumulé tant qu'il reste en équilibre.

## Installation

```bash
pip install pygame
```

## Utilisation

```bash
python main.py
```

Le programme effectue d'abord **300 générations** d'entraînement sans affichage, puis ouvre la fenêtre de visualisation.

### Contrôles
| Touche | Action |
|---|---|
| `←` / `→` | Déplacer manuellement le chariot du pendule 0 |
| Fermer la fenêtre | Quitter |

## Structure

| Fichier | Rôle |
|---|---|
| `main.py` | Point d'entrée, boucle principale pygame |
| `pendule.py` | Physique du pendule et du chariot |
| `reseaux.py` | Réseau de neurones |
| `genetique.py` | Sélection, copie et mutation |
| `fonctionnement.py` | Affichage pygame et gestion des mouvements |
| `constantes.py` | Constantes physiques et graphiques |

## Physique

L'accélération angulaire du pendule est calculée par :

```
θ'' = -(g·sin(θ) + a_chariot·cos(θ)) / L
```

avec frottement visqueux sur la vitesse angulaire et sur le chariot.
