# PasswordStrengthChecker
This project allows a user to input text and provides an estimate as to how long it would take to guess the password using brute force techniques.

<img width="541" height="37" alt="image" src="https://github.com/user-attachments/assets/3bb989ce-6e73-4920-8f4f-dabc6257be34" />

It sums together scores attributed to each character in the password. Each character is given a score depending on its complexity. The scores are:

Lower Case Letter - 26 (1/26 chance of guessing)

Upper Case Letter - 26 (1/26 chance of guessing

Number - 10 (1/10 chance of guessing)

Special Character - 32 (32 special characters provided for a 1/32 chance of guessing)

This is divded by a flat figure, 100,000,000, as an average number of combinations that could be brute forced per second. So the password 12345, would score 130 / 100000000 = 0.0000013 seconds. 

A conditional statement checks if the calculation reaches certain timings such as:

A few milliseconds

x seconds

x minutes

x hours

x days

x months

x years
