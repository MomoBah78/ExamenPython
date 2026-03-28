from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import time
from sqlalchemy.exc import OperationalError

app = Flask(__name__)

# Connexion à la base MySQL (service "db" défini dans docker-compose)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@db/chatdb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modèle Message
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(50), nullable=False)
    content = db.Column(db.String(200), nullable=False)

# Création des tables au démarrage
with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def chat():
    if request.method == "POST":
        user = request.form["user"]
        content = request.form["content"]
        new_msg = Message(user=user, content=content)
        db.session.add(new_msg)
        db.session.commit()
        return redirect("/")
    messages = Message.query.all()
    return render_template("chat.html", messages=messages)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)




for i in range(5):
    try:
        with app.app_context():
            db.create_all()
        break
    except OperationalError:
        print("MySQL pas encore prêt, nouvelle tentative...")
        time.sleep(5)
