# Python Assignment 4 - Survey Feedback Analyzer

# Step 1: Preloaded Feedback Data

feedback_data = {
    'S_No': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],

    'Name': ['Ravi', 'Meera', 'Sam', 'Anu', 'Raj',
             'Divya', 'Arjun', 'Kiran', 'Leela', 'Nisha'],

    'Feedback': [
        '  Very GOOD Service!!!',
        'poor support,   not happy   ',
        'GREAT experience! will come again.',
        'okay   okay...',
        '  not   BAD',
        'Excellent care, excellent staff!',
        'good food and good ambience!',
        'Poor response and poor handling of issue',
        'Satisfied. But could be better.',
        'Good support... quick service.'
    ],

    'Rating': [5, 2, 5, 3, 2, 5, 4, 1, 3, 4]
}

# Display total number of feedback entries
print("Total feedback entries:", len(feedback_data['Feedback']))

# Step 2: Add More Feedback

# Ask how many feedback entries to add
count = int(input("How many feedback entries do you want to add? "))

# Collect new feedback entries
for i in range(count):

    print("\nEnter feedback details", i + 1)

    # Accept name and feedback
    name = input("Enter your name: ")
    feedback = input("Enter your feedback: ")

    # Accept and validate rating
    while True:
        rating = input("Enter your rating (1-5): ")

        if rating in ["1", "2", "3", "4", "5"]:
            rating = int(rating)
            break
        else:
            print("Invalid rating. Please enter a number between 1 and 5.")

    # Automatically generate serial number
    serial_number = feedback_data['S_No'][-1] + 1

    # Append new details to the dictionary
    feedback_data['S_No'].append(serial_number)
    feedback_data['Name'].append(name)
    feedback_data['Feedback'].append(feedback)
    feedback_data['Rating'].append(rating)

# Display updated feedback count
print("\nUpdated total feedback entries:", len(feedback_data['Feedback']))

# Step 3: Text Cleaning

# Loop through all feedback entries
for i in range(len(feedback_data['Feedback'])):

    feedback = feedback_data['Feedback'][i]

    # Convert text to lowercase
    feedback = feedback.lower()

    # Remove punctuation
    for symbol in ['.', ',', '!', '?']:
        feedback = feedback.replace(symbol, ' ')

    # Remove extra spaces and leading and trailing spaces
    feedback = ' '.join(feedback.split())

    # Update the cleaned feedback
    feedback_data['Feedback'][i] = feedback

# Display cleaned feedback
print("\nCleaned Feedback:")

for feedback in feedback_data['Feedback']:
    print(feedback)


    # Step 4: Word Count Insights

# Function to count feedback entries containing a word
def count_word_in_feedbacks(word):

    count = 0
    word = word.lower()

    # Loop through all feedback entries
    for feedback in feedback_data['Feedback']:

        # Check whether the word exists in the feedback
        if word in feedback.split():
            count += 1

    return count

# Display word count insights
print("\nWord Count Insights:")

print("Feedbacks containing 'good':", count_word_in_feedbacks("good"))

print("Feedbacks containing 'poor':", count_word_in_feedbacks("poor"))

print("Feedbacks containing 'excellent':", count_word_in_feedbacks("excellent"))


# Step 5: Final Summary and Insights

# 1. Display the final cleaned feedback dictionary
print("\nFinal Cleaned Feedback Data:")
print(feedback_data)

# 2. Calculate the average rating
average_rating = sum(feedback_data['Rating']) / len(feedback_data['Rating'])

print("\nAverage Rating:", round(average_rating, 2))

# 3. Find the longest feedback based on word count
longest_feedback = max(feedback_data['Feedback'],
                       key=lambda feedback: len(feedback.split()))

print("\nLongest Feedback:", longest_feedback)
print("Word Count:", len(longest_feedback.split()))

# 4. Find all unique words
unique_words = set()

for feedback in feedback_data['Feedback']:
    words = feedback.split()
    unique_words.update(words)

# Display unique words in alphabetical order
print("\nUnique Words:")
print(sorted(unique_words))

print("\nTotal Unique Words:", len(unique_words))


# Optional Task: Sort feedback by rating (Highest to Lowest)

# Combine all feedback details using zip()
combined_data = zip(
    feedback_data['S_No'],
    feedback_data['Name'],
    feedback_data['Feedback'],
    feedback_data['Rating']
)

# Sort feedback based on rating
sorted_feedback = sorted(combined_data,
                         key=lambda x: x[3], reverse=True)

# Display sorted feedback
print("\nFeedback Sorted by Rating (Highest to Lowest):")

for entry in sorted_feedback:
    print(entry)