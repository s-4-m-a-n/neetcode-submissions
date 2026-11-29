class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_eow = False

    def add_word(self, word):
        curr = self
        for c in list(word):
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.is_eow = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        # prepare datastructure
        root = TrieNode()
        for word in words:
            root.add_word(word)
        

        N_ROWS, N_COLS = len(board), len(board[0])
        result, visited = set(), set()

        def dfs(r, c, node, word):
            if (r < 0 or c < 0 or r == N_ROWS 
                or c == N_COLS or (r, c) in visited or board[r][c] not in node.children):
                return 
            

            visited.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]

            if node.is_eow:
                result.add(word)

            dfs(r-1, c, node, word)
            dfs(r+1, c, node, word)
            dfs(r, c-1, node, word)
            dfs(r, c+1, node, word)

            visited.remove((r, c))

        for r in range(N_ROWS):
            for c in range(N_COLS):
                dfs(r, c, root, "")
        
        return list(result)