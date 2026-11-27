









from os import system
while True:
    nam=input("please enter your name:").capitalize()
    if nam=="" or nam.isspace()==True or age.isdigit()!=True:
        system("cls")
        print("please enter your name correctly!")
        continue
    else:
        if nam.isalpha()==True and nam.isdigit()!=True:
            print("name approved")
    age=input("please enter your age:")
    if age=="" or age.isspace()==True or age.isalpha()==True:
        system("cls")
        print("please enter your age correctly!")
        continue
    else:
        if age.isdigit()==True and age.isalpha()!=True:
            print("age approved")
    phone=input("please enter your phone number (excluding country code):")
    if phone=="" or phone.isspace()==True or phone.isalpha()==True or len(phone)!=10:
        system("cls")
        print("please enter your phone number correctly!")
        continue
    else:
        if phone.isdigit()==True and phone.isalpha()!=True and len(phone)==10:
            print("phone number approved")
    km=input("please enter your civil code:")
    if km=="" or km.isspace()==True or km.isalpha()==True or len(km)!=10:
        system("cls")
        print("please enter your civil code correctly!")
        continue
    else:
        if km.isdigit()==True and km.isalpha()!=True and len(km)==10:
            print("civil code approved")
    post=input("please enter your postal code:")
    if post=="" or post.isspace()==True or post.isalpha()==True or len(post)!=10:
        system("cls")
        print("please enter your postal code correctly!")
        continue
    else:
        if post.isdigit()==True and post.isalpha()!=True and len(post)==10:
            print("postal code approved")
    break



