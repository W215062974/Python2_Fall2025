# Review for python chapters 3-5
# get user input for average and calculate the grade
average = float(input("Enter the average:"))
if average >= 90:
    letter_grade = 'A'
elif average >= 80:
    letter_grade = 'B'
elif average >= 70:
    letter_grade = 'C' 
elif average >= 60:
    letter_grade = 'D'
else:
    letter_grade = 'F'
print(f'Your final grade is {letter_grade}')
# match case 5
login_status = 5
match login_status: 
    case 1: print('Invalid username')
    case 2: print('Invalid password')
    case 3: print('Sucessfully login')
    case _: print('Invalid input')
# another way to  write match case
login_status = 10
match login_status:
    case 1 | 2 : print('Invalid user name/password')
    case login_status if login_status !=3: print('Invalid input')
    case 3: print('Sucessfully login')
# random umber/character
import random
num1 = random.randint(1,10)
num2 = random.randrange(1,11)
print(f'Randomly generated numbers: {num1} {num2}')

ch = chr(random.randint(ord('a'),ord('z')))
print(f'The random character is {ch}')

# check vowel
ch = input('Enter a character: ')
if ch.upper() in 'AEIOU':
    print(f'{ch} is vowel')
# count vowel
word = input('Enter a word:')
count = 0
for ch in word.strip():
    if ch.upper() in 'AEIOU':
        count += 1
print(f'here are {count} vowels in  {word}')
# loops
#sentinel value controlled loop
SENTINEL = -99
total = 0
count = 0 
num = float(input('Enter a grade (or -99 to end): '))
while num != SENTINEL:
    if num >= 0 and num <=100:
        total += num
        count += 1
    else:
        print('Invalid grade, enter again')
    num = float(input('Enter a grade (or -99 to end):')) 
    if count >0:
         average = total / count
         print(f'The average is {average:.2f}')

# flag controlled loop
matched = False
magic_number = random.randint(1,10)
while not matched:
    guess_number = int(input('Enter a number between 1-10:'))
    if guess_number == magic_number:
        print('Congrats, you got it right')
    elif guess_number < magic_number:
        print('Your number is too low')
    else:
        print('Your number is too high')
    if not matched:
        print('You did not get it')


