"""
    題意 :
    有一個「升序排列」且元素皆相異的整數陣列 nums。
    在傳入函式之前,它可能已在某個未知的樞紐(pivot)index k(1 <= k < nums.length)被旋轉,
    使得結果變成 :
        [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]

    例如 [0,1,2,4,5,6,7] 在 pivot index 3 旋轉後,會變成 [4,5,6,7,0,1,2]。

    給定旋轉後的 nums 與整數 target,若 target 存在於 nums 中回傳其 index,否則回傳 -1。

    必須寫出 O(log n) 的演算法。

    LeetCode 33 · Medium
    URL : https://leetcode.com/problems/search-in-rotated-sorted-array/

    Example :
    nums = [4,5,6,7,0,1,2], target = 0 -> 4
    nums = [4,5,6,7,0,1,2], target = 3 -> -1
    nums = [1],             target = 0 -> -1

    Constraint :
    1 <= nums.length <= 5000
    -10^4 <= nums[i] <= 10^4
    nums 中所有整數皆相異
    nums 為升序排列,且「可能」被旋轉過(也可能沒有)
    -10^4 <= target <= 10^4

    思路 :

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
