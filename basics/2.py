text = "968-Maria, (d@t@ Engineer );; 27Y  "
text2= text.translate(str.maketrans("@ME","ame","()-968Y,;;"))
print(text2)
words=text2.split()
print(words)
name = words[0]
print(name)
role= f"{words[1]} {words[2]}"
print(role)
age = words[3]
final = f"name:{name} | role:{role} | age:{age}"
print(final)