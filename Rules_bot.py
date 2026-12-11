print("Hello! I am the college helper. Type bye to stop.")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!Have a nice day.")
        break

    elif "library" in question:
        print("Bot: The library is open 8:30 AM to 6:00 PM, Monday to Saturday.")

    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")

    elif "exam" in question:
        print("Bot: Check the exam timetable on the college notice board.")

    elif "attendance" in question:
        print("Bot: Minimum 75% attendance is required to write the exam.")

    elif "fees" in question:
        print("Bot: Pay your fees through the college office.")

    elif "placement" in question:
        print("Bot: Contact the placement cell for job opportunities.")

    elif "canteen" in question:
        print("Bot: The canteen is open from 9:00 AM to 4:00 PM.")

    elif "sports" in question:
        print("Bot: Contact the physical education department.")

    elif "principal" in question:
        print("Bot: Visit the principal office during working hours.")

    elif "hello" in question or "hi" in question:
       print("Bot: Hello! How can I help you?")

    else:
        print("Bot: Sorry, I don't understand. Please ask another question.")
 