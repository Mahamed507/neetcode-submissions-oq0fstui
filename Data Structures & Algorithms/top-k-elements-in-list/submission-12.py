class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:


        if nums == None:
            return []

       


        map = {}


        freq = [ [] for i in range(len(nums) + 1 )]

        for i in nums:
            map[i] = 1 + map.get(i , 0)


        for i , v in map.items():
            freq[v].append(i)


        result = []

        for i in range(len(freq) -1 , 0 , -1):
            for j in freq[i]:
                result.append(j)
                if len(result) == k:
                    return result
               
                   
               
               

            
                 


            
                


        
        