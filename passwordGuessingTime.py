userPassword = input("Enter a password: ")
worstCasePasswordLength = 0

for character in userPassword:
    if character in "abcdefghijklmnopqrstuvwxyz":
        worstCasePasswordLength = worstCasePasswordLength + 26
        break

for character in userPassword:
    if character in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        worstCasePasswordLength = worstCasePasswordLength + 26
        break

for character in userPassword:
    if character in "0123456789":
        worstCasePasswordLength = worstCasePasswordLength + 10
        break

for character in userPassword:
    if character in "!#$%&'()*+,-./:;<=>?@[\\]^_`{|}~":
        worstCasePasswordLength = worstCasePasswordLength + 32
        break
        
passwordLength = len(userPassword)
totalCombinations = worstCasePasswordLength ** passwordLength

guessRate = 1000000000
secondsTaken = totalCombinations / guessRate

def guessTime(secondsTaken):
    minutes = secondsTaken / 60
    hours = minutes / 60
    days = hours / 24
    months = days / 30
    years = days / 365 
        
    if secondsTaken <= 0.001:
        return "a few milliseconds"
    elif secondsTaken < 60:
        return str(int(secondsTaken)) + " seconds"
    elif minutes < 60:
        return str(int(minutes)) + " minutes"
    elif hours < 24:
        return str(int(hours)) + " hours"      
    elif days < 30:
        return str(int(days)) + " days"      
    elif months < 12:
        return str(int(months)) + " months"      
    elif months > 12:
        return str(int(years)) + " years"

print("Estimated time to guess this password: " + guessTime(secondsTaken))
        
