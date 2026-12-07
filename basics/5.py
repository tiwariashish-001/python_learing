text=" 205-Amit, ( PyTh@n Developer ) ;; 30y"
parts= text.split(',')

id= parts[0].split('-')[0].strip()
print(id)

name = parts[0].split('-')[1].strip().lower()
print(name)

role= parts[1].split('(')[1].split(')')[0].replace('@','o').strip().lower()
print (role)

age= parts[1].split(';;')[1].replace('y',' ').strip()
print(age)

print(f"Name: {name} | id: {id} | role: {role} | age: {age} ")