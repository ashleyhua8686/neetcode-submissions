class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows
        rows_hashmap = {}
        cols_hashmap = {}
        squares_hashmap = {}
        for i in range(9):
            row_set = set()
            col_set = set()
            for j in range(9):
                if board[i][j] != ".":
                    if (int(board[i][j]) < 1 or int(board[i][j]) > 9):
                        return False
                    if board[i][j] in row_set:
                        print("1")
                        return False
                if board[j][i] != ".":
                    if board[j][i] in col_set:
                        print("2")
                        return False
                row_set.add(board[i][j])
                col_set.add(board[j][i])
                if int(int(i/3)*3 + j/3) in squares_hashmap:
                    if board[i][j] != ".":
                        if board[i][j] in squares_hashmap[int(int(i/3)*3 + j/3)]:
                            return False
                    squares_hashmap[int(int(i/3)*3 + j/3)].add(board[i][j])
                else:
                    squares_hashmap[int(int(i/3)*3 + j/3)] = {board[i][j]}

            rows_hashmap[i] = row_set
            cols_hashmap[i] = col_set
        return True

            
        
        