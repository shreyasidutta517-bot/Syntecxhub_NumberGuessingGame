import random

best_score = None   # store lowest attempts

while True:
    print("\n--- Number Guessing Game ---")
    
    # Difficulty levels
    print("Choose Difficulty:")
    print("1. Easy (1 to 10)")
    print("2. Medium (1 to 50)")
    print("3. Hard (1 to 100)")
    
    choice = input("Enter choice (1/2/3): ")
    
    if choice == '1':
        low, high = 1, 10
    elif choice == '2':
        low, high = 1, 50
    elif choice == '3':
        low, high = 1, 100
    else:
        print("Invalid choice! Defaulting to Easy.")
        low, high = 1, 10
    
    number = random.randint(low, high)
    attempts = 0
    
    print(f"\nGuess a number between {low} and {high}")
    
    # Game loop
    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1
        
        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"Correct! You guessed in {attempts} attempts.")
            
            # Best score update
            if best_score is None or attempts < best_score:
                best_score = attempts
                print("New Best Score!")
            
            print(f"Best Score: {best_score}")
            break
    
    # Replay option
    replay = input("\nDo you want to play again? (yes/no): ")
    if replay.lower() != 'yes':
        print("Thanks for playing!")
        break