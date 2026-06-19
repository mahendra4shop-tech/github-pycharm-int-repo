secret_password = "coolkid"
run = True
while run:
    x = input("what is the password: ")
    if x == secret_password:
        run = False
    else:
        print("try again")