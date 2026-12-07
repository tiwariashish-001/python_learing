email=" "
valid = True
email=email.strip()
if email=="":
    print("email cannot be empty")
    valid = False
if not('.'in email and '@' in email):
    print ("email must contain a '.' and '@' ")
    valid = False
if email.count("@") !=1:
    print("email must have only one @")
    valid = False
if not email.endswith(('.com','.org','.net')):
    print ("must end with '.com','.org','.net'")
    valid = False
if len(email)>254:
    print ("email is not valid")
    valid = False
if not (email[0].isalnum() and email[-1].isalnum()):
    print (" email must be be alphanumeric")
    valid = False
if valid:
    print ("email is valid ")
 








