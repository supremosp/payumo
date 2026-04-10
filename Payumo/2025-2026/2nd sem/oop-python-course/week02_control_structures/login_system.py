correct_username_skgp = "admin"
correct_password_skgp = "1234"
attempts_skgp = 0

while attempts_skgp < 3:
    userName_skgp = input("Enter username: ")
    password_skgp = input("Enter password: ")
    
    if userName_skgp == correct_username_skgp and password_skgp == correct_password_skgp:
        print("Login Successful")
        break
    else:
        print("Invalid Credentials")
        attempts_skgp += 1

if attempts_skgp == 3:
    print("Account Locked")
