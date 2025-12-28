from flask import Flask
from database import db          
from routes import routes        

app = Flask(__name__)            


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///food.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)                 

app.register_blueprint(routes)   


@app.route("/")
def home():
    return {"message": "Food Delivery Backend is running"}

if __name__ == "__main__":
    app.run(debug=True)
