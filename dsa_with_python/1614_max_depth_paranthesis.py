'''
Given a valid parentheses string s, return the nesting depth of s. The nesting depth is the maximum number of nested parentheses.

 

Example 1:

Input: s = "(1+(2*3)+((8)/4))+1"

Output: 3

Explanation:

Digit 8 is inside of 3 nested parentheses in the string.

Example 2:

Input: s = "(1)+((2))+(((3)))"

Output: 3

Explanation:

Digit 3 is inside of 3 nested parentheses in the string.
'''

class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        if not s:
            return 0
        depth=0
        max_depth=0
        
        for a in s:
            if a=='(':
                depth+=1
                if depth>max_depth:
                    max_depth=depth
            elif a==')':
                depth-=1
            else:
                continue
        return max_depth
        
