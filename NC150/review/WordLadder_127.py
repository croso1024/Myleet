"""
    題意 :
    從 beginWord 變到 endWord。每一次只能改一個字母,
    改完的字必須在 wordList 裡。beginWord 本身不必在 wordList。

    回傳最短變換序列的單字數,起點與終點都要算進去。
    變不到 endWord 就回傳 0。

    LeetCode 127 · Hard
    URL : https://leetcode.com/problems/word-ladder/

    Example :
    beginWord = "hit", endWord = "cog",
    wordList = ["hot","dot","dog","lot","log","cog"] -> 5
    beginWord = "hit", endWord = "cog",
    wordList = ["hot","dot","dog","lot","log"] -> 0

    Constraint :
    1 <= beginWord.length <= 10
    endWord.length == beginWord.length
    1 <= wordList.length <= 5000
    wordList[i].length == beginWord.length
    beginWord、endWord、wordList[i] 都是小寫英文字母
    beginWord != endWord
    wordList 裡的字互不重複

    思路 :

    複雜度 : Time O(?) / Space O(?)

    複習評語 :
"""
