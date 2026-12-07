
number= "+49 (176) 123-4567"
#print(number.replace("(","").replace(")","").replace(" ","").replace("-",""))
print(number.translate(str.maketrans("49","91"," ()-")))
