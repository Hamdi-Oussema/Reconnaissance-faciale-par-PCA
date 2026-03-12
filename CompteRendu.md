# TP04 – Reconnaissance Faciale par PCA (Eigenfaces)

## Expérimentations Obligatoires

### 1. Étude de l’effet du nombre de composantes principales *k*

Le nombre de composantes principales *k* détermine la dimension de l’espace PCA dans lequel les visages sont projetés.

| k  | Distance minimale | Identité prédite | Décision |
| -- | ----------------- | ---------------- | -------- |
| 10 | 3430              | person1          | No Match |
| 20 | 3800              | person1          | No Match |
| 50 | 3819              | person1          | No Match |

#### Analyse

* **k = 10**

  * Le nombre de composantes est faible.
  * Une grande partie de l’information des images est perdue.
  * Le modèle ne capture pas correctement les caractéristiques des visages.

* **k = 20**

  * La représentation des visages est meilleure.
  * Cependant certaines informations importantes peuvent encore être perdues.

* **k = 50**

  * Le modèle conserve davantage d'information.
  * Cependant, un nombre trop élevé de composantes peut aussi inclure du bruit.

#### Conclusion

Le choix de *k* est important :

* Un **k trop faible** entraîne une perte d'information.
* Un **k trop élevé** peut introduire du bruit et augmenter le temps de calcul.

---

## 2. Étude de l’effet du seuil (Threshold)

Le seuil permet de décider si la distance entre le visage testé et les visages du dataset est acceptable.

Distance observée lors du test :

```
Distance minimale ≈ 3430
```

### Tableau Distance vs Décision

| Threshold | Distance | Décision |
| --------- | -------- | -------- |
| 2000      | 3430     | No Match |
| 3000      | 3430     | No Match |
| 4000      | 3430     | Match    |
| 5000      | 3430     | Match    |

#### Analyse

* Si le **seuil est trop faible**, même les visages corrects peuvent être rejetés.
* Si le **seuil est trop élevé**, le système peut accepter des personnes incorrectes.

#### Conclusion

Le choix du seuil permet de contrôler l’équilibre entre :

* Faux rejets
* Fausses acceptations

---

## 3. Calcul des performances

Les performances du système sont mesurées avec :

### Taux de reconnaissance (Accuracy)

Formule :

[
Accuracy = \frac{Nombre\ de\ reconnaissances\ correctes}{Nombre\ total\ de\ tests}
]

Exemple :

```
Images testées : 14
Reconnaissances correctes : 11
Accuracy = 11 / 14 = 78.5 %
```

### Faux rejets (False Reject)

Un faux rejet se produit lorsque :

* Une **personne présente dans la base** est rejetée par le système.

Exemple :

```
Person1 reconnu comme No Match
```

### Fausses acceptations (False Accept)

Une fausse acceptation se produit lorsque :

* Une **personne est reconnue comme une autre personne**.

Exemple :

```
Person2 reconnu comme Person3
```

---

# Questions d’Analyse

## 1. Pourquoi PCA nécessite un bon alignement des visages ?

La méthode PCA analyse directement les **valeurs des pixels** des images.

Si les visages ne sont pas alignés (yeux, nez, bouche à des positions différentes), les pixels ne correspondent plus entre les images. Cela entraîne une mauvaise représentation dans l’espace PCA et diminue la précision de la reconnaissance.

Un bon alignement garantit que les caractéristiques importantes des visages sont comparées correctement.

---

## 2. Que se passe-t-il si *k* est trop faible ?

Si *k* est trop faible :

* Une grande partie de l'information contenue dans les images est perdue.
* Les visages deviennent difficilement distinguables.
* Le taux de reconnaissance diminue.

Le modèle devient trop simplifié pour représenter correctement les visages.

---

## 3. Que se passe-t-il si *k* est trop élevé ?

Si *k* est trop élevé :

* Le modèle conserve aussi le **bruit** des images.
* Le risque de **surapprentissage (overfitting)** augmente.
* Le temps de calcul devient plus important.

Ainsi, il faut choisir un compromis entre précision et complexité.

---

## 4. Pourquoi la distance Euclidienne est adaptée dans l’espace PCA ?

Dans l’espace PCA :

* Les composantes principales sont **orthogonales**.
* Les données sont projetées dans un espace de dimension réduite.

La distance Euclidienne permet alors de mesurer efficacement la **similarité entre deux visages** projetés dans cet espace.

Une petite distance indique que les visages sont similaires.

---

## 5. Quelles sont les limites d’Eigenfaces face aux variations d’illumination ?

La méthode Eigenfaces est très sensible aux variations d’éclairage.

Les changements d’illumination modifient fortement les valeurs des pixels, ce qui peut :

* altérer les caractéristiques du visage
* augmenter les distances dans l’espace PCA
* provoquer des erreurs de reconnaissance

Ainsi, les Eigenfaces fonctionnent mieux lorsque :

* l’éclairage est constant
* les images sont normalisées.

---

# Conclusion

La reconnaissance faciale par PCA (Eigenfaces) permet de réduire la dimension des images et de comparer les visages efficacement. Cependant, ses performances dépendent fortement :

* du choix du nombre de composantes principales *k*
* du seuil de décision
* de l’alignement des visages
* des conditions d’éclairage.

Malgré ses limites, cette méthode reste une approche classique et pédagogique pour comprendre les systèmes biométriques de reconnaissance faciale.
