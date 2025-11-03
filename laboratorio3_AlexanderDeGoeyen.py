"""
by: Alexander de Goeyen

Modulo I - CENFOTEC: Fundamentos de Python
    - Laboratorio III

Se tiene que:
    1) Desarrolle un algoritmo que pida al usuario sus 3 películas favoritas en orden, almacene cada una de ellas en una lista,
    imprima en pantalla la película “más” favorita y la película “menos” favorita.
    2) Cree una nueva función, utilizando el algoritmo anterior para que ahora pida 5 películas en lugar de 3.
    3) Dada una lista de palabras, devolver una lista con el total de letras que tiene cada palabra. Es necesario que el usuario
    le indique la cantidad de palabras que van a ser evaluadas.
            3. Ejemplo: ['Bryan', 'Olga', 'Fabian', 'Cindy'] -> [5, 4, 6, 5]
"""
### For UX
import time
import random
### For most accurate-straighforward word count w/o "spaces"... regular expressions !
import re

### Introduction for the algorithm's purpose.
print("""
Hi ! I will record any number of fav' movies you desire !
""")
time.sleep(0.7)

### Asking the User for a customized amount of inputs, in order to comply with 1 & 2 in a UX-oriented way.
num_movies = 0
while True:
    try:
        num_movies = int(input("\nHow many movies do you want to record ? "))
        break
    except ValueError:
        print("\n ****** ERROR: Your input was not a whole number. Try again. ******")

### Asking our User to provide the n-defined fav movies.
time.sleep(0.7)
print(f"""
Understood ! Now, from most to least fav', what are their names ?
""")

time.sleep(0.7)
movie_list = []

for names in range(0 , num_movies):
    while len(movie_list) < num_movies:
        movie_list.append(input(f"Movie ranking #{len(movie_list) + 1}: "))

### As per 1), providing the User with the most and least favorite movie.
time.sleep(1)
print(f"\nGreat ! Your most and least fav' are:\n")

time.sleep(random.uniform(1, 1.5))
print("........ drumroll........\n")
time.sleep(random.uniform(0.5, 1.5))
print(f"Your fav' movie is: {movie_list[0]} !")
time.sleep(random.uniform(0.5, 1.5))
print("\nAnd your least fav' one is :' )....")
time.sleep(random.uniform(0.5, 1.5))
print(f"{movie_list[len(movie_list)-1]} !")

### Jumping into "letter counting" (3): It will let the user choose N numbers of movies, to count their title letters (excluding spaces !)

#### UX for fun:
print("\n.")
time.sleep(0.5)
print("..")
time.sleep(0.5)
print("...\n")
time.sleep(0.5)
print("         BONUS FEATURE !!!!\n")
time.sleep(0.8)

print(f"""
As a light "trivia": I will tell you the count of letters of your {len(movie_list)} recorded favs !\n
""")

### Ask the User how many of them they want a letter-count from.
time.sleep(1.4)
movies_toCount = input(f"From your {len(movie_list)} titles, how many should I letter count for ? ")

for i, count_letters in enumerate(movie_list[0:int(movies_toCount)], start = 0):
    time.sleep(0.8)
                                                                    # The first version had "len(movie_list[i].replace(" ", "")"
                                                                    # But does not work for n-unlimited user-inputted spaces.
    print(f"For your #{i +1} movie '{movie_list[i]}' the letter count is: {len(re.sub(r"\s+", "", movie_list[i]))}")