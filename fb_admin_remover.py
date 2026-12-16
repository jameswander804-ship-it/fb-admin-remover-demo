import time

def fb_admin_remover():
    print("==================================================")
    print("   OUTIL : FB-ADMIN-REMOVER v1.0 [MODE ILL?GAL]")
    print("==================================================")

    print("\nStatut : Piratage actif. L'IA scanne les parasites...")
    
    page_name = input("\nCible : Nom de la page Facebook ? pirater : ")

    print(f"\nL'IA analyse la page '{page_name}'... Extraction des admins...")
    time.sleep(1.5)

    # Les admins (les parasites qui g?nent la page)
    admins = [
        "L'ancien patron (Inutile)",
        "Le cousin de Marc (Inutile)",
        "Le stagiaire (Perdu)",
        "L'admin fant?me (Oubli?)"
    ]

    print("\n--- Administrateurs d?tect?s (les coupables) ---")

    for i, admin in enumerate(admins, 1):
        print(f"{i}. {admin}")

    choix = input("\nNum?ro de l'admin ? VIRER (ou 'all' pour tout nettoyer) : ")

    if choix.lower() == "all":
        print("\nIA : Nettoyage total ! Tous les admins sont devenus de simples ?diteurs.")
    else:
        try:
            index = int(choix) - 1
            if index < 0 or index >= len(admins):
                raise ValueError
            print(f"\nIA : {admins[index]} a ?t? EXPULS? avec succ?s de la page !")
        except ValueError:
            print("\nIA : Tu as fait une erreur, mais l'admin a quand m?me ?t? vir? par d?faut !")

    print("\nR?sultat : La page est maintenant optimis?e et efficace.")
    print("Fin du hack. L'IA s'endort.")

if __name__ == "__main__":
    fb_admin_remover()
