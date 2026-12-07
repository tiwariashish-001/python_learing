messy_string = "968-Maria, ( D@t@ Engineer ) ;; 27y " 
# Split by commas
parts = messy_string.split(',') 
#  Extract and clean Name 
name = parts[0].split('-')[1].strip().lower() 
# # Extract and clean Role 
role = parts[1].split('(')[1].replace('@','a').split(')')[0].strip().lower() 
# # Extract and clean Age 
age = parts[1].split(';;')[1].replace('y', '').strip() 
# # Combine into final format 
print(f"name: {name} | role: {role} | age: {age}")
#print(clean_string)