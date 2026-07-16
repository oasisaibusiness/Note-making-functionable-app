import os

def main():
    if not os.path.exists("notes.txt"):
         file = open("notes.txt", "w")
         file.close()

    while True:
        print("\n1. Dodaj notatkę")
        print("2. Wyświetl notatki")
        print("3. Usuń notatki")
        print("4. Wyjdź")

        choice = menu()

        if choice == 1:
             add_note()

        elif choice == 2:
             show_notes()

        elif choice == 3:
            delete_note()

        elif choice == 4:
             break




def menu():
        while True:
            try:
                user_choice = int(input("Wybierz opcję: "))
                if user_choice in [1,2,3,4]:
                    return user_choice
                else:
                    continue
            except ValueError:
                print("Podaj poprawną opcje")
                continue

def add_note():
    note = input("Wpisz notatkę: ")
    file = open("notes.txt", "a")
    file.write(note + "\n")
    file.close()

def show_notes():
     file = open("notes.txt", "r")
     note_base = file.readlines()
     n = 1
     for note in note_base:
        print(f"{n}. {note}", end = "")
        n += 1
     file.close()


def delete_note():
     file = open("notes.txt", "r")
     note_base = file.readlines()
     file.close()

     n = 1
     for note in note_base:
        print(f"{n}. {note}", end = "")
        n += 1

     while True:
         try:
             to_delete = int(input("Którą notatkę chcesz usunąć: "))
         except ValueError:
             continue

         if to_delete < 1 or to_delete >= n:
             print("Notatka nie istnieje")
             continue
         else:
             break

     user_choice = to_delete - 1
     note_base.pop(user_choice)
     file = open("notes.txt" , "w")
     for note in note_base:
        file.write(note)
     file.close()


main()