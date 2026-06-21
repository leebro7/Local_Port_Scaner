from flask import Flask, render_template_string
from flask_cors import CORS

from ..routes import api
from .template import INDEX_HTML

app = Flask(__name__)
CORS(app)


@app.route("/")
def index():
    return render_template_string(INDEX_HTML)


app.register_blueprint(api, url_prefix="/api")
