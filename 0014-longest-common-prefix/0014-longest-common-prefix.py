class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
 
        # Compare every other string against the first one.
        first = strs[0]
 
        # Check one character position across all strings.
        for index in range(len(first)):
            for row in range(1, len(strs)):
                # A shorter string or a different letter ends the prefix.
                if (
                    index >= len(strs[row])
                    or strs[row][index] != first[index]
                ):
                    return first[:index]
 
        # Every character of the first string matched.
        return first