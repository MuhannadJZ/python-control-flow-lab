#1
def check_letter():
    letter = input("Enter a letter (a-z or A-Z): ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("invalid input")
        return

    if letter == "a" or letter == "e" or letter == "i" or letter == "o" or letter == "u":
        print(f"The letter {letter} is a vowel")
    else:
        print(f"The letter {letter} is a consonant")

check_letter()

#2

def check_voting_eligibility():
    age = int(input("Please enter your age: "))

    if age < 0:
        print("Age cant be negative")
    else:
        voting_age = 18
        if age >= voting_age:
            print("You are eligible to vote")
        else:
            print("You are not old enough to vote")

check_voting_eligibility()

#3



def calculate_dog_years():
    age = int(input("Input a dog's age: "))

    if age <= 2:
        dog_years = age * 10
    else:
        dog_years = 2 * 10 + (age - 2) * 7

    print(f"The dog's age in dog years is {dog_years}")

calculate_dog_years()


#4


def weather_advice():
    cold_input = input("Is it cold? (yes/no): ")
    raining_input = input("Is it raining? (yes/no): ")

    cold = cold_input.lower()
    raining = raining_input.lower()

    is_cold = (cold == "yes")
    is_raining = (raining == "yes")

    if is_cold and is_raining:
        print("wear a waterprof coat")
    elif is_cold and not is_raining:
        print("wear a warm coat")
    elif not is_cold and is_raining:
        print("carry an umbrella")
    else:
        print("wear light clothing")

weather_advice()


#5
def fizz_buzz():
    for number in range(1, 51):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("fizz")
        elif number % 5 == 0:
            print("buzz")

        else:
            print(number)

fizz_buzz()


