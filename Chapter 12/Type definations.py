#type definations
n: int= 5
name: str= "Harry"

#in functions
def sum(a:int,b:int) ->int:
    return (a+b)

#advanced type functions
from typing import list, Tuple, Union,Dict
numbers:List[int]= [1,2,3,4,5]
person:tuple[str,int]=("Vasvi",23)
scores:Dict[str,int]={"Alice":23}