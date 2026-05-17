class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head: ListNode) -> bool:
        slow = head
        fast = head

        while fast != None and fast.next != None and fast.next.next != None:
            if fast != None and fast.next != None:
                fast = fast.next.next
            else:
                break
            slow = slow.next
        # A-B-C-B-A
        # A-B-B-A


        # fast is none then it is even
        # else it is odd

        # odd
        if fast != None:
            slow = slow.next

        second_half = self.reverse_ll(slow.next)


        first_half = head
        while second_half != None:
            if second_half.val != first_half.val:
                return False
            second_half = second_half.next
            first_half = first_half.next
        
        return True

    def reverse_ll(self, head: ListNode) -> ListNode:

        curr_node = head
        next_node = None
        prev_node = None

        final_head = None

        while curr_node != None:
            curr_node.next = prev_node

            prev_node = curr_node
            next_node = curr_node.next

            if next_node == None:
                final_head = curr_node
            
            curr_node = next_node

        return final_head


# Helper function to create linked list from list
def create_linked_list(values):
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


# Helper function to convert linked list to list
def linked_list_to_list(head):
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


# Test Case 1: Single node
print("Test Case 1: Single Node")
head = create_linked_list([5])
solution = Solution()
reversed_head = solution.reverse_ll(head)
assert linked_list_to_list(reversed_head) == [5]
print("✓ PASSED")

# Test Case 2: Two nodes
print("Test Case 2: Two Nodes")
head = create_linked_list([1, 2])
reversed_head = solution.reverse_ll(head)
assert linked_list_to_list(reversed_head) == [2, 1]
print("✓ PASSED")

# Test Case 3: Multiple nodes (odd length)
print("Test Case 3: Multiple Nodes (Odd Length)")
head = create_linked_list([1, 2, 3, 4, 5])
reversed_head = solution.reverse_ll(head)
assert linked_list_to_list(reversed_head) == [5, 4, 3, 2, 1]
print("✓ PASSED")

# Test Case 4: Multiple nodes (even length)
print("Test Case 4: Multiple Nodes (Even Length)")
head = create_linked_list([10, 20, 30, 40])
reversed_head = solution.reverse_ll(head)
assert linked_list_to_list(reversed_head) == [40, 30, 20, 10]
print("✓ PASSED")

# Test Case 5: Negative numbers
print("Test Case 5: Negative Numbers")
head = create_linked_list([-5, -3, 0, 2, 4])
reversed_head = solution.reverse_ll(head)
assert linked_list_to_list(reversed_head) == [4, 2, 0, -3, -5]
print("✓ PASSED")

# Test Case 6: Duplicate values
print("Test Case 6: Duplicate Values")
head = create_linked_list([1, 1, 2, 2, 3])
reversed_head = solution.reverse_ll(head)
assert linked_list_to_list(reversed_head) == [3, 2, 2, 1, 1]
print("✓ PASSED")

# Test Case 7: Palindrome - Single node
print("Test Case 7: Palindrome - Single Node")
head = create_linked_list([5])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 8: Palindrome - Two identical nodes
print("Test Case 8: Palindrome - Two Identical Nodes")
head = create_linked_list([1, 1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 9: Palindrome - Two different nodes
print("Test Case 9: Non-Palindrome - Two Different Nodes")
head = create_linked_list([1, 2])
result = solution.isPalindrome(head)
assert result == False, f"Expected False, got {result}"
print("✓ PASSED")

# Test Case 10: Palindrome - Odd length palindrome
print("Test Case 10: Palindrome - Odd Length (5 nodes)")
head = create_linked_list([1, 2, 3, 2, 1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 11: Palindrome - Even length palindrome
print("Test Case 11: Palindrome - Even Length (4 nodes)")
head = create_linked_list([1, 2, 2, 1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 12: Non-palindrome - Odd length
print("Test Case 12: Non-Palindrome - Odd Length")
head = create_linked_list([1, 2, 3, 4, 5])
result = solution.isPalindrome(head)
assert result == False, f"Expected False, got {result}"
print("✓ PASSED")

# Test Case 13: Non-palindrome - Even length
print("Test Case 13: Non-Palindrome - Even Length")
head = create_linked_list([1, 2, 3, 4])
result = solution.isPalindrome(head)
assert result == False, f"Expected False, got {result}"
print("✓ PASSED")

# Test Case 14: Palindrome - Odd length with duplicates
print("Test Case 14: Palindrome - Odd Length with Duplicates")
head = create_linked_list([1, 1, 2, 1, 1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 15: Palindrome - Even length with duplicates
print("Test Case 15: Palindrome - Even Length with Duplicates")
head = create_linked_list([5, 5, 5, 5])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 16: Palindrome - All same values
print("Test Case 16: Palindrome - All Same Values (7 nodes)")
head = create_linked_list([7, 7, 7, 7, 7, 7, 7])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 17: Non-palindrome - Almost palindrome (off by 1)
print("Test Case 17: Non-Palindrome - Almost Palindrome")
head = create_linked_list([1, 2, 3, 2, 2])
result = solution.isPalindrome(head)
assert result == False, f"Expected False, got {result}"
print("✓ PASSED")

# Test Case 18: Palindrome - Long odd palindrome
print("Test Case 18: Palindrome - Long Odd Palindrome")
head = create_linked_list([1, 2, 3, 4, 5, 4, 3, 2, 1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 19: Palindrome - Long even palindrome
print("Test Case 19: Palindrome - Long Even Palindrome")
head = create_linked_list([1, 2, 3, 4, 4, 3, 2, 1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 20: Palindrome - Negative numbers
print("Test Case 20: Palindrome - Negative Numbers")
head = create_linked_list([-1, -2, 0, -2, -1])
result = solution.isPalindrome(head)
assert result == True, f"Expected True, got {result}"
print("✓ PASSED")

# Test Case 21: Non-palindrome - Negative numbers
print("Test Case 21: Non-Palindrome - Negative Numbers")
head = create_linked_list([-1, -2, 0, 2, 1])
result = solution.isPalindrome(head)
assert result == False, f"Expected False, got {result}"
print("✓ PASSED")

print("\nAll palindrome tests passed! ✓")
