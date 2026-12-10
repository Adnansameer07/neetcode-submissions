class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            curr = root
            for c in w:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.word = w

        ROWS, COLS = len(board), len(board[0])
        res = []

        def dfs(r, c, node):
            char = board[r][c]
            curr_node = node.children[char]

            if curr_node.word:
                res.append(curr_node.word)
                curr_node.word = None  # Avoid duplicate matches

            board[r][c] = "#"  # Mark cell as visited

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and board[nr][nc] in curr_node.children:
                    dfs(nr, nc, curr_node)

            board[r][c] = char  # Restore cell

            # Prune leaf nodes from the Trie to optimize subsequent searches
            if not curr_node.children:
                node.children.pop(char)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return res
