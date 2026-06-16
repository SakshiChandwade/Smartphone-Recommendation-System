from flask import Blueprint
from flask import request
from flask import jsonify

from recommendation import get_recommendations
from chatbot import extract_filters

recommendation_bp = Blueprint(
    "recommendation",
    __name__
)

@recommendation_bp.route(
    "/recommend",
    methods=["POST"]
)

def recommend():

    data = request.json

    filters = data

    phones = get_recommendations(filters)

    return jsonify(phones)

@recommendation_bp.route(
    "/chat",
    methods=["POST"]
)

def chat():

    message = request.json["message"]

    filters = extract_filters(message)

    phones = get_recommendations(filters)

    return jsonify(phones)