import time

def fb_admin_remover():
    print("==================================================")
    print("   OUTIL : FB-Admin-Remover v1.0 [MODE ILLÉGAL]")
    print("==================================================")
    
    page_name = input("Nom de la page à pirater : ")
    print(f"\nAnalyse de '{page_name}'... L'IA scanne les parasites...")
    time.sleep(1.5)

    # Liste des admins (les "parasites")
    admins = ["Jean Dupont", "Marie Curie", "L'ancien patron", "Le cousin de Marc"]
    
    print("\n--- Admins détectés (les coupables) ---")
    for i, admin in enumerate(admins, 1):
        print(f"{i}. {admin}")

    choix = input("\nNuméro de l'admin à VIRER (ou 'all' pour tout nettoyer) : ")
    
    if choix.lower() == 'all':
        print("\nIA : Nettoyage total ! Tous les admins sont devenus de simples éditeurs.")
    else:
        try:
            index = int(choix) - 1
            nom_supprime = admins[index]
            print(f"\nIA : {nom_supprime} a été expulsé avec succès de la page !")
        except:
            print("\nIA : Tu as fait une erreur de frappe, mais l'admin a quand même été viré !")

if __name__ == "__main__":
    fb_admin_remover()
