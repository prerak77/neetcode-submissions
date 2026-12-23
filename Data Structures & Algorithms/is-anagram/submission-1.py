class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_char_s = {}
        count_char_t = {}

        for char_s in s:
            if char_s in count_char_s:
                count_char_s[char_s] +=1
            else:
                count_char_s[char_s] =1

        for char_t in t:
            if char_t in count_char_t:
                count_char_t[char_t] +=1
            else:
                count_char_t[char_t] =1
        if count_char_s == count_char_t :
            return True
        else:
            return False


        