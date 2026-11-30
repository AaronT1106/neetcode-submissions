class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""

        for i in s:
            if i.isalnum(): #built in function that checks if its alphanumeric 
                newStr +=i.lower() #if it is alphanumeric it adds it into new Str and skips any spaces or punc.
        
        return newStr == newStr[::-1] #this is how you reverse the string this return statement runs after loop ends