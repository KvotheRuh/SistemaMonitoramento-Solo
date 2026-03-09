from flask import Blueprint, request
from models.iot.irrigacao import Irrigacao


irrigacao = Blueprint("irrigacao",__name__, template_folder="views")