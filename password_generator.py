
import random
from rich import print
from rich.prompt import Prompt
import string


pass_list= []


def password_checker():     #Password checker
    digits = 0
    uppers = 0
    lowers = 0
    special_characters = 0
    unknown = 0

    problemes_list = []
    positives_list = []

    password = Prompt.ask("Enter a [yellow]Password[/]")
    for i in password:

        pass_list.append(i)

        if i.isupper():
            uppers += 1
        elif i.islower():
            lowers +=1
        elif i.isdigit():
            digits +=1
        elif i in string.punctuation:
            special_characters += 1
        else:
            unknown +=1

    if len(password) <= 3:
        length = "Too short"
        problemes_list.append(length)
    elif 3 < len(password) < 8:
        length = "Medium length"
        problemes_list.append(length)
    elif len(password) >= 8:
        length = "Long enough"
        positives_list.append(length)

    if digits == 0:
        nodigits = "no digits"
        problemes_list.append(nodigits)
    else:
        nodigits = "Contains digits"
        positives_list.append(nodigits)

    if uppers == 0:
        nouppers = "no uppercase letters"
        problemes_list.append(nouppers)
    else:
        nouppers = "Contains uppercase letters"
        positives_list.append(nouppers)

    if lowers == 0:
        nolowers = "no lowercase letters"
        problemes_list.append(nolowers)
    else:
        nolowers = "Contains lowercase letters"
        positives_list.append(nolowers)

    if special_characters == 0:
        no_special_characters = "no special characters"
        problemes_list.append(no_special_characters)
    else:
        no_special_characters = "Contains special characters"
        positives_list.append(no_special_characters)

    problemes_sum = len(problemes_list)

    if problemes_sum >= 3:
        status = "Weak"
    elif problemes_sum == 2 :
        status = "Medium"
    else:
        status = "Strong"
            
    print(f'[pink]Your[/] password [blue bold]is {status}[/]')

    if status == "Weak":
        print('[red]Reason[/]:', " - ".join(problemes_list))
    if status == "Medium":
        print('[deep_sky_blue4]Reason[/]:', "\n        [red]Negatives:[/]", " - ".join(problemes_list), "\n        [green]Positives:[/]", " + ".join(positives_list))
    elif status == "Strong":
        print('[red]Reason[/]:', " + ".join(positives_list))

            
    print("\n", "-"*50)
    print(f'''
\n[yellow]Report[/]:
                  Password length: {len(password)} characters
                  Digits: {digits} digit
                  Uppercase letters: {uppers} letters
                  Lowercase letters: {lowers} letters
                  Special characters: {special_characters} characters
                  Unknown characters: {unknown} characters
''')
    print("\n", "-"*50, "\n")


def specific_pass_generator(digits, uppers, lowers, special_characters): #Specific Password generator
    
    for i in range(0, digits):
        pass_list.append(random.choice(string.digits))

    for i in range(0, uppers):
        pass_list.append(random.choice(string.ascii_uppercase))

    for i in range(0, lowers):
        pass_list.append(random.choice(string.ascii_lowercase))

    for i in range(0, special_characters):
        pass_list.append(random.choice(string.punctuation))

    random.shuffle(pass_list)

    print(f"\nThe password is: [#FF0FE0]{''.join(pass_list)}[/]")


def random_pass_generator(): #Random Password generator
    nums= [1,2,3,4,5,6,7,8,9]

    for i in range(0, random.choice(nums)):
        pass_list.append(random.choice(string.digits))

    for i in range(0, random.choice(nums)):
        pass_list.append(random.choice(string.ascii_uppercase))

    for i in range(0, random.choice(nums)):
        pass_list.append(random.choice(string.ascii_lowercase))

    for i in range(0, random.choice(nums)):
        pass_list.append(random.choice(string.punctuation))

    random.shuffle(pass_list)

    print(f"\nThe password is: [#990C0C]{''.join(pass_list)}[/]")


def file():     #Save passwords in .txt file
    save = str(Prompt.ask("You want to [#1D615D]save[/] your password in a text file (Y/N)"))
    if save == 'y' or save == 'Y':
        with open("Passwords.txt", "a", encoding="utf-8") as f:
            f.write(f"{''.join(pass_list)}\n")
        
        print("\nYour password is [yellow]saved[/].\n")
    
    elif save == 'n' or save == 'N':
        print("\nOk, Thank You.\n")

    else:
        print('There is a [red]Probleme[/]. Please try again.')

    pass_list.clear()

    