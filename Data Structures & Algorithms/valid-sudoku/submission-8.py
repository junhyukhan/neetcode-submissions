class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # time O(1) since we loop over each element of the board (9x9)
        # space O(n) we keep track of 3 hash maps
        # i confused modulo with division. kept doing % instead of %.
        # still was able to answer without hints. just print debugging.
        
        horizontal = defaultdict(set)
        vertical = defaultdict(set)
        square = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == ".":
                    continue
                if board[i][j] in horizontal[i]:
                    print(i, j)
                    return False
                horizontal[i].add(board[i][j])

                if board[i][j] in vertical[j]:
                    return False
                vertical[j].add(board[i][j])

                if board[i][j] in square[(i // 3, j // 3)]:
                    return False
                square[(i // 3, j // 3)].add(board[i][j])


        return True