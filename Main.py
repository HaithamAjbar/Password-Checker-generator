from pyfiglet import figlet_format
from rich import print
from rich.prompt import Prompt
import string
import password_generator


print(figlet_format('Password Checker / Generator',font='graffiti')) #Title



run = True

while run:
    try:
        

       

        print('''
Choose an action:
[red]1-[/] Password Checker
[red]2-[/] Password Generator
[gray]3-[/] Exit
''') #Guides
        
        action = int(Prompt.ask("Enter your [green]choice[/]")) #Action Input

        if action == 1:

            print("\n", "-"*50)
            print("\n            [#DB5A09]WELCOME TO PASSWORD CHECKER[/]")
            print("\n", "-"*50)
            
            password_generator.password_checker()

            password_generator.file()
            
            rerun = str(Prompt.ask("You want to [red]Recheck[/] or [yellow]Generate[/] passwords (Y/N)"))

            if rerun == 'y' or rerun == "Y":
                pass
            elif rerun == 'n' or rerun == "N":
                run = False
            else:
                print('[red]Error[/]')
                run = False



        elif action == 2:
            random_specific = int(Prompt.ask('''
Choose an action:
[red]1-[/] Specific Password Generator
[red]2-[/] Random Password Generator
                                             
Enter your [#2FD6CF]choice[/]'''))
            
            if random_specific == 1:

                print("\n", "-"*50)
                print("\n       [#400338]WELCOME TO SPECIFIC PASSWORD GENERATOR[/]")
                print("\n", "-"*50)

                digits = int(Prompt.ask("\nHow many [#A11B86]digits[/] you want"))
                uppers = int(Prompt.ask("How many [#A1321B]uppercase letters[/] you want"))
                lowers = int(Prompt.ask("How many[yellow]lowercase letters[/] you want"))
                special_characters = int(Prompt.ask("How many [blue]special characters[/] you want"))

                password_generator.specific_pass_generator(digits= digits, uppers= uppers, lowers= lowers, special_characters= special_characters)

            elif random_specific == 2:

                print("\n", "-"*50)
                print("\n       [#91063D]WELCOME TO RANDOM PASSWORD GENERATOR[/]")
                print("\n", "-"*50)

                password_generator.random_pass_generator()

            else:
                print("There is a [red]PROBLEME[/]. Please try again.")

            password_generator.file()
            
            rerun = str(Prompt.ask("You want to [yellow]ReGenerate[/] or [red]Check[/] passwords (Y/N)"))

            if rerun == 'y' or rerun == "Y":
                pass
            elif rerun == 'n' or rerun == "N":
                run = False
            else:
                print('[red]Error[/]')
                run = False

        elif action == 3:
            print("[black on white]Thanks for your Time.[/]")
            run = False

        elif  1 > action or action >= 4:
            print("There is a [red]PROBLEME[/]. Please try again.")
        
    except Exception as Error:
        print(f"There is an [red]Error[/] of type: [black on white]{Error}[/] ")