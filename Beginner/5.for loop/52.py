total_jumping_jacks = 100
completed = 0

while completed < total_jumping_jacks:
    completed += 10
    print("You completed", completed, "jumping jacks.")

    if completed == total_jumping_jacks:
        print("Congratulations! You completed the workout.")
        break

    tired = input("Are you tired? (yes/y or no/n): ").lower()

    if tired == "yes" or tired == "y":
        skip = input("Do you want to skip the remaining sets? (yes/y or no/n): ").lower()
        
        if skip == "yes" or skip == "y":
            print("You completed a total of", completed, "jumping jacks.")
            break
        else:
            remaining = total_jumping_jacks - completed
            print(remaining, "jumping jacks are remaining.")
