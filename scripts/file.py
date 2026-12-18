import csv
from pathlib import Path
from matplotlib import pyplot as plt

DOSSIER = Path(__file__).resolve().parent.parent
DOSSIER_DONNEES = DOSSIER / "data"
DOSSIER_RESULTATS = DOSSIER / "resultats"

ANNEES = [2008, 2016, 2021, 2023]
DEP = "89"

IMMEDIATE = ["Appoigny", "Auxerre", "Monéteau", "Perrigny", "Saint-Georges-sur-Baulche"]
TOTALE = IMMEDIATE + [
    "Augy", "Bleigny-le-Carreau", "Branches", "Champs-sur-Yonne", "Charbuy",
    "Chevannes", "Chitry", "Coulanges-la-Vineuse", "Escamps",
    "Escolives-Sainte-Camille", "Gurgy", "Gy-l'Évêque", "Irancy", "Jussy",
    "Lindry", "Montigny-la-Resle", "Quenne", "Saint-Bris-le-Vineux", "Vallan",
    "Venoy", "Villefargeau", "Villeneuve-Saint-Salves", "Vincelles", "Vincelottes",
]

def lire(annee):
    """Renvoie un dictionnaire code commune -> population."""
    population = {}
    with open(f"{DOSSIER_DONNEES}/donnees_{annee}.csv", encoding="utf-8") as fichier:
        if annee <= 2016:
            for ligne in csv.DictReader(fichier):
                if ligne["Code département"] == DEP:
                    code = DEP + ligne["Code commune"]
                    population[code] = int(ligne["Population municipale"])
        else:
            for ligne in csv.DictReader(fichier, delimiter=";"):
                if ligne["DEP"] == DEP:
                    population[ligne["COM"]] = int(ligne["PMUN"])
    return population
#print(lire(2021))

def association_noms_codes():
    """Renvoie un dict de code communes -> nom communes."""
    noms = {}
    with open(f'{DOSSIER_DONNEES}/metadonnees_communes.csv', encoding='utf-8') as fichier:
        for ligne in csv.DictReader(fichier, delimiter=';'):
            if ligne['cod_var'] == 'COM' and ligne['cod_mod'].startswith(DEP):
                noms[ligne['cod_mod']] = ligne['lib_mod']
    return noms
#print(association_noms_codes())

def communes_immeditates():
    """Renvoie la liste des codes et noms des communes immédiates ainsi que leurs populations pour chaque année."""
    noms = association_noms_codes()
    resultats = []
    for code in noms:
        if noms[code] in IMMEDIATE:
            populations = {annee: lire(annee).get(code, 0) for annee in ANNEES}
            resultats.append([code, noms[code], populations])
    return resultats
#print(communes_immeditates())

def communes_totales():
    """Renvoie la liste des codes et noms des communes totales ainsi que leurs populations pour chaque année."""
    noms = association_noms_codes()
    resultats = []
    for code in noms:
        if noms[code] in TOTALE:
            populations = {annee: lire(annee).get(code, 0) for annee in ANNEES}
            resultats.append([code, noms[code], populations])
    return resultats
#print(communes_totales())

def total_population_par_annee_communes():
    """Renvoie un dictionnaire de l'année -> population totale des communes immédiates et totales."""
    resultats = {}
    for annee in ANNEES:
        populations_immediate = sum(lire(annee).get(code, 0) for code, nom, _ in communes_immeditates())
        populations_totale = sum(lire(annee).get(code, 0) for code, nom, _ in communes_totales())
        resultats[annee] = {
            "immediate": populations_immediate,
            "population_totale": populations_totale
        }
    return resultats
#print(total_population_par_annee_communes())

def graphique_evolution_population(show):
    """Affiche un graphique de l'évolution de la population immédiate et totale."""
    resultats = total_population_par_annee_communes()
    annees = list(resultats.keys())
    populations_immediate = [resultats[annee]["immediate"] for annee in annees]
    populations_totale = [resultats[annee]["population_totale"] for annee in annees]
    plt.figure(figsize=(10, 6))
    plt.plot(annees, populations_totale, marker='x', label='Population agglo totale')
    plt.plot(annees, populations_immediate, marker='x', label='Population agglo immédiate')
    plt.title("Évolution de la population des communes immédiates et totales")
    plt.xlabel("Année")
    plt.ylabel("Population")
    plt.xticks(annees)
    plt.legend()
    plt.grid()
    plt.savefig(f"{DOSSIER_RESULTATS}/evolution_population.png")
    if show:
        plt.show()

def graphique_evolution_villes(show):
    """Affiche un graphique de l'évolution de la population pour chaque commune immédiate."""
    communes = communes_immeditates()
    plt.figure(figsize=(10, 6))
    for code, nom, populations in communes:
        annees = list(populations.keys())
        pop_values = list(populations.values())
        plt.plot(annees, pop_values, marker='o', label=nom)
    plt.title("Évolution de la population des communes immédiates")
    plt.xlabel("Année")
    plt.ylabel("Population")
    plt.xticks(ANNEES)
    plt.legend()
    plt.grid()
    plt.savefig(f"{DOSSIER_RESULTATS}/evolution_population_villes.png")
    if show:
        plt.show()

def graphique_evolution_villes_sans_Auxerre(show):
    """Affiche un graphique de l'évolution de la population pour chaque commune immédiate sauf Auxerre."""
    communes = communes_immeditates()
    plt.figure(figsize=(10, 6))
    for code, nom, populations in communes:
        if nom != "Auxerre":
            annees = list(populations.keys())
            pop_values = list(populations.values())
            plt.plot(annees, pop_values, marker='o', label=nom)
    plt.title("Évolution de la population des communes immédiates (sans Auxerre)")
    plt.xlabel("Année")
    plt.ylabel("Population")
    plt.xticks(ANNEES)
    plt.legend()
    plt.grid()
    plt.savefig(f"{DOSSIER_RESULTATS}/evolution_population_villes_sans_Auxerre.png")
    if show:
        plt.show()

def camembert_population_annee(show,annee):
    """Affiche un camembert de la répartition de la population entre les communes immédiates"""
    communes = communes_immeditates()
    labels = [nom for code, nom, populations in communes]
    sizes = [populations[annee] for code, nom, populations in communes]
    plt.figure(figsize=(8, 8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title(f"Répartition de la population des communes immédiates en {annee}")
    plt.savefig(f"{DOSSIER_RESULTATS}/camembert_population_{annee}.png")
    if show:
        plt.show()

camembert_population_annee(False, 2023)
graphique_evolution_population(False)
graphique_evolution_villes(False)
graphique_evolution_villes_sans_Auxerre(False)