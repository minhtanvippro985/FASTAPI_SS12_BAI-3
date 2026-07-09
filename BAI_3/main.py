from database import Base , engine , get_db
from sqlalchemy.orm import Session
from models import ShipmentModel 
from schemas import ShipmentUpdate
from services import handle_get_all_shipment , handle_update_shipments
from fastapi import FastAPI , Depends , HTTPException


app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/shipment")
def get_products(db : Session = Depends(get_db)):
    return handle_get_all_shipment(db)

@app.put("/shipment/{shipment_id}")
def update_products(shipment_id :int ,update_shipment:ShipmentUpdate,db : Session = Depends(get_db)):
    check = handle_update_shipments(db= db , update_data= update_shipment ,shipment_id=shipment_id )
    if check == 1:
        raise HTTPException(status_code= 404 , detail="Khoong timf thay san pham")
    
    return {
        "message" : "Da sua san pham thanh cong",
        "data" : check
    }