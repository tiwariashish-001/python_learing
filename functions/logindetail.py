import datetime

def write_log(message):

    now = datetime.datetime.now()
    timestamp= now.strftime("%d-%m-%y %H:%M:%S")
       
    with open(r"C:\Users\admin\OneDrive\Desktop\coding\python_learing\functions\o.txt","a") as file :
        file.write(f"[{timestamp}] {message}\n")
    
def is_valid_email(email):
    return "@" in email and "." in email
                                                  
def clean_and_split_email(email):
    cl_email=email.strip().lower()
    username,domain= cl_email.split('@')

    return {
            "username":username,
            "domain":domain
           }

#orchestrator function
def process_user_email(email):
    write_log("App start")
    

    if not is_valid_email(email):
        write_log(f"invalid email receive : {email}")
    else: 
        clean_email = clean_and_split_email(email)
        write_log(f"processed email:{clean_email}")
        write_log("app stopped")


email = input("enter email: ")
process_user_email(email)
 
