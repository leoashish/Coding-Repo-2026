from reverse_ll import Solution, ListNode


def create_linked_list(values):
    """Helper function to create a linked list from a list of values"""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """Helper function to convert linked list to a list for easy assertion"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def print_linked_list(head, label=""):
    """Pretty print a linked list"""
    values = linked_list_to_list(head)
    print(f"{label}: {' -> '.join(map(str, values)) if values else 'None'}")


def test_case_1():
    """Test with single node"""
    print("\n" + "="*50)
    print("Test Case 1: Single Node")
    print("="*50)
    
    head = create_linked_list([5])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [5], f"Expected [5], got {result}"
    print("✓ PASSED")


def test_case_2():
    """Test with two nodes"""
    print("\n" + "="*50)
    print("Test Case 2: Two Nodes")
    print("="*50)
    
    head = create_linked_list([1, 2])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [2, 1], f"Expected [2, 1], got {result}"
    print("✓ PASSED")


def test_case_3():
    """Test with multiple nodes (odd length)"""
    print("\n" + "="*50)
    print("Test Case 3: Multiple Nodes (Odd Length)")
    print("="*50)
    
    head = create_linked_list([1, 2, 3, 4, 5])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [5, 4, 3, 2, 1], f"Expected [5, 4, 3, 2, 1], got {result}"
    print("✓ PASSED")


def test_case_4():
    """Test with multiple nodes (even length)"""
    print("\n" + "="*50)
    print("Test Case 4: Multiple Nodes (Even Length)")
    print("="*50)
    
    head = create_linked_list([10, 20, 30, 40])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [40, 30, 20, 10], f"Expected [40, 30, 20, 10], got {result}"
    print("✓ PASSED")


def test_case_5():
    """Test with negative numbers"""
    print("\n" + "="*50)
    print("Test Case 5: Negative Numbers")
    print("="*50)
    
    head = create_linked_list([-5, -3, 0, 2, 4])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [4, 2, 0, -3, -5], f"Expected [4, 2, 0, -3, -5], got {result}"
    print("✓ PASSED")


def test_case_6():
    """Test with duplicate values"""
    print("\n" + "="*50)
    print("Test Case 6: Duplicate Values")
    print("="*50)
    
    head = create_linked_list([1, 1, 2, 2, 3])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [3, 2, 2, 1, 1], f"Expected [3, 2, 2, 1, 1], got {result}"
    print("✓ PASSED")


def test_case_7():
    """Test with large numbers"""
    print("\n" + "="*50)
    print("Test Case 7: Large Numbers")
    print("="*50)
    
    head = create_linked_list([1000, 2000, 3000, 4000])
    print_linked_list(head, "Original")
    
    solution = Solution()
    reversed_head = solution.reverse_ll(head)
    result = linked_list_to_list(reversed_head)
    
    print_linked_list(reversed_head, "Reversed")
    assert result == [4000, 3000, 2000, 1000], f"Expected [4000, 3000, 2000, 1000], got {result}"
    print("✓ PASSED")


def run_all_tests():
    """Run all test cases"""
    print("\n" + "="*50)
    print("RUNNING ALL REVERSE LINKED LIST TESTS")
    print("="*50)
    
    try:
        test_case_1()
        test_case_2()
        test_case_3()
        test_case_4()
        test_case_5()
        test_case_6()
        test_case_7()
        
        print("\n" + "="*50)
        print("ALL TESTS PASSED! ✓")
        print("="*50)
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        raise
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        raise


if __name__ == "__main__":
    run_all_tests()
