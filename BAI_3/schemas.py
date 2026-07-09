from pydantic import BaseModel 
from datetime import datetime

class ShipmentUpdate(BaseModel):
    receiver_name : str
    delivery_address: str