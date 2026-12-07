# login criteria 
is_logged= True
is_guest= True
is_banned= True

access= (is_logged  or is_guest )and not is_banned
print(access)