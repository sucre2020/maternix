from flask import Flask
import os
from routes.index import index_bp
from routes.support import support_bp
from routes.plans import plans_bp
from routes.faqs import faqs_bp
from routes.supportaction import supportaction_bp

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

app.register_blueprint(index_bp)
app.register_blueprint(support_bp)
app.register_blueprint(plans_bp)
app.register_blueprint(faqs_bp)
app.register_blueprint(supportaction_bp)
if __name__ == '__main__':
    app.run(debug=True)