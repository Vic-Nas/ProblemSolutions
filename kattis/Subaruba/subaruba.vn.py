# Subaruba
# https://open.kattis.com/problems/subaruba
# Strings
# 09/10/2026

# From the test cases, u can guess how to make
# a readable version of the problem


VOWELS = 'aeiouy'

def clean(sentence, mode):
    # Ignore case
    sentence = list(sentence.lower())
    if mode == 'D':
        for i in range(len(sentence)):
            if sentence[i] in VOWELS:
                sentence[i] = 'ub' + sentence[i]
        return ''.join(sentence)
    else:
        i = 0
        while i<len(sentence)-1:
            if sentence[i]+sentence[i+1]=='ub':
                if i+2<len(sentence) and sentence[i+2] in VOWELS:
                    sentence[i] = ''
                    sentence[i+1] = ''
                    # We need to skip the vowel
                    # We're done with it
                    i += 2
            i += 1
        return ''.join(sentence)
            
    
MODE = input()
for _ in range(int(input())):
    print(
        clean(input(), MODE)
    )
