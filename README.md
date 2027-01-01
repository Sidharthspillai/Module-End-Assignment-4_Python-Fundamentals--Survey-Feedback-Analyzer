# Python Assignment 4 – Survey Feedback Analyzer

## Problem Description

The objective was to develop a Survey Feedback Analyzer using Python to collect, clean, process, and analyze textual feedback and ratings. The project focuses on implementing dictionaries, lists, loops, conditional statements, string manipulation, user-defined functions, sets, and sorting techniques to extract meaningful insights from survey responses.

The program allows users to add new feedback entries, clean existing feedback, calculate word frequencies across responses, determine the average rating, identify the longest feedback, retrieve unique words, and sort feedback entries based on ratings.

## Tools Used

- **Visual Studio Code (VS Code)**

## Python Operators and Methods Used

- **Dictionary ({})** – Stored serial numbers, names, feedback comments, and ratings in a dictionary of lists.
- **Lists ([])** – Stored multiple feedback entries and their corresponding details.
- **input()** – Accepted names, feedback comments, ratings, and the number of additional entries from the user.
- **print()** – Displayed the cleaned feedback, word counts, summary statistics, and sorted results.
- **int()** – Converted user input into integer values.
- **len()** – Calculated the total number of feedback entries and the number of words in each comment.
- **append()** – Added new feedback details to the existing lists.
- **Negative Indexing [-1]** – Retrieved the last serial number to generate the next serial number automatically.
- **Addition Operator (+)** – Incremented the serial number for each new feedback entry.
- **for Loop** – Iterated through feedback entries to perform data collection, cleaning, and analysis.
- **range()** – Generated a sequence of numbers to control loop iterations.
- **while Loop** – Repeated the rating input process until a valid rating was entered.
- **Conditional Statements (if, else)** – Validated user inputs and executed different operations based on specified conditions.
- **break** – Terminated the validation loop when a valid rating was entered.
- **Membership Operator (in)** – Checked whether a rating was valid or a specific word existed in a feedback entry.
- **lower()** – Converted feedback text into lowercase for consistent analysis.
- **replace()** – Removed punctuation marks by replacing them with spaces.
- **split()** – Separated feedback sentences into individual words.
- **join()** – Combined words with a single space to remove unnecessary whitespace.
- **def** – Defined a user-defined function for word count analysis.
- **count_word_in_feedbacks(word)** – Calculated the number of feedback entries containing a specified word, regardless of capitalization.
- **return** – Returned the calculated word count from the function.
- **Addition Assignment Operator (+=)** – Incremented the count whenever a specified word was found in a feedback entry.
- **sum()** – Calculated the total sum of all feedback ratings.
- **Division Operator (/)** – Calculated the average rating by dividing the total rating by the number of feedback entries.
- **round()** – Rounded the average rating to two decimal places.
- **max()** – Identified the longest feedback based on the number of words.
- **lambda** – Defined anonymous functions to identify the longest feedback and sort entries by rating.
- **set()** – Created a collection of unique words by eliminating duplicate values.
- **update()** – Added multiple words from feedback entries into the unique words set.
- **zip()** – Combined serial numbers, names, feedback comments, and ratings into individual records.
- **sorted()** – Arranged unique words in alphabetical order.
- **sorted(reverse=True)** – Sorted feedback entries by rating from highest to lowest.
