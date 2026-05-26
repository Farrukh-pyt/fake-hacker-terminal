import random
import time

messages = [
    "Accessing secure server...",
    "Bypassing firewall...",
    "Decrypting passwords...",
    "Downloading secret files...",
    "Injecting code...",
    "Access granted.",
    "Tracking IP address...",
    "System compromised."
]

print("=== FAKE HACKER TERMINAL ===")

while True:
    print("\n1. Start Hack")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nStarting...\n")

        for i in range(8):
            print(random.choice(messages))
            time.sleep(1)

        print("\nHack completed successfully 😎")

    elif choice == "2":
        print("Closing terminal...")
        break

    else:
        print("Invalid option")
