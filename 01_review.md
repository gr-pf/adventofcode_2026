# Review Day1

Ta solution est intéressante, notamment parce que tu as choisi de ne pas simplement trier le dictionnaire pour récupérer les trois valeurs extrêmes. Tu as implémenté toi-même un algorithme de sélection des trois plus grandes et des trois plus petites fréquences.

Je te propose de regarder ça sous trois angles : **la correction, la qualité du code et les pistes d'amélioration**, sans forcément chercher à remplacer ton approche.

## **1. Analyse de ton algorithme**

Ton algorithme fonctionne sur le principe d'un classement conservant uniquement les trois meilleurs candidats.

Pour les fréquences les plus élevées :

- `first` contient le premier candidat.
- `second` contient le deuxième.
- `third` contient le troisième.

Lorsqu'une nouvelle valeur est rencontrée :

1. Si elle dépasse `first`, les deux premiers sont décalés.
2. Sinon, si elle dépasse `second`, les deuxièmes et troisièmes sont décalés.
3. Sinon, si elle dépasse `third`, elle remplace le troisième.

Tu reproduis exactement la même logique à l'envers pour les fréquences les plus faibles.

Complexité intéressante

En notant :

- \\(n\\) le nombre d'éléments dans ton input ;
- \\(k\\) le nombre de valeurs distinctes.

Tu as :

- Construction du dictionnaire : \\(O(n)\\).
- Recherche des trois plus grandes fréquences : \\(O(k)\\).
- Recherche des trois plus petites fréquences : \\(O(k)\\).

Donc une complexité totale de \\(O(n+k)\\), soit \\(O(n)\\) puisque \\(k \leq n\\).

C'est très correct.

## **2. Quelques points à améliorer**

### **A. La lecture du fichier**

```python
with open("day1_input.csv", "r") as f:    for line in f:        input_list.append(int(line[:-1]))
```

Le `line[:-1]` fonctionne si chaque ligne se termine par un retour à la ligne.

Mais si le fichier ne possède pas de retour à la ligne final, tu vas supprimer le dernier caractère du dernier nombre.

Je préférerais :

```python
with open("day1_input.csv", "r") as f:    for line in f:        input_list.append(int(line.strip()))
```

Ou directement une compréhension :

```python
with open("day1_input.csv", "r") as f:    input_list = [int(line) for line in f]
```

`int()` sait déjà gérer les espaces et les caractères de fin de ligne.

### **B. La duplication de ton algorithme**

C'est probablement le point qui mérite le plus d'attention.

Tu as deux blocs presque identiques, avec uniquement une inversion des comparaisons.

Tu pourrais extraire une fonction :

```python
def get_extremes(    data: dict[int, int],    reverse: bool = True,) -> tuple | None:    ...
```

Mais je ne suis pas certain que ce soit la meilleure solution ici.

Une autre possibilité serait de conserver ton algorithme et de passer une fonction de comparaison (`operator.gt` ou `operator.lt`).

Cela permettrait de mutualiser les deux traitements, mais complexifierait légèrement le code.

### **C. Les égalités**

Attention à un détail intéressant :

```python
if value > first[1]:
```

Tu utilises `>` et non `>=`.

Cela signifie que deux valeurs ayant exactement la même fréquence ne seront pas départagées.

Ce n'est pas nécessairement un problème, mais cela signifie que ton résultat dépend de l'ordre d'insertion des clés dans le dictionnaire.

Depuis Python 3.7, les dictionnaires conservent leur ordre d'insertion.

Si l'exercice attend uniquement les fréquences extrêmes, ce comportement est probablement acceptable. Si un départage précis est attendu, il faudra le définir.

## **3. Une alternative Python native**

Pour comparer ton approche avec une solution plus idiomatique :

```python
from heapq import nlargest, nsmallestmost_common = nlargest(3, d.items(), key=lambda x: x[1])least_common = nsmallest(3, d.items(), key=lambda x: x[1])
```

C'est très compact.

La complexité de ces fonctions est généralement \\(O(k \log 3)\\), donc pratiquement linéaire ici.

Mais ton implémentation manuelle présente un intérêt pédagogique : tu maîtrises exactement ce qui se passe et tu n'as pas besoin de connaître `heapq`.

## **4. Mon avis général**

| Critère             | Évaluation                                        |
| ------------------- | ------------------------------------------------- |
| Complexité          | Très bonne                                        |
| Lisibilité          | Bonne, malgré la duplication                      |
| Gestion des données | Correcte, avec une petite amélioration possible   |
| Typage              | Peut être amélioré                                |
| Robustesse          | Attention aux égalités et aux fichiers mal formés |

**Je garderais ton approche pour cet exercice.**

Tu as construit un algorithme de sélection en une seule passe sur les fréquences, ce qui est un bon exercice d'algorithmique.

Une piste intéressante pour aller un peu plus loin : essayer de réécrire ton algorithme en utilisant une seule fonction de sélection, sans dupliquer les deux blocs, tout en conservant exactement la même complexité.

Cela te ferait travailler sur l'abstraction sans sacrifier les performances.
