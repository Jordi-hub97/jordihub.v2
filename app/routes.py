from flask import Blueprint, render_template
import psutil

main = Blueprint('main', __name__)

@main.route("/")
def home():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    return render_template("index.html", cpu=cpu, ram=ram)

