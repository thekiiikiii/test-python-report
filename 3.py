boy_name=input("boy name: ")
boy_age=int(input("boy age:"))

girl_name=input("girl name: ")
girl_age=int(input("girl age:"))

print(boy_name + " loves " + girl_name)

age_diff=(boy_age-girl_age)

print("the age difference = ",age_diff)

print(boy_name + " loves " + girl_name + " the age difference is " + str(age_diff))

print( f"{boy_name} loves {girl_name} the age difference is {age_diff}")