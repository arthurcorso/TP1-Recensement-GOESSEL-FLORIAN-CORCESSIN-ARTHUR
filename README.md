<h1 align="center">TP1-SAE-1.05</h1>

<p align="center">GOESSEL Florian - CORCESSIN Arthur</p>

# Contexte / Problématique 
On entend souvent dire que la population d’Auxerre et/ou de l’Yonne est en diminution.
Nous allons traiter les données reçues au format .csv sur le nombre d'habitants en France de chaque ville des années 2008, 2016, 2021 et 2023 pour confirmer ou infirmer cette rumeur.


# Traitement des données

Avant tout, notre code se trouve exclusivement dans le fichier `scripts/file.py`, il peut être exectué à partir de la racine du projet.

## Étape 1 : Regroupement de chaque ville et de son nombre d'habitants
Nous commençons par vouloir filtrer les fichiers.csv afin de regrouper uniquement les agglomérations immédiate et totales d'Auxerre, soit : 

Agglomération immédiate = (Appoigny, Auxerre, Monéteau, Perrigny, Saint-Georges-sur-Baulche)

Agglomération totale = (Appoigny,
Augy, Auxerre, Bleigny-le-Carreau, Branches, Champs-sur-Yonne, Charbuy, Chevannes,
Chitry, Coulanges-la-Vineuse, Escamps, Escolives Sainte-Camille, Gurgy, Gy-l’Évêque,
Irancy, Jussy, Lindry, Monéteau, Montigny-la-Resle, Perrigny, Quenne, Saint-Bris-le-
Vineux, Saint-Georges-sur-Baulche, Vallan, Venoy, Villefargeau, Villeneuve-Saint-Salves,
Vincelles, Vincelottes)

### 1. Création d'une fonction lire(annee)
Elle prend une année en argument et renvoie un dictionnaire où la clé est le numéro de commune et la valeur est le nombre d'habitants.
Ce qui nous donne un retour du type :

{'Numero INSEE Commune' : Population de la commune}

On doit maintenant trouver le nom de la ville associés aux codes communes.

### 2. Création d'une fonction association_nom_code()
Elle renvoie simplement un dictionnaire où la clé est le numéro de commune et la valeur, le nom de commune.
Nous avons maintenant notre dictionnaire{Code_commune:Nom_ville}.
Nous avons notre dictionnaire, mais il regroupe chaque commune de France. Nous voulons obtenir l'agglomération totale d'Auxerre donc on va venir filtrer les villes désirées.

## Étape 2 : Filtrage de l'agglomération proche Auxerre

### 1. Création d'une fonction commune_totale()
On va venir créer une nouvelle liste de forme [Code, ville, {Annee_x : population, Annee_y : population}] afin d'obtenir uniquement le nombre d'habitants de chaque ville qui nous interesse.

On veut maintenant le nombre de population totale par année de toute ces villes (l'agglomération totale d'Auxerre)

### 2. Création d'une fonction total_population_par_annee_communes()
Elle renvoie un dictionnaire de dictionnaire contenant : {année_x : {'population_totale' : Nombre d'habitants}}

Nos données sont mises en forme. Elles peuvent maintenant être analysées sous forme de graphique.


## Étape 3 : Création de graphiques

Chaque fonction enregistre son graphique au format PNG dans le dossier `resultats/`. L'argument booléen `show` permet en plus de l'afficher (`True`) ou non (`False`) dans le programme principal.


### 1. Évolution de la population immédiate et totale

![Évolution de la population immédiate et totale](resultats/evolution_population.png)

Les deux courbes baissent entre 2008 et 2021 (environ 2 000 habitants de moins chacune), puis se stabilisent en 2023.

### 2. Évolution de la population des communes immédiates

![Évolution par commune](resultats/evolution_population_villes.png)

Auxerre porte l'essentiel de la baisse, avec environ 2 000 habitants perdus depuis 2008. Son poids écrase cependant l'échelle et rend les quatre autres communes illisibles, d'où le graphique suivant.

### 3. Évolution de la population des communes immédiates (sans Auxerre)

![Évolution par commune sans Auxerre](resultats/evolution_population_villes_sans_Auxerre.png)

Sans Auxerre, les tendances sont contrastées : Monéteau gagne des habitants, Saint-Georges-sur-Baulche en perd régulièrement, Appoigny reste stable et Perrigny progresse légèrement. La baisse globale vient donc surtout d'Auxerre.

### 4. Répartition de la population en 2023

![Répartition de la population en 2023](resultats/camembert_population_2023.png)

Auxerre regroupe près des trois quarts de la population immédiate (74,8 %), loin devant Monéteau (8,8 %).


# Conclusion 

L’analyse des recensements de 2008 à 2023 confirme la rumeur à l'échelle d'Auxerre et de son agglomération, qui enregistrent une baisse d'environ 2 000 habitants avant de se stabiliser en 2023. 

Cependant, ce déclin est porté quasi exclusivement par la ville d'Auxerre, tandis que les communes voisines comme Monéteau ou Perrigny progressent et qu'Appoigny reste stable.
