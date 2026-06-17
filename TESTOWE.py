# Zad ---- Choinki z progresją i spacjami
print("\n Zad ---- Choinki z progresją i spacjami \n ")

     #
    ##
   ###
  ####
 #####

N = 5

for i in range(N):  # wiersze
    for j in range(N - 1 - i):
        print(" ", end="")
    for j in range(i + 1):  # kolumny
        print("#", end="")
    print()