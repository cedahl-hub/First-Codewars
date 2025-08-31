# Solution: Even or Odd
def even_or_odd(number):
   if number % 2 == 0:
      return "Even"
   else:
      return "Odd"

# Solution:Number to String
def number_to_string(num):
    return str(num)

# Solution: Number of Vowels in String
def get_count(sentence):
   vowels = 'aeiou'
   count = 0
   for char in sentence:
       if char in vowels:
           count += 1
   return count