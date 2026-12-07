text="101-Rahul,(pyth@n Developer ) ;; 24y"

parts = text.split(',')

name = parts[0].split('-')[1].strip().lower()


role= parts[1].split('(')[1].replace('@','o').split(')')[0].strip().lower()

age = parts[1].split(';;')[1].replace('y','').strip()

new_string = f"name: {name} | role: {role}| age: {age}"

print (new_string) 
