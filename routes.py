from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/locations/')
async def get_locations(db: Session = Depends(get_db)):
    try:
        return await service.get_locations(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/')
async def get_customers(db: Session = Depends(get_db)):
    try:
        return await service.get_customers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/products/product_id')
async def delete_products_product_id(product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_products_product_id(db, product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/products/')
async def get_products(db: Session = Depends(get_db)):
    try:
        return await service.get_products(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/products/product_id')
async def get_products_product_id(product_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_products_product_id(db, product_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/products/')
async def post_products(raw_data: schemas.PostProducts, db: Session = Depends(get_db)):
    try:
        return await service.post_products(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/products/product_id/')
async def put_products_product_id(raw_data: schemas.PutProductsProductId, db: Session = Depends(get_db)):
    try:
        return await service.put_products_product_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/locations/location_id')
async def get_locations_location_id(location_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_locations_location_id(db, location_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/locations/')
async def post_locations(raw_data: schemas.PostLocations, db: Session = Depends(get_db)):
    try:
        return await service.post_locations(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/locations/location_id/')
async def put_locations_location_id(raw_data: schemas.PutLocationsLocationId, db: Session = Depends(get_db)):
    try:
        return await service.put_locations_location_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/locations/location_id')
async def delete_locations_location_id(location_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_locations_location_id(db, location_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/stock_levels/')
async def get_stock_levels(db: Session = Depends(get_db)):
    try:
        return await service.get_stock_levels(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/stock_levels/stock_level_id')
async def get_stock_levels_stock_level_id(stock_level_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_stock_levels_stock_level_id(db, stock_level_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/stock_levels/')
async def post_stock_levels(raw_data: schemas.PostStockLevels, db: Session = Depends(get_db)):
    try:
        return await service.post_stock_levels(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/stock_levels/stock_level_id/')
async def put_stock_levels_stock_level_id(raw_data: schemas.PutStockLevelsStockLevelId, db: Session = Depends(get_db)):
    try:
        return await service.put_stock_levels_stock_level_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/stock_levels/stock_level_id')
async def delete_stock_levels_stock_level_id(stock_level_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_stock_levels_stock_level_id(db, stock_level_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/suppliers/')
async def get_suppliers(db: Session = Depends(get_db)):
    try:
        return await service.get_suppliers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/suppliers/supplier_id')
async def get_suppliers_supplier_id(supplier_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_suppliers_supplier_id(db, supplier_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/suppliers/')
async def post_suppliers(raw_data: schemas.PostSuppliers, db: Session = Depends(get_db)):
    try:
        return await service.post_suppliers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/suppliers/supplier_id/')
async def put_suppliers_supplier_id(raw_data: schemas.PutSuppliersSupplierId, db: Session = Depends(get_db)):
    try:
        return await service.put_suppliers_supplier_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/suppliers/supplier_id')
async def delete_suppliers_supplier_id(supplier_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_suppliers_supplier_id(db, supplier_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/customer_id')
async def get_customers_customer_id(customer_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customers_customer_id(db, customer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customers/')
async def post_customers(raw_data: schemas.PostCustomers, db: Session = Depends(get_db)):
    try:
        return await service.post_customers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customers/customer_id/')
async def put_customers_customer_id(raw_data: schemas.PutCustomersCustomerId, db: Session = Depends(get_db)):
    try:
        return await service.put_customers_customer_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customers/customer_id')
async def delete_customers_customer_id(customer_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customers_customer_id(db, customer_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/user_id')
async def get_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/user_id/')
async def put_users_user_id(raw_data: schemas.PutUsersUserId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_user_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/user_id')
async def delete_users_user_id(user_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_user_id(db, user_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/movements/')
async def get_movements(db: Session = Depends(get_db)):
    try:
        return await service.get_movements(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/movements/movement_id')
async def get_movements_movement_id(movement_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_movements_movement_id(db, movement_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/movements/')
async def post_movements(raw_data: schemas.PostMovements, db: Session = Depends(get_db)):
    try:
        return await service.post_movements(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/movements/movement_id/')
async def put_movements_movement_id(raw_data: schemas.PutMovementsMovementId, db: Session = Depends(get_db)):
    try:
        return await service.put_movements_movement_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/movements/movement_id')
async def delete_movements_movement_id(movement_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_movements_movement_id(db, movement_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

