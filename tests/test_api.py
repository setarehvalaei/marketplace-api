
# Products

def test_get_products(client):
    response = client.get("/products/")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_best_selling_products(client):
    response = client.get("/products/best-selling")
    assert response.status_code == 200
    products = response.json()
    assert products[0]["sold_count"] >= products[1]["sold_count"]


def test_get_product_by_id(client):
    response = client.get("/products/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


# Vendors

def test_get_vendors(client):
    response = client.get("/vendors/")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_popular_vendors(client):
    response = client.get("/vendors/popular")
    assert response.status_code == 200
    vendors = response.json()
    assert vendors[0]["customer_count"] >= vendors[1]["customer_count"]


def test_get_vendor_products(client):
    response = client.get("/vendors/1/products")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_invalid_vendor(client):
    response = client.get("/vendors/999/products")
    assert response.status_code == 404


# Cart

def test_get_cart(client):
    response = client.get("/cart/")
    assert response.status_code == 200
    assert "items" in response.json()
    assert "total" in response.json()


def test_add_cart_item(client):
    response = client.post(
        "/cart/items",
        json={"product_id": 1, "quantity": 2}
    )
    assert response.status_code == 201
    assert response.json()["product_id"] == 1
    assert response.json()["quantity"] == 2


def test_add_cart_item_invalid_quantity(client):
    response = client.post(
        "/cart/items",
        json={"product_id": 1, "quantity": 0}
    )
    assert response.status_code == 422


def test_add_cart_item_insufficient_stock(client):
    response = client.post(
        "/cart/items",
        json={"product_id": 1, "quantity": 100}
    )
    assert response.status_code == 400


def test_update_cart_item(client):
    add_response = client.post(
        "/cart/items",
        json={"product_id": 1, "quantity": 2}
    )
    item_id = add_response.json()["id"]

    response = client.patch(
        f"/cart/items/{item_id}",
        json={"quantity": 3}
    )
    assert response.status_code == 200
    assert response.json()["quantity"] == 3


def test_delete_cart_item(client):
    add_response = client.post(
        "/cart/items",
        json={"product_id": 1, "quantity": 2}
    )
    item_id = add_response.json()["id"]

    response = client.delete(f"/cart/items/{item_id}")
    assert response.status_code == 200


# Orders

def test_checkout_empty_cart(client):
    response = client.post(
        "/orders/",
        json={"shipping_address": "Tehran, Iran"}
    )
    assert response.status_code == 400


def test_checkout_order(client):
    client.post(
        "/cart/items",
        json={"product_id": 1, "quantity": 2}
    )

    response = client.post(
        "/orders/",
        json={"shipping_address": "Tehran, Iran"}
    )

    assert response.status_code == 201
    assert response.json()["total"] == 100000


def test_get_orders(client):
    response = client.get("/orders/")
    assert response.status_code == 200


def test_get_invalid_order(client):
    response = client.get("/orders/999")
    assert response.status_code == 404
