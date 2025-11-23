def get_name_and_title():
    """Asks for the user's name, title, and favorite pronoun."""
    print("--- Your Identity ---")
    
    # Get Name Parts
    first = input("What is your first name? ").strip()
    middle = input("What is your middle name (if you have one)? ").strip()
    last = input("What is your last name? ").strip()
    
    # Get Title (like a nickname for grown-ups)
    title = input("What title do you like (like Mr., Ms., or Mx.)? ").strip()
    
    # Get Pronouns with Choices
    print("\nWhich pronouns do you like best?")
    print("1: She/Her")
    print("2: He/Him")
    print("3: They/Them")
    print("4: Other / Tell me")

    while True:
        choice = input("Type the number (1,2,3, or 4): ").strip()

        if choice == '1':
            pronoun = "She/Her"
            break
        elif choice == '2':
            pronoun = "He/Him"
            break
        elif choice == '3':
            pronoun = "They/Them"
            break
        elif choice == '4':
            other = input("What pronouns should I use? ").strip()
            pronoun = other if other else "prefer not to say"
            break
        else:
            print("Oops! Please choose a number from 1 to 4.")

    print(f"\nAwesome! You are {title} {first} {last} and you like {pronoun}.")
    return {'first': first, 'middle': middle, 'last': last, 'title': title, 'pronoun': pronoun}



def get_contact_info():
    """Asks for phone numbers."""
    print("\n--- How to Call You ---")
    
    #Primary Phone
    home_phone = input("What is your best phone number? (Ex: 555-1234) ").strip()

    #Cell Phone
    cell_phone = input("What is your cell phone number (if you have one)? ").strip()

    #School/Work Phone
    work_phone = input("What is your school or work phone number (if needed)? ").strip()

    print(f"\nGot it! Primary phone is {home_phone}.")
    return {'home_phone': home_phone, 'cell_phone': cell_phone, 'work_phone': work_phone}



def get_mailing_address():
    """Asks for an address and prints it out nicely."""
    print("\n--- Where You Live ---")

    house_num = input("What is your house number? ").strip()
    street_name = input("What is the street name? ").strip()
    city = input("What city do you live in? ").strip()
    state = input("What state or province are you in? ").strip()
    zip_code = input("What is your ZIP code? ").strip()

    # FIXED string formatting
    full_address = (
        f"{house_num} {street_name}\n"
        f"{city}, {state} {zip_code}"
    )

    print("\n--- Your Address Label ---")
    print(full_address)

    return {'address': full_address}



def get_favorite_activity():
    """Asks for a favorite activity from a list."""
    print("\n--- Your Favorite Fun ---")

    options = {
        '1': 'Playing outside or sports',
        '2': 'Reading or drawing',
        '3': 'Playing video games',
        '4': 'Cooking or helping in the kitchen'
    }

    print("Which activity sounds the most fun?")
    for key, value in options.items():
        print(f"{key}: {value}")

    while True:
        choice = input("Type the number for your favorite (1-4): ").strip()

        if choice in options:
            favorite_activity = options[choice]
            break
        else:
            print("That's not a choice! Try a number from 1 to 4.")

    print(f"\nThat's cool! You love {favorite_activity}!")
    return {'favorite_activity': favorite_activity}



def get_family_status():
    """Asks for family status."""
    print("\n--- Family Info ---")
    family_status = input("What is your parents'/guardians' relationship status (e.g., married, single, divorced)? ").strip()
    print(f"\nFamily status recorded: {family_status}")
    return {'family_status': family_status}



def get_favorite_movie():
    """Lets the user pick a movie from a short list."""
    print("\n--- Movie Night! ---")

    movie_list = [
        "Inside Out 2 (2024)",
        "The Little Mermaid (2023)",
        "Puss in Boots: The Last Wish (2022)",
        "Encanto (2021)",
        "Soul (2020)"
    ]

    movie_options = {}
    for i, movie in enumerate(movie_list, 1):
        print(f"{i}: {movie}")
        movie_options[str(i)] = movie

    while True:
        choice = input(f"Type the number for the movie you choose (1-{len(movie_list)}): ").strip()

        if choice in movie_options:
            selected_movie = movie_options[choice]
            break
        else:
            print(f"I don't see that number! Try a number from 1 to {len(movie_list)}.")

    print(f"\nExcellent choice! We are watching {selected_movie}!")
    return {'selected_movie': selected_movie}


  #NEW FUNCTION #1 - Date of Birth
def get_date_of_birth():
    """Collects user's date of birth safely."""
    print("\n--- Date of Birth ---")

    month = input("Birth month (MM): ").strip()
    day = input("Birth day (DD): ").strip()
    year = input("Birth year (YYYY): ").strip()

    if not (month.isdigit() and day.isdigit() and year.isdigit()):
        dob = "00/00/0000"
    else:
        dob = f"{month.zfill(2)}/{day.zfill(2)}/{year}"

    return {'dob': dob}



 #NEW FUNCTION #2 - Eye + Hair Color
def get_eye_and_hair_color():
    """Collects user appearance details."""
    print("\n--- Appearance ---")

    eye = input("Eye color: ").strip()
    hair = input("Hair color: ").strip()
    natural = input("Is that your natural hair color? (yes/no): ").strip().lower()

    if natural not in ['yes', 'no']:
        natural = "unknown"

    appearance = f"Eyes: {eye}, Hair: {hair} ({natural})"
    return {'appearance': appearance}



def user_introduction_inquiry_k12():
    """Main function that runs all the questions."""
    print("\n========================================================")
    print(" Time for the 'Get to Know You' Quiz! ")
    print("========================================================\n")

    # Run all the question functions!
    personal_data = get_name_and_title()
    phone_data = get_contact_info()
    address_data = get_mailing_address()
    activity_data = get_favorite_activity()
    family_data = get_family_status()
    movie_data = get_favorite_movie()
    dob_data = get_date_of_birth()        # NEW
    appearance_data = get_eye_and_hair_color()  # NEW

    # Merge everything
    profile = {
        **personal_data, **phone_data, **address_data,
        **activity_data, **family_data, **movie_data,
        **dob_data, **appearance_data
    }

    #Combine the data to print a fun summary at the end
    print("\n=========================================")
    print(" Summary: All About You! ")
    print("=========================================")
    print(f"Hello, {profile['title']} {profile['first']} {profile['last']}!")
    print(f"Pronouns: {profile['pronoun']}")
    print(f"Address: {profile['address'].replace('\n', ', ')}")
    print(f"Best Activity: {profile['favorite_activity']}")
    print(f"Movie Pick: {profile['selected_movie']}")
    print(f"Date of Birth: {profile['dob']}")
    print(f"Appearance: {profile['appearance']}")
    print("=========================================")


# Call the main function
user_introduction_inquiry_k12()
