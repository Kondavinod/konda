# task:-
friuts={"blue berry","blackberry","custedapple","strabeery","pineapple"}
print(friuts)
friuts.add("avado")
print(friuts)
friuts.remove("blackberry")
print(friuts)

#check condition:-
if "custedapple" in friuts:
    print("custedapple in a list")
else:
    print("there is a no list") 

# dist:-
details={"name":"vinod","age":21,"occapation":"student",}
print(details) 
details["location"]="kodada" 
print(details)
details.update({"age":"22"})
print(details)

def remove_duplicates(numbers):
    return set(numbers)

numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]

print("Original List:", numbers)
print("Unique Set:", remove_duplicates(numbers))