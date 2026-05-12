def anagram(s,t):
    freq_count_s = {}
  
    for count in s:
        if count in freq_count_s:
            freq_count_s[count] += 1
        else:
            freq_count_s[count] = 1
    freq_count_t = {}
    for char in t:
        if char in freq_count_t:
            freq_count_t[char] += 1
        else:
            freq_count_t[char] = 1
    return freq_count_s == freq_count_t
   
    

print(anagram("silent", "listen"))  # Output: True
print(anagram("aabb", "abcc")) 