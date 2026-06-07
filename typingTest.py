import time
def typing_test():
    paragraph = ("""hi i am samruddhi kate from fybsc cs.""").lower()
    print("---Typing Speed tester--")
    print(f"Type this: {paragraph}")
    input("Press Enter if you are ready....")
    start_time = time.time()
    user_input = input("Start typing: ")
    end_time = time.time()
    total_time = end_time - start_time
    orignal_words = paragraph.split()
    user_words = user_input.split()
    correct_count = 0
    for i in range(min(len(orignal_words),len(user_words))):
        if orignal_words[i] == user_words[i]:
            correct_count += 1
        accuracy = (correct_count / len(orignal_words)) * 100
        minutes = total_time / 60
        WPM = len(user_word) / minutes
        if minutes > 0:
            WPM = len(user_words) / minutes
        else:
            WPM = 0
        print("\n" + "="*20)
        print(f"your taken: {total_time:.2f} second")
        printf(f"Your speed: {WPM:.2f} WPM")
        print(f"Accuracy:{accuracy:.2f}%")
        print("="*20)
if __name__ == "__main__":
    typing_test()
                 
            
