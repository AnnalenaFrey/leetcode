class Solution:
    def convert(self, s: str, numRows: int) -> str:
        i = 0
        rows = [[] for x in range(numRows)]
        going_down = True   
    
        for c in s:
            if numRows == 1 or numRows>= len(s):
                return s

            if going_down:
                rows[i].append(c)
                i += 1
                
                if i == numRows-1:
                    going_down = False

            elif not going_down:
                rows[i].append(c)
                i -= 1
                
                if i == 0:
                    going_down = True
        
        return .join(.join(row) for row in rows )
        


