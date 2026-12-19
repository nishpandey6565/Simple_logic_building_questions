# Two strings are anagrams if they contain the same characters with the same frequency.
s1 = "listen"
s2 = "silent"
if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")