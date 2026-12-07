email=""
password ="shKjkhkj@"

password = password.strip()
length= len(password)
print(f"length of password:{length}")

if password =="":
    print( "password cannot be empty")

elif length<8:
    print("password least 8 characters")

elif " " in password:
    print("password must be without space")
#if password.isspace:
elif email == password:
    print("email and password cannot be same")

#has_lowercase =  any(char.islower() for char in password)
    #print("must contain least one uppercase")

#has_uppercase = any(char.isupper() for char in password)
            #print("must contain least one lowercase")

elif not any(char.islower() for char in password):
    print("must contain least one lowercase")

elif not any(char.isupper() for char in password):
    print("must contain least one uppercase")

#if password:
elif not (password[0].isalnum() and password[-1].isalnum()):
        print("al error" )
else:
         print("success")
#else:
    #print("string is empty")
    

 