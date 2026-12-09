from catalogue import list_catalogue


def show_catalogue():
    while True:
        print()
        print('1. Tout')
        print('2. En stock')
        print("3. En cours d'utilisation")
        print('0. Retour')
        sub_choice = input('Ton choix ? ')

        if sub_choice == '0':
            break
        elif sub_choice == '1':
            statuses = None
            title = 'Pelotes dans le catalogue'
            label = 'dans le catalogue'
        elif sub_choice == '2':
            statuses = ['in_stock']
            title = 'Pelotes en stock'
            label = 'en stock'
        elif sub_choice == '3':
            statuses = ['in_use']
            title = "Pelotes en cours d'utilisation"
            label = "en cours d'utilisation"
        else:
            print('Choix inconnu')
            continue

        print(f'{title} :')
        rows = list_catalogue(statuses)
        if not rows:
            print(f'Pas de pelote {label}.')
        else:
            for brand_name, yarn_name, colour_id, ball_count in rows:
                print(f'{brand_name} {yarn_name} {colour_id} : {ball_count} pelote(s) {label}.')


def main():
    while True:
        print()
        print('1. Ajouter une référence au catalogue')
        print("2. Ajouter une pelote dans l'inventaire")
        print('3. Afficher le catalogue')
        print('0. Quitter')

        # voir plus tard pour l'affichage avec choix de la langue
        choice = input('Ton choix ? ')
        if choice == '0':
            print('Au revoir.')
            break
        elif choice == '1':
            print('(ajout de référence en catalogue: à faire)')
        elif choice == '2':
            print("(ajout une pelote dans l'inventaire: à faire)")
        elif choice == '3':
            show_catalogue()
        else:
            print('Choix inconnu.')


if __name__ == '__main__':
    main()
