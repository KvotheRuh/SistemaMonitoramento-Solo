from flask import Blueprint, request
from models.iot.leituras import Leitura

leitura = Blueprint("leitura",__name__, template_folder="views")

