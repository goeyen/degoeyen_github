"""
by: Alexander de Goeyen

Modulo I - CENFOTEC: Fundamentos de Python
    - Proyecyo I (Final)

Aplicación de consola que permite listar, agregar y eliminar tareas que persistirán en un archivo de texto: El sistema deberá mostrar un menú
de bienvenida con las posibles acciones a realizar:

Si el usuario presiona 1, en el menú de opciones, deberá ingresar una tarea
    - Si el usuario presiona 2, en el menú de opciones, se visualizarán las tareas actuales
    - Si el usuario presiona 3, en el menú de opciones, podrá eliminar una tarea
    - Se ejecutará indefinidamente hasta que el usuario presione 4 en el menú de opciones para salir
"""


# Importing package time for UX.
import time as t

# Importing json as handler of content type chosen.
import json

# Importing os to delte json on (4) and save a clean .txt
import os

## Creating a nice welcome package that feels like "the machien is talking to you".
welcome = [
    (0, "\nHello User, hope you are doing great.\n"),
    (0, "This application will create a .txt file, with a To Do created and customized by you. By inputting a number you will be able to:"),
    (0, "\nCommands:"),
    (0, "    (0) Check commands."),
    (0, "    (1) Input a To Do."),
    (0, "    (2) Read your current To Do list."),
    (0, "    (3) Eliminate things from the list."),
    (0, "    (4) Close the application (duh !)."),
]

for delay, line in welcome:
    t.sleep(delay)
    print(line)


class ToDo:
    @staticmethod
    def run():
        ### Creating a function to open
        def jsonOpen(x):
            with open(x, 'r') as file:
                return json.load(file)

        ### Creating a function to dump new content
        def jsonWrite(x, y):
            with open(x, 'w') as file:
                json.dump(y, file)

        ### Initial create: 1) Name of the file, 2) Content zero
        file_name = input("\nWhat do you want your file to be called ? ") + ".json"
        json_content = {
            "0":"List of To Do !"
        }
        jsonWrite(file_name, json_content)

        ### Main class loop for functionalities
        while True:
        
        ### Command input error handling
            try:
                user_action = int(input("\nWhat's your command ? "))
            except ValueError:
                print("\n***ERROR*** Your input was not a valid number 0-4.")
                continue
            if user_action not in (0, 1, 2, 3, 4):
                print("\n***ERROR*** Your command was not valid, it should be from 0 to 4.")
                continue

            ### User get's the available commands
            if user_action == 0:
                for delay, line in welcome[2::]:
                    print(line)
                continue

            ### User reads the current list
            if user_action == 2:
                j_data = jsonOpen(file_name)

                for k, v in j_data.items():
                    print(f"{k} - {v}")
                continue

            ### User will input a task
            if user_action == 1:
                j_data = jsonOpen(file_name)

                user_task = input("What To Do do you want to include ? ")
                last_i_plus_one = str(len(j_data))

                j_data[last_i_plus_one] = user_task

                jsonWrite(file_name, j_data)
            
            ### User will delete as task
            if user_action == 3:
                j_data = jsonOpen(file_name)
            
                t.sleep(0.7)
                print("\nGive me an item number to remove:\n")

                for k, v in j_data.items():
                    t.sleep(0.2)
                    print(f"{k} - {v}")
                
                key_delete = input("\nWhat number do you want to delete ? ")
                
                ### Error handling for non-existent key values.
                if key_delete not in j_data:
                    print(f"***ERROR*** Your input {key_delete} does not exist. Nothing deleted.")
                    continue

                j_data.pop(key_delete, None)
                
                temp_j_data = {}
                for k, v in enumerate(j_data.values(), start=0):
                    new_key = str(k)
                    temp_j_data[new_key] = v
                
                j_data = temp_j_data

                t.sleep(1)
                print("Deleted.")

                jsonWrite(file_name, j_data)

            ### User will exit, and app will 1) Create .txt, 2) Delete .json
            if user_action == 4:
                j_data = jsonOpen(file_name)

                # Create end-user text file for post-mortem use.
                file_name_txt = file_name.replace(".json", ".txt")
                with open(file_name_txt, 'w') as file:
                    for k, v in j_data.items():
                        file.write(f"{k} - {v}\n")
                
                # Remove .json to avoid making "garbage" on Users path
                os.remove(file_name)

                print("\nGoodbye !\n")
                break

ToDo.run()