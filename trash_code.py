import time

# Sample text
test_text = "Python is a powerful programming language used for web development, data analysis, and more."

print("***** Typing Speed Test *****")
print("Type the following sentence as fast and accurately as you can:\n")
print(test_text)
input("Press Enter when you're ready to start...")

# Start timer
start_time = time.time()

# User input
typed_text = input("\nStart typing here:\n")

# End timer
end_time = time.time()

# Calculate time taken
time_taken = end_time - start_time  # in seconds
time_taken_minutes = time_taken / 60

# Calculate WPM
word_count = len(typed_text.split())
wpm = word_count / time_taken_minutes

# Calculate accuracy
original_words = test_text.split()
typed_words = typed_text.split()

correct_words = 0
for i in range(min(len(original_words), len(typed_words))):
    if original_words[i] == typed_words[i]:
        correct_words += 1

accuracy = (correct_words / len(original_words)) * 100

# Output results
print(f"\nTime taken: {round(time_taken, 2)} seconds")
print(f"Words per minute (WPM): {round(wpm, 2)}")
print(f"Accuracy: {round(accuracy, 2)}%")
