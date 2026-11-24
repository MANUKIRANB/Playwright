
def test_anagram():
    s1 ="listen"
    s2 = "silent"

    if sorted(s1) == sorted(s2):
        print("Anagram")
    else:
        print("Not ")

def test_longestword():
    sentence = "python is important in automation"
    words = sentence.split()
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    print(longest)

def test_reverse():
    s = "python"
    reverse =""
    for char in s:
        reverse = char + reverse
    print(reverse)

def test_dupicatechar():
    s = "programming"
    result = ""
    for char in s:
        if char not in result:
            result =result+char
    print(result)