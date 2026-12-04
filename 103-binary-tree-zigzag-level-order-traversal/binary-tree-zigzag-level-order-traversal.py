# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        # start from top and go down from left to right
            if not root:
                return []
        
            res = []
        # queue is used to process nodes level by level (standard BFS)
            queue = deque([root])
        # Boolean flag to alternate traversal direction for each level
            left_to_right = True  
        
            while queue:
            # level deque allows O(1) insertion at both ends to easily reverse order
                level = deque()
            # Capture the exact number of nodes at the current level
                size = len(queue)  
            
            # Process all nodes belonging to the current level
                for _ in range(size):
                    curr = queue.popleft()
                
                # Check the flag to decide insertion direction for the current level
                    if left_to_right:
                        level.append(curr.val)      # Normal order: insert at the tail
                    else:
                        level.appendleft(curr.val)  # Reversed order: insert at the head
                
                # Always enqueue child nodes in standard left-to-right order for the next level
                    if curr.left:
                        queue.append(curr.left)
                    if curr.right:
                        queue.append(curr.right)
            
            # Convert the deque to a standard list and append to the final results
                res.append(list(level))
            # Toggle the direction flag for the next level
                left_to_right = not left_to_right  
            
            return res

            



        