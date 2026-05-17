# class TreeNode:
#     def __init__(self, val: int, left: 'TreeNode' = None, right: 'TreeNode' = None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import List

from max_depth_of_bt import TreeNode


class Solution:
    def level_order_sum(self, root: TreeNode) -> List[int]:
        if root is None:
            return []

        q = [root]
        ans: List[int] = []
        while q:
            # level by level traversal
            sum_per_level = 0
            curr_n = len(q)
            for _ in range(curr_n):
                node = q.pop(0)
                sum_per_level += node.val

                if node.left is not None:
                    q.append(node.left)

                if node.right is not None:
                    q.append(node.right)
            ans.append(sum_per_level)

        return ans


if __name__ == "__main__":
    # Example 1: full tree
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root1 = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print("Example 1 ->", Solution().level_order_sum(root1))  # expected [1, 5, 9]

    # Example 2: single node
    root2 = TreeNode(10)
    print("Example 2 ->", Solution().level_order_sum(root2))  # expected [10]

    # Example 3: empty tree
    print("Example 3 ->", Solution().level_order_sum(None))  # expected []


