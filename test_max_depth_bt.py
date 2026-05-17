from max_depth_of_bt import TreeNode, Solution

def print_tree(root, level=0, prefix="Root: "):
    """Pretty print the tree structure"""
    if root is not None:
        print(" " * (level * 4) + prefix + str(root.val))
        if root.left is not None or root.right is not None:
            if root.left:
                print_tree(root.left, level + 1, "L--- ")
            else:
                print(" " * ((level + 1) * 4) + "L--- None")
            if root.right:
                print_tree(root.right, level + 1, "R--- ")
            else:
                print(" " * ((level + 1) * 4) + "R--- None")

def test_case_1():
    """Single node tree"""
    print("\n" + "="*50)
    print("Test Case 1: Single Node Tree")
    print("="*50)
    root = TreeNode(1)
    print_tree(root)
    result = Solution().maxDepth(root)
    print(f"Maximum Depth: {result}")
    assert result == 1, f"Expected 1, got {result}"
    print("✓ PASSED")

def test_case_2():
    """Balanced tree with depth 3"""
    print("\n" + "="*50)
    print("Test Case 2: Balanced Tree")
    print("="*50)
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    
    print_tree(root)
    result = Solution().maxDepth(root)
    print(f"Maximum Depth: {result}")
    assert result == 3, f"Expected 3, got {result}"
    print("✓ PASSED")

def test_case_3():
    """Skewed tree (all left) with depth 4"""
    print("\n" + "="*50)
    print("Test Case 3: Skewed Tree (Left)")
    print("="*50)
    #    1
    #    |
    #    2
    #    |
    #    3
    #    |
    #    4
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    root.left.left.left = TreeNode(4)
    
    print_tree(root)
    result = Solution().maxDepth(root)
    print(f"Maximum Depth: {result}")
    assert result == 4, f"Expected 4, got {result}"
    print("✓ PASSED")

def test_case_4():
    """Complex unbalanced tree"""
    print("\n" + "="*50)
    print("Test Case 4: Complex Unbalanced Tree")
    print("="*50)
    #          1
    #        /   \
    #       2     3
    #      /       \
    #     4         5
    #    /           \
    #   6             7
    #  /
    # 8
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.right.right = TreeNode(5)
    root.left.left.left = TreeNode(6)
    root.right.right.right = TreeNode(7)
    root.left.left.left.left = TreeNode(8)
    
    print_tree(root)
    result = Solution().maxDepth(root)
    print(f"Maximum Depth: {result}")
    assert result == 5, f"Expected 5, got {result}"
    print("✓ PASSED")

def test_case_5():
    """Empty tree"""
    print("\n" + "="*50)
    print("Test Case 5: Empty Tree")
    print("="*50)
    root = None
    print("Tree: None")
    result = Solution().maxDepth(root)
    print(f"Maximum Depth: {result}")
    assert result == 0, f"Expected 0, got {result}"
    print("✓ PASSED")

def test_case_6():
    """Right-skewed tree"""
    print("\n" + "="*50)
    print("Test Case 6: Skewed Tree (Right)")
    print("="*50)
    #    1
    #     \
    #      2
    #       \
    #        3
    #         \
    #          4
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.right = TreeNode(3)
    root.right.right.right = TreeNode(4)
    
    print_tree(root)
    result = Solution().maxDepth(root)
    print(f"Maximum Depth: {result}")
    assert result == 4, f"Expected 4, got {result}"
    print("✓ PASSED")

if __name__ == "__main__":
    print("\n" + "█"*50)
    print("█  Maximum Depth of Binary Tree - Test Suite  █")
    print("█"*50)
    
    test_case_1()
    test_case_2()
    test_case_3()
    test_case_4()
    test_case_5()
    test_case_6()
    
    print("\n" + "█"*50)
    print("█  All Tests Passed Successfully! ✓           █")
    print("█"*50 + "\n")
