package main

import "fmt"

type TreeNode struct {
    Val   int
    Left  *TreeNode
    Right *TreeNode
}

func levelOrderSum(root *TreeNode) []int {
    if root == nil {
        return []int{}
    }

    q := []*TreeNode{root}
    res := []int{}
    for len(q) > 0 {
        levelSize := len(q)
        sum := 0
        next := make([]*TreeNode, 0, levelSize*2)
        for i := 0; i < levelSize; i++ {
            node := q[i]
            sum += node.Val
            if node.Left != nil {
                next = append(next, node.Left)
            }
            if node.Right != nil {
                next = append(next, node.Right)
            }
        }
        res = append(res, sum)
        q = next
    }
    return res
}

func main() {
    // Example 1
    //      1
    //     / \
    //    2   3
    //   / \
    //  4   5
    root1 := &TreeNode{
        Val: 1,
        Left: &TreeNode{
            Val: 2,
            Left: &TreeNode{Val: 4},
            Right: &TreeNode{Val: 5},
        },
        Right: &TreeNode{Val: 3},
    }
    fmt.Println("Example 1 ->", levelOrderSum(root1)) // expected [1 5 9]

    // Example 2: single node
    root2 := &TreeNode{Val: 10}
    fmt.Println("Example 2 ->", levelOrderSum(root2)) // expected [10]

    // Example 3: empty tree
    fmt.Println("Example 3 ->", levelOrderSum(nil)) // expected []
}
