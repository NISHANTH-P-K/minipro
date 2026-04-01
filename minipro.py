spam_words = ("win", "free", "prize", "money", "external", "offer", "click", "urgent", "lottery")

spam_messages = []
non_spam_messages = []

def check_spam(msg):
    words = msg.lower().split()
    for word in words:
        if word in spam_words:
            return True
    return False

while True:
    print("\n----- SPAM MESSAGE DETECTOR -----")
    print("1. Enter Message")
    print("2. Display Spam and Non-Spam Messages")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        msg = input("Enter your message: ")
        if check_spam(msg):
            spam_messages.append(msg)
            print("Spam message detected and stored.")
        else:
            non_spam_messages.append(msg)
            print("Non-spam message stored.")
    elif choice == 2:
        print("\nSpam Messages:")
        if len(spam_messages) == 0:
            print("No spam messages.")
        else:
            for m in spam_messages:
                print("-", m)

        print("\nNon-Spam Messages:")
        if len(non_spam_messages) == 0:
            print("No non-spam messages.")
        else:
            for m in non_spam_messages:
                print("-", m)
    elif choice == 3:
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Please try again.")

# Spam-
    # Win free money now
    # Congratulations you won a lottery prize
    # Click this link to claim your free offer

# Non_Spam-
    # Let's meet tomorrow for project discussion
    # Please send the assignment file
    # The meeting is scheduled at 4 PM
