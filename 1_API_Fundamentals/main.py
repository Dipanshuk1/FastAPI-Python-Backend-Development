from fastapi import FastAPI
app=FastAPI()


products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Mobile", "price": 20000}
]

@app.get("/")
def home():
    return {
        "message":"You are at the home page"
    }

app.get("/products")
def product_lists():
    return products

app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product['id']==product_id:
            return product 
    return {"message": "Product not found"}


