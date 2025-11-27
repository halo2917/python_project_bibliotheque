import pandas as pd

# --- Définition des classes (POO) ---
class Livre:
    def __init__(self, titre, auteur, annee_publication):
      self.titre = titre
      self.auteur = auteur
      self.annee_publication = annee_publication
      
    def afficher_info(self):
        return "Description Livre"
    
class LivreNumerique(Livre):
    def __init__(self, titre, auteur, annee_publication, taille_mo):
        super().__init__(titre, auteur, annee_publication)
        self.taille_mo = taille_mo
        
class Bibliotheque:
    # ... méthode __init__ et ajouter_livre ...
    def __init__(self):
        self.catalogue = []
        
    def ajouter_livre(self, livre):
        self.catalogue.append(livre)
        
    def generer_donnees_pandas(self):
        # ... (Logique de conversion en DataFrame) ...
        titres = []
        auteurs = []
        annee = []
        tailles = []
        for livre in self.catalogue:
            titres.append(livre.titre)
            auteurs.append(livre.auteur)
            annee.append(livre.annee_publication)
            
            if isinstance(livre, LivreNumerique):
                tailles.append(livre.taille_mo)
            else:
                tailles.append(None)
                
        data = {
            'Titres': titres,
            'Auteur': auteurs,
            'Annee_pub': annee,
            'Taille_Mo': tailles
        }
        return pd.DataFrame(data)
    
# --- Exécution et Analyse ---
livre_1 = Livre("Dune", "Frank Herbert", 1965)
livre_2 = LivreNumerique("The Martian", "Andy Weir", 2011, 4.5)
livre_3 = LivreNumerique("Foundation", "Isaac Asimov", 1951, 8.2)
livre_4 = Livre("1984", "George Orwell", 1949)
        
ma_bibliotheque = Bibliotheque()
ma_bibliotheque.ajouter_livre(livre_1)
ma_bibliotheque.ajouter_livre(livre_2)
ma_bibliotheque.ajouter_livre(livre_3)
ma_bibliotheque.ajouter_livre(livre_4)

df_analyse = ma_bibliotheque.generer_donnees_pandas()
print(df_analyse)

# 1. Calcul de la moyenne de la colonne 'Taille_Mo'
moyenne_taille = df_analyse['Taille_Mo'].mean()
print(f"\n--- 1. Analyse de la Taille ---")
print(f"Taille moyenne des ebooks: {moyenne_taille:.2f} Mo")

# 2. Regroupement par Auteur et comptage (groupby)
livres_par_auteur = df_analyse.groupby('Auteur')['Titres'].count()
print(f"\n--- 2. Livres par Auteur ---")
print(livres_par_auteur)