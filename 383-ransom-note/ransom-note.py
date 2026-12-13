class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        from collections import Counter 
        magCounter = Counter(magazine)
        ranCounter = Counter(ransomNote)
        for key,value in ranCounter.items():
            if magCounter[key] < value:
                return False
        return True
        