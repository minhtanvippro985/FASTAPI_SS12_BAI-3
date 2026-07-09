from models import ShipmentModel
from sqlalchemy.orm import Session
from schemas import ShipmentUpdate

def handle_get_all_shipment(db : Session):
    return db.query(ShipmentModel).all()


def handle_update_shipments(db : Session , shipment_id : int , update_data : ShipmentUpdate):
    check = db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()
    if check is None:
        return 1
    check.receiver_name = update_data.receiver_name
    check.delivery_address = update_data.delivery_address
    db.commit()
    db.refresh(check)
    return check

