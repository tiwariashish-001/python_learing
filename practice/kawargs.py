def kwargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")

kwargs(name="John",age=30,place="gurugram",city="New York")