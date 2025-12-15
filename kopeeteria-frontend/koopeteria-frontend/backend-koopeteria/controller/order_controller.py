from flask import Blueprint, request, jsonify
from service.order_service_impl import OrderServiceImpl
from model.order import Order
from model.api_response import ApiResponse
from utils.serializer import to_dict

order_bp = Blueprint("order_controller", __name__, url_prefix="/kopeetearia-api")
order_service = OrderServiceImpl()

@order_bp.route("/add-order", methods=["POST"])
def add_order():
    data = request.get_json()
    if not data:
        return jsonify(to_dict(ApiResponse(False, "Invalid JSON", None))), 400

    try:
        price = float(data.get("price", 0))
    except (TypeError, ValueError):
        return jsonify(to_dict(ApiResponse(False, "Invalid price", None))), 400

    is_discounted = bool(data.get("discounted", False))

    order = Order(
        order_name=data.get("orderName"),
        price=price,
        is_discounted=is_discounted
    )

    saved = order_service.add_order(order)
    return jsonify(to_dict(ApiResponse(True, "Order added", saved.to_dict_for_client()))), 201


@order_bp.route("/orders", methods=["GET"])
def get_orders():
    orders = order_service.get_all_orders()
    orders_for_client = [o.to_dict_for_client() for o in orders]
    return jsonify(to_dict(ApiResponse(True, "Orders retrieved", orders_for_client))), 200


@order_bp.route("/total-bill", methods=["GET"])
def total_bill():
    total = order_service.total_order()
    return jsonify({
        "success": True,
        "message": "Total calculated",
        "data": {
            "regularBillTotal": total.regular_bill_total,
            "discountedBillTotal": total.discounted_bill_total
        }
    }), 200


@order_bp.route("/update/<int:id>", methods=["PUT"])
def update_order(id):
    data = request.get_json()
    try:
        price = float(data.get("price", 0))
    except (TypeError, ValueError):
        return jsonify(to_dict(ApiResponse(False, "Invalid price", None))), 400

    is_discounted = bool(data.get("discounted", False))

    order = Order(
        order_name=data.get("orderName"),
        price=price,
        is_discounted=is_discounted
    )

    updated = order_service.update_order(id, order)
    if not updated:
        return jsonify(to_dict(ApiResponse(False, "Order not found", None))), 404

    return jsonify(to_dict(ApiResponse(True, "Order updated", updated.to_dict_for_client()))), 200


@order_bp.route("/delete/<int:id>", methods=["DELETE"])
def delete_order(id):
    if not order_service.deleted_order(id):
        return jsonify(to_dict(ApiResponse(False, "Order not found", None))), 404
    return jsonify(to_dict(ApiResponse(True, "Order deleted", None))), 200
