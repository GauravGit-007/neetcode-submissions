class TimeMap:

    def __init__(self):
        self.store = {}
         
        

    def set(self, key: str, value: str, timestamp: int) -> None:

        if key not in self.store:
            self.store[key]=[]
        self.store[key].append([value,timestamp])


        

    def get(self, key: str, timestamp: int) -> str:

        res = ''
        values=self.store.get(key,[]) # we are basically assigining value's of the key of the store data set which is actually a dictionary that we created in the start,and that [] beside key is just a empty list to return so that program doesnt crash,its just good practice
        
        l,r=0,len(values)-1
        while l<=r:
            m = (l+r)//2     #mid

            if values[m][1]  <= timestamp:  # the whole[m][1],[m][0] is simple  m is the values index number for an certain key and a/c to this question the values has onlt two things inside em which state and its timestamp thats why 0,1 to acess and use them as per the use case
                res=values[m][0]
                l = m+1
            else:
                r = m-1
        return res
        

        
