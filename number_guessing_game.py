import matplotlib.pyplot as plt

all_attempts = []

while True:
    print("Think of a number between 1 and 100")

    low = 1
    high = 100
    attempts = 0

    while True:
       guess = (low + high) // 2
       attempts += 1

       print(f"My guess is:{guess}")

       feedback = input("Enter 'low','high', or 'correct':")

       if feedback == "low":
         low = guess + 1
       elif feedback == "high":
          high = guess - 1
       elif feedback == "correct":
          print("Yay! I guesses it")
          print("Attempts:", attempts)
       
          all_attempts.append(attempts)
          break
       else:
          print("Invalid input!")

    again = input("Play again? (yes/no):")
    if again != "yes":
       break


print("/nGame Data:", all_attempts)

avg = sum(all_attempts) / len(all_attempts)
print("Average attempts:", avg)

print("Best game (min attempts):", min(all_attempts))


games = list(range(1, len(all_attempts) + 1))

plt.plot(games, all_attempts, marker='o')

plt.xlabel("Game Number")
plt.ylabel("Attempts")
plt.title("Performance Over Games")

plt.show()