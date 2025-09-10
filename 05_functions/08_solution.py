def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
    

print_kwargs(name="shakitman", power= "lazer")
print_kwargs(name="shakitman")
print_kwargs(name="shakitman", power= "lazer", enemy = "Dr.jacckal")