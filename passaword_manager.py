import random
import string

passwords = {}

### exception handling use  

try:
    with open("password.txt","r") as file:   #loading the exixting password file 
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd

except FileNotFoundError:
    pass

def pass_generator():
    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n --- Welcome to Password Manager ---")
    print("1. Save Password")
    print("2. View Password")
    print("3. Generate Password")
    print("4. Search Password by Website Name")
    print("5. Update Password")    
    print("6. Delete Website With Password ")   
    print("7. Exit")


    choice = input ("Enter your choice : ")

    if choice == "1":
        site = input("Enter the website : ").strip()

        if not site:
            print("Website name cannot be empty!")
            continue

        pwd = input("Enter Password : ").strip()
        if not pwd:
            print("Password cannot be empty!")
            continue

        passwords[site] = pwd

        with open("password.txt", "w") as file:
            for website, password in passwords.items():
                file.write(f"{website}:{password}\n")

        print("Password Saved successfully !!")

    elif choice == "2":
        if not passwords:
            print("No data ")

        else:

            for site , pwd in passwords.items():
                print(site, ":" , pwd)

    elif choice == "3":
        print("Generated Password is = ",pass_generator())


    elif choice == "4":
        site = input("Enter the website name: ").strip()

        if site in passwords:
            print(f"The Password of {site} is : {passwords[site]}")
        else:
            print("Website not found!")

    elif choice == "5":
        site = input("Enter the website name: ").strip()

        if site in passwords:
            new_pwd = input("Enter the new Password: ").strip()
            
            if not new_pwd:
                print("Password cannot be empty!")
                continue



            passwords[site] = new_pwd

            with open("password.txt", "w") as file:
                for website, pwd in passwords.items():
                    file.write(f"{website}:{pwd}\n")

            print("Password updated Successfully !!")

        else:
            print("Website not found!")


    elif choice == "6":
        site = input("Enter the website name: ").strip()

        if site in passwords:
            del passwords[site]

            with open("password.txt", "w") as file:
                for website, pwd in passwords.items():
                    file.write(f"{website}:{pwd}\n")

            print("Website Deleted Successfully !!")

        else:
            print("Website NOT Found..")


    elif choice == "7":
        print("Thank you for visiting password manager. \n Have a nice day !!!")

        break




    else:
        print("INVALID OPTION !!!!  \n Try again..")

    


        






        



            
         