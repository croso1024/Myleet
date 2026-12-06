"""
    Product of Array Except Self · LeetCode 238 · 🟨 Med
    URL : https://leetcode.com/problems/product-of-array-except-self/

    題意 :
    給一個整數陣列 nums,回傳等長陣列 answer,
    answer[i] 等於 nums 中「除了 nums[i] 以外」所有元素的乘積。
    題目要求時間複雜度 O(n),且「不可使用除法」。
    保證任何前綴 / 後綴的乘積都能以 32-bit integer 表示。

    Example :
    nums = [1,2,3,4]       -> [24,12,8,6]
    nums = [-1,1,0,-3,3]   -> [0,0,9,0,0]

    Constraint :
    2 <= nums.length <= 10^5
    -30 <= nums[i] <= 30

    Follow up : 能否做到 O(1) 額外空間?(輸出陣列不算在額外空間內)

    思路 :
    這一題可以直接用兩個 Array 先儲存從前往後 , 由後往前的連乘積.
    假設 prefix_product_array[i] 為 , 從 nums[0] * nums[1] * ... nums[i-1] 的乘積.
    假設 suffix_product_array[i] 為 , 從 nums[-1] * nums[-2] * ... nums[i+1] 的乘積. 

    則答案要求的 , 整個 Array 相乘但排除掉 nums[i] 的答案應該就是 
    prefix_product_array[i] * suffix_product_array[i] , 
    額邊界條件的處理 : 
    prefix_product_array[0] = 1 
    suffix_product_array[-1] = 1 
    以題目給的例子 : [1,2,3,4] , 則兩個陣列分別為 : [1,1,2,6] , [24,12,4,1] 

    如此一來 , 時間複雜度是 O(N) , 空間也是O(N) , 此為第一組解


    複雜度 : Time O(?) / Space O(?)

    複習評語 :
    第一組解的版本很標準 , 但無法做到 follow-up 的要求,  
    我的想法是 , 這一題要做到 O(1) 空間,和題目說的解答不算是額外空間這點有關
    需要用解答納入計算過程. 但這一題規定不可以用除法. 

    我想到的方法是 , 先初始化一個解答陣列,例如我們的prefix_product_array,
    然後就照原先做法預先填充. 這是待會同樣要用來作為答案的Array. 

    接著開始從後面往前走. 
    用一個變數儲存從後面走回來的累積 product , 並更新當前 array 的值.
    就能做到不算輔助空間的情況下的 O(1)


"""
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        

        prefix_product_array = [None for i in range(len(nums))] 
        suffix_product_array = [None for i in range(len(nums))] 
        prefix_product_array[0] = 1 
        suffix_product_array[-1] = 1 

        # 開始預填充. 
        prefix_product = 1 
        suffix_product = 1 
        for i in range(1 , len(nums)): 

            j = len(nums) - 1 - i 

            prefix_product *= nums[i-1] 
            suffix_product *= nums[j+1] 

            prefix_product_array[i] = prefix_product 
            suffix_product_array[j] = suffix_product 

        # 預先填充完之後可以來算結果; 
        return  [
            prefix_product_array[i] * suffix_product_array[i] 
            for i in range(len(nums)) 
        ] 
        
