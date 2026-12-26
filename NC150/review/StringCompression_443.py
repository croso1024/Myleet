"""
    題意 :
    給定一個字元陣列 chars,依下列規則壓縮:
    從空字串 s 開始,對 chars 中每一組連續重複的字元:
        若該組長度為 1,將該字元加到 s 後面
        否則,將該字元與該組長度依序加到 s 後面

    壓縮結果 s 不可另外回傳,必須直接寫回輸入陣列 chars。
    若某組長度 >= 10,長度的每一位數字要拆成 chars 中的多個字元。

    修改完 chars 後,回傳壓縮後的新長度。
    超出新長度的部分內容不重要。

    題目要求 : 只能使用常數額外空間。

    LeetCode 443 · Medium
    URL : https://leetcode.com/problems/string-compression/

    Example :
    chars = ["a","a","b","b","c","c","c"]
        -> 回傳 6,chars 前 6 個字元為 ["a","2","b","2","c","3"]
    chars = ["a"]
        -> 回傳 1,chars 前 1 個字元為 ["a"]
    chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
        -> 回傳 4,chars 前 4 個字元為 ["a","b","1","2"]

    Constraint :
    1 <= chars.length <= 2000
    chars[i] 為大小寫英文字母、數字或符號

    思路 :
    這一題只能使用常數額外空間. 然後要回傳壓縮後的結果. 
    我的想法原本是 , 直接數就好,不需要 in-place 的去值,但如果不能用其他額外 Array 去存的話就得直接改給定Array

    由於單一字母 => 不加數字可以 inplace 改. 
    2~9 次重複出現 , 只需要加一個數字 , 而陣列長度則一定夠 :  [a,a] => "a2" 
    所以我打算用雙指標來走訪Array,
    但好像也可以只用一個常數去存當前長度 , 先做一輪測試. 
    這樣時間複雜度 O(N) , 空間 O(1)

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""


class Solution:
    def compress(self, chars: list[str]) -> int:

        anchor = 0 
        size = len(chars) 
        answer = 0 

        while anchor < size : 

            anchor_char = chars[anchor]
            probe = 1 
            # 如果 Array 長度還沒爆炸而且下一個值等於 anchor char , 那就繼續累積
            while anchor + probe < size and chars[anchor+probe] == anchor_char  :
                probe += 1 
            # 出來之後 , probe = 1 就表示這個字母只有出現一次 , 對總長度貢獻為1 , 
            # probe 2 ~ 9 則表示總長度貢獻為 2 , 
            # Given  len(chars) <= 2000 ~ 2 x 10^3 , 這邊直接寫 if elif 條件就不額外補.

            if probe == 1 : answer += 1
            else : 
                c = 2 
                while probe // 10 > 0 : 
                    c += 1 
                    probe = probe // 10 
                answer += c 
            
            anchor = anchor + probe
        
        return answer 


class Solution:
    def compress(self, chars: list[str]) -> int:

        anchor = 0 
        size = len(chars) 
        answer = 0 
        cur_index = 0 

        while anchor < size : 

            anchor_char = chars[anchor] 

            probe = 1 
            while anchor + probe < size  and anchor_char == chars[anchor + probe] : 
                probe += 1 

            # 如果只出現一次那就啥都不用做, array 也不用 in place 修正
            if probe == 1 : 
                answer += 1 
                chars[cur_index] = anchor_char

            # 出現多次之後需要 in place 改 array 
            # probe >= 2 
            else : 
                c = 2 
                n = probe 
                while n // 10 > 0 : 
                    n = n // 10 
                    c += 1 
                answer += c 

                # 處理 in place 修改陣列
                count_str = str(probe) 
                # c 代表在 array 當中用幾次. 
                chars[cur_index] = anchor_char
                for i , char in enumerate(count_str) : 
                    chars[cur_index + i + 1 ] = char
            
            # 更新 anchor , 以及下一個要開始 in place 插入的位置
            cur_index = answer 
            anchor = anchor + probe 
        
        # 最後要把多餘的排掉, 
        while len(chars) > answer : 
            chars.pop() 

        return answer 
            



class Solution:
    def compress(self, chars: list[str]) -> int:

        read_pointer = 0 
        write_pointer = 0 

        size = len(chars)

        while read_pointer < size : 
            read_char = chars[read_pointer]
            read_length = 1 

            while read_pointer + 1 < size and chars[read_pointer + 1] == read_char : 
                read_pointer += 1 
                read_length += 1 
            # 出來之後至少要寫入一個原始字元.
            chars[write_pointer] = read_char 
            write_pointer += 1 
            # 接下來按照 read_length 的次數去分

            # "2" , "10" , "123"
            if read_length > 1 : 
                for digit in str(read_length): 
                    chars[write_pointer] = digit 
                    write_pointer += 1 
            
            read_pointer += 1 

        # write pointer 實際上就是寫入結果的長度
        return write_pointer

s = Solution()
s.compress(["a"]) 
