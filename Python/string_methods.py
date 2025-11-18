s='abcdef'
print (s[0])      # 'a' first character
print (s[1:4])    # 'bcd' substring from index 1 to 3
print (s[0:5:2]) # 'ace' characters from index 0 to 4 with step 2
print (s.find('cd')) # 2 index of substring 'cd' 
print (s.replace('ab', 'xy')) # 'xycdef' replace 'ab' with 'xy'
print (s.count('a')) # 1 count occurrences of 'a'

#methods of string
print (s[::-1])   # 'fedcba' reversed string
print (s.upper()) # 'ABCDEF' convert to uppercase   
print (s.lower()) # 'abcdef' convert to lowercase   
print (s.replace('ab', 'xy')) # 'xycdef' replace 'ab' with 'xy'
print (s.split('c')) # ['ab', 'def'] split string at 'c
print (s.strip('a')) # 'bcdef' remove leading 'a'
print (s.startswith('ab')) # True check if string starts with 'ab'
print (s.endswith('ef')) # True check if string ends with 'ef'
print (s.isalpha()) # True check if all characters are alphabetic
print (s.isdigit()) # False check if all characters are digits
print (s.join(['x', 'y', 'z'])) # 'xabcdefyabcdefz' join list with string as separator
print (len(s)) # 6 length of the string
print(s.center(10, '-')) # '--abcdef--' center string with padding
print(s.ljust(10, '*'))  # 'abcdef****' left-justify string with padding
print(s.rjust(10, '+'))  # '++++++abcdef' right-justify string with padding     
print(s.capitalize()) # 'Abcdef' capitalize first character
print(s.title()) # 'Abcdef' title case
print(s.swapcase()) # 'ABCDEF' swap case of characters  
print(s.partition('cd')) # ('ab', 'cd', 'ef') partition string at 'cd'
print(s.zfill(10)) # '0000abcdef' pad string with zeros to length 10        
print(s.encode()) # b'abcdef' encode string to bytes
print(s.expandtabs(4)) # 'abcdef' expand tabs to spaces (no tabs here
print(s.translate(str.maketrans('abc', '123'))) # '123def' translate characters using mapping
print(s.rfind('d')) # 3 index of last occurrence of 'd'
print(s.rsplit('c')) # ['ab', 'def'] split string at 'c from the right      
print(s.partition('x')) # ('abcdef', '', '') partition string at 'x' (not found)
print(s.removeprefix('ab')) # 'cdef' remove prefix 'ab'
print(s.removesuffix('ef')) # 'abcd' remove suffix 'ef' 
print(s.islower()) # True check if all characters are lowercase
print(s.isupper()) # False check if all characters are uppercase
print(s.istitle()) # False check if string is title case    
print(s.isprintable()) # True check if all characters are printable
print(s.endswith('de', 0, 5)) # True check if substring ends with
print(s.startswith('bc', 1, 4)) # True check if substring starts with
print(s.count('d', 0, 5)) # 1 count occurrences of 'd' in substring
print(s.index('cd')) # 2 index of substring 'cd' (raises error if not found)
print(s.rindex('d')) # 3 index of last occurrence of 'd' (raises error if not found)
print(s.splitlines()) # ['abcdef'] split string at line breaks (no line breaks here )
print(s.isascii()) # True check if all characters are ASCII characters          
print(s.removeprefix('xy')) # 'abcdef' remove prefix 'xy' (not found)
print(s.removesuffix('xy')) # 'abcdef' remove suffix 'xy' (not found)
print(s.translate(str.maketrans('', '', 'ae'))) # 'bcdf' remove characters 'a' and 'e' using translation    
print(s.count('a', 1, 5)) # 0 count occurrences of 'a' in substring from index 1 to 4
print(s.index('ef')) # 4 index of substring 'ef'
print(s.rindex('e')) # 4 index of last occurrence of 'e'
print(s.splitlines(keepends=True)) # ['abcdef'] split string at line breaks with line breaks kept (no line breaks here )
print(s.isidentifier()) # True check if string is a valid identifier