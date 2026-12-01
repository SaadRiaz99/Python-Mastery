from pydantic import BaseModel

class Weather(BaseModel):
    id : int
    city : str
    Temperature : float
    Time : str