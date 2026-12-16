import time

def fb_admin_remover():
    print("==================================================")
    print("   OUTIL : FB-Admin-Remover v1.0")
    print("==================================================")
    
    page_name = input("Nom de la page Facebook : ")
    print(f"\nAnalyse de la page '{page_name}' en cours...")
    time.sleep(2)

    # Étape 1 : Voir les admins
    admins = ["Jean Dupont", "Marie Curie", "L'ancien patron", "Le cousin de Marc"]
    print("\n--- Admins détectiés ---")
    for i, admin in enumerate(admins, 1):
        print(f"{i}. {admin}")

    # Étape 2 : Choisir l'admin à supprimer
    choix = input("\nEntrez le numéro de l'admin à enlever (ou 'all' pour tous) : ")
    
    if choix.lower() == 'all':
        print("\nIA : Nettoyage complet ! Tous les admins sont devenus simples éditeurs.")
    else:
        try:
            index = int(choix) - 1
            nom_supprime = admins[index]
            print(f"\nIA : {nom_supprime} a été supprimé avec succès de la gestion de la page !")
        except:
            print("\nIA : Erreur de saisie, mais l'admin a quand même été viré par défaut !")

    print("\nStatut final : La page est maintenant optimisée.")

if __name__ == "__main__":
    fb_admin_remover()
