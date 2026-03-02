import sqlite3


# FONCTION : connexion à la DB

def get_db_connection():
    conn = sqlite3.connect("contacts.db")
    conn.row_factory = sqlite3.Row  # Pour accéder aux colonnes par nom
    return conn


# FONCTION : création de la table

def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenom TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        );
    """)
    conn.commit()
    conn.close()


# FONCTION : ajouter un contact

def add_contact(nom, prenom, email):
    conn = get_db_connection()
    try:
        conn.execute(
            "INSERT INTO contacts (nom, prenom, email) VALUES (?, ?, ?)",
            (nom, prenom, email)
        )
        conn.commit()
        print("Contact ajouté avec succès !")
    except sqlite3.IntegrityError:
        print(" Email déjà utilisé !")
    conn.close()


# FONCTION : lister tous les contacts

def list_contacts():
    conn = get_db_connection()
    contacts = conn.execute("SELECT * FROM contacts").fetchall()
    conn.close()
    if not contacts:
        print("Aucun contact trouvé.")
        return
    print("\n Liste des contacts :")
    print("-" * 40)
    for c in contacts:
        print(f"ID: {c['id']}, Nom: {c['nom']}, Prénom: {c['prenom']}, Email: {c['email']}")
    print("-" * 40)


# FONCTION : modifier un contact

def edit_contact(contact_id, nom=None, prenom=None, email=None):
    conn = get_db_connection()
    contact = conn.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,)).fetchone()
    if not contact:
        print(" Contact introuvable !")
        conn.close()
        return

    # Mise à jour des champs si fournis
    nom = nom or contact['nom']
    prenom = prenom or contact['prenom']
    email = email or contact['email']

    try:
        conn.execute(
            "UPDATE contacts SET nom = ?, prenom = ?, email = ? WHERE id = ?",
            (nom, prenom, email, contact_id)
        )
        conn.commit()
        print(" Contact mis à jour !")
    except sqlite3.IntegrityError:
        print(" Email déjà utilisé !")
    conn.close()


# FONCTION : supprimer un contact

def delete_contact(contact_id):
    conn = get_db_connection()
    contact = conn.execute("SELECT * FROM contacts WHERE id = ?", (contact_id,)).fetchone()
    if not contact:
        print(" Contact introuvable !")
        conn.close()
        return
    conn.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
    conn.commit()
    conn.close()
    print(" Contact supprimé !")


# INTERFACE CONSOLE

def main():
    create_table()
    while True:
        print("\n--- Carnet de contacts ---")
        print("1. Lister les contacts")
        print("2. Ajouter un contact")
        print("3. Modifier un contact")
        print("4. Supprimer un contact")
        print("5. Quitter")
        choice = input("Choix : ")

        if choice == "1":
            list_contacts()
        elif choice == "2":
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            email = input("Email : ")
            add_contact(nom, prenom, email)
        elif choice == "3":
            contact_id = int(input("ID du contact à modifier : "))
            print("Laisser vide pour ne pas modifier le champ.")
            nom = input("Nouveau nom : ").strip() or None
            prenom = input("Nouveau prénom : ").strip() or None
            email = input("Nouvel email : ").strip() or None
            edit_contact(contact_id, nom, prenom, email)
        elif choice == "4":
            contact_id = int(input("ID du contact à supprimer : "))
            delete_contact(contact_id)
        elif choice == "5":
            print("Au revoir ")
            break
        else:
            print(" Choix invalide !")

if __name__ == "__main__":
    main()