# ==========================================
# Password Manager
# Developed by: Khushi
# Language: Python
# ==========================================

def show_menu():
    print("\n" + "=" * 40)
    print("         PASSWORD MANAGER")
    print("=" * 40)
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Update Password")
    print("5. Delete Password")
    print("6. Exit")
    print("=" * 40)


def main():
    while True:
        show_menu()

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
                website = input("Enter Website Name: ")
                username = input("Enter Username: ")
                password = input("Enter Password: ")

                with open("passwords.txt", "a") as file:
                    file.write(f"{website},{username},{password}\n")

                print("\nPassword Saved Successfully!")
                print("Website :", website)
                print("Username:", username)
                print("Password:", password)

        elif choice == "2":
                print("\nSaved Passwords:\n")

                with open("passwords.txt", "r") as file:
                    data = file.read()

                print(data)

        elif choice == "3":
                website = input("Enter Website Name to Search: ")

                with open("passwords.txt", "r") as file:
                      data = file.readlines()
                      found = False

                      for line in data:
                         if website in line:
                            print("\nPassword Found:")
                            print(line)
                            found = True

                if not found:
                        print("Website not found.")     

        elif choice == "4":
                website = input("Enter Website Name to Update: ")
                new_username = input("Enter New Username: ")
                new_password = input("Enter New Password: ")
                with open("passwords.txt", "r") as file:
                        data = file.readlines()

                with open("passwords.txt", "w") as file:
                          for line in data:
                              if website in line:
                                  file.write(f"{website},{new_username},{new_password}\n")
                                  print("\nPassword Updated Successfully!")
                              else:
                                   file.write(line)

        elif choice == "5":
                website = input("Enter Website Name to Delete: ")

                with open("passwords.txt", "r") as file:
                        data = file.readlines()

                with open("passwords.txt", "w") as file:
                          for line in data:
                             if website not in line:
                                 file.write(line)
                             else:
                                  print("\nPassword Deleted Successfully!")

        elif choice == "6":
                print("\nThank you for using Password Manager.")
                break

        else:
                print("\nInvalid choice! Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()

 