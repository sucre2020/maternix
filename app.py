from flask import Flask
import os
from routes.index import index_bp
from routes.support import support_bp, limiter
from routes.plans import plans_bp
from routes.faqs import faqs_bp
from routes.supportaction import supportaction_bp
from routes.planpayment import planpayment_bp
from routes.login import login_bp
from routes.register import register_bp
from routes.whatsapp import whatsapp_bp
from routes.blog import blog_bp

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

#limit number of requests to 5 per minute per IP address to the support and inquiries routes
limiter.init_app(app)

app.register_blueprint(index_bp)
app.register_blueprint(support_bp)
app.register_blueprint(plans_bp)
app.register_blueprint(faqs_bp)
app.register_blueprint(supportaction_bp)
app.register_blueprint(planpayment_bp)
app.register_blueprint(login_bp)
app.register_blueprint(register_bp)
app.register_blueprint(whatsapp_bp)
app.register_blueprint(blog_bp)
if __name__ == '__main__':
    app.run(debug=True)