#!/usr/bin/env python3
"""Run-length encoding — zero deps."""
def rle_encode(s):
    if not s: return ""
    result=[]; count=1
    for i in range(1,len(s)):
        if s[i]==s[i-1]: count+=1
        else: result.append(f"{count}{s[i-1]}"); count=1
    result.append(f"{count}{s[-1]}")
    return ''.join(result)

def rle_decode(s):
    result=[]; i=0
    while i<len(s):
        n=''; 
        while i<len(s) and s[i].isdigit(): n+=s[i]; i+=1
        if i<len(s): result.append(s[i]*int(n)); i+=1
    return ''.join(result)

def test():
    assert rle_encode("AAABBBCCCD")=="3A3B3C1D"
    assert rle_decode("3A3B3C1D")=="AAABBBCCCD"
    assert rle_decode(rle_encode("WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWB"))=="WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWB"
    print("All tests passed!")
if __name__=="__main__": test()
