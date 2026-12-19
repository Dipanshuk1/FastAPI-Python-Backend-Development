from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app=FastAPI()

class Updated_Response(BaseModel):
    "name":Optional[str]=None
    "age":Optional[int]=None
    "email":Optional[str]=None

class Updated_Customer(BaseModel):
    "name":str
    "age":int
    "email":str


@patch("/customers/{customer_id}",response_model=Updated_Response)
def update_customer(customer_id:int, customer:Updated_Customer):
    update_cust=customer.model_dump(exclude_unset=True)
    existing_student.update(update_cust)
    return existing_student

