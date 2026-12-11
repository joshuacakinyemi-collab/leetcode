class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        from collections import Counter
        # return the node that is the most conneted
        count = Counter()
        # figure out how many number are link together
        for edge in edges:
            count.update(edge)
            
        return count.most_common(1)[0][0]
            
        