class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        num = n
        while num!=1:
            total = 0
            if num in seen:
                return False
            else:
                seen.add(num)
                for i in str(num):
                    total+=int(i)**2
                num = total
        return True



            
     
            

            
       




        