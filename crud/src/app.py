#!/bin/env python3

import logging
from flask import Flask, request
from http import HTTPStatus
from datetime import datetime

from models.product import ProductModel
from services.product import ProductService

print("Starting...")

app = Flask(__name__)
service = ProductService()

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="logs/products-service.log",
    filemode='a',
    datefmt='%H:%M:%S',
)

print("Exiting...")


def makeResponse(message: str, data: dict = {}):
    response = {
        "message": message,
        "timestamp": datetime.now().isoformat()
    }

    for key in data:
        response[key] = data[key]

    return response


@app.route("/products", methods=['POST'])
def insert():
    try:
        data = request.get_json()

        product = ProductModel(
            None,                  
            data["name"],
            data["price"],
            data["quantity"]
        )

        new_id = service.insert(product)

        logging.debug(f"[PRODUCT-API] Product created with id={new_id}")

        return makeResponse(
            "Product created",
            {"id": new_id}
        ), HTTPStatus.CREATED

    except Exception as error:
        errorMsg = f"Error processing request: {error}"
        logging.error(f"[PRODUCT-API] {errorMsg}")
        return makeResponse(errorMsg), HTTPStatus.BAD_REQUEST


@app.route("/products", methods=['GET'])
def get_all():
    try:
        products = service.get_all()

        return makeResponse(
            "All products",
            {"data": products}
        ), HTTPStatus.OK

    except Exception as error:
        errorMsg = f"Error getting products: {error}"
        logging.error(f"[PRODUCT-API] {errorMsg}")
        return makeResponse(errorMsg), HTTPStatus.INTERNAL_SERVER_ERROR


@app.route("/products/<id>", methods=['GET'])
def get_by_id(id):
    try:
        product = service.get_by_id(id)

        return makeResponse(
            f"Product id {id}",
            {"data": product.toDict()}
        ), HTTPStatus.OK

    except Exception as error:
        errorMsg = f"Error getting product id {id}: {error}"
        logging.error(f"[PRODUCT-API] {errorMsg}")
        return makeResponse(errorMsg), HTTPStatus.INTERNAL_SERVER_ERROR


@app.route("/products", methods=['PUT'])
def update():
    try:
        data = request.get_json()

        product = ProductModel(
            data["id"],
            data["name"],
            data["price"],
            data["quantity"]
        )

        service.update(product)

        logging.debug(f"[PRODUCT-API] Product updated id={data['id']}")

        return makeResponse("Product updated"), HTTPStatus.OK

    except Exception as error:
        errorMsg = f"Error updating product: {error}"
        logging.error(f"[PRODUCT-API] {errorMsg}")
        return makeResponse(errorMsg), HTTPStatus.BAD_REQUEST


@app.route("/products/<id>", methods=['DELETE'])
def delete(id):
    try:
        service.delete(id)

        logging.debug(f"[PRODUCT-API] Product deleted id={id}")

        return makeResponse("Product deleted"), HTTPStatus.OK

    except Exception as error:
        errorMsg = f"Error deleting product id {id}: {error}"
        logging.error(f"[PRODUCT-API] {errorMsg}")
        return makeResponse(errorMsg), HTTPStatus.INTERNAL_SERVER_ERROR


if __name__ == "__main__":
    app.run(debug=True, port=5000)
