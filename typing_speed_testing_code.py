import time

class TypingSpeedTest:
    def __init__(self, test_text):# it will take the input from the test_text
        self.test_text = test_text
        self.typed_text = ""
        self.start_time = 0
        self.end_time = 0
        self.correct_words = 0

    def start_text(self):
        print("Typing Speed Test")
        print("Type the given sentence as fast and accurately as possible to get your results.\n")
        print(self.test_text)#it prints the text 

        input("When you are ready to take the test please press the Enter button...")# it just create a stop sign to the code to understand what is happening in the code

        self.start_time = time.time()  # Starts the time and stores
        self.typed_text = input("\nType the sentence here:\n")# it holds the content that we have typed
        self.end_time = time.time()    # Ends the time and stores

        time_taken = self.end_time - self.start_time # it tells the time that test has done
        time_minutes = time_taken / 60 #itconverts into minuties

        typed_words = self.typed_text.strip().split() # it removes the unwanted spaces and delete them in user typed input
        original_words = self.test_text.strip().split() # it removes the unwanted spaces and delete them in the pre defied input

        word_count = len(typed_words) #counts the length of input words
        wpm = word_count / time_minutes # it calculates gross of words

        for i in range(min(len(original_words), len(typed_words))): #it loops and calculate it each position with each
            if original_words[i].lower() == typed_words[i].lower(): #it checks if the typed ine and pre defined one is correct or not
                self.correct_words += 1 #if it correct it will add 1 to the correct_words

        accuracy = (self.correct_words / len(original_words)) * 100 # it will tell the percentage of the accuracy that you have typed

        # it prints the output
        print(f"Time taken to type the message: {time_taken:.2f} seconds")
        print("Words per minute:", round(wpm, 2))
        print("Accuracy:", round(accuracy, 2), "%")

test_text = "Python is one of the most simple and easy languages to learn, with most of them using built-in functions."
typing = TypingSpeedTest(test_text)
typing.start_text()
