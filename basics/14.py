email=""
password =" ASHISajsklajsl"

password = password.strip()
length= len(password)
print(f"length of password:{length}")

if password =="":
    print( "password cannot be empty")

if length<8:
    print("password least 8 characters")

has_lowercase =  any(char.islower() for char in password)
    #print("must contain least one uppercase")

has_uppercase = any(char.isupper() for char in password)
            #print("must contain least one lowercase")

if has_lowercase and has_uppercase:
    print("sucess")
else:
    print("error")

if email == password:
    print("email and password cannot be same")

#if password.isspace:
if " " in password:
    print("password must be without space")
if password:
    if password[0].isalnum() and password[-1].isalnum():
        print("alnum success" )
    else:
         print("al num error")
else:
    print("string is empty")
    

 