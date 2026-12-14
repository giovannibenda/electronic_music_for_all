from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", title = "Home")

@app.route("/biography")
def biography():
    return render_template("biography.html", title="Biografia", ref="biography")

@app.route("/cv")
def cv():
    return render_template("cv.html", title="CV")

@app.route("/articles")
def articles():
    return render_template("articles.html", title="Ricerche")

@app.route("/article")
def article():
    return render_template("article.html", title="Ricerche")

@app.route("/sounds")
def sounds():
    return render_template("sounds.html", title="Suono")

@app.route("/sound")
def sound():
    return render_template("sound.html", title="Suono")

@app.route("/videos")
def videos():
    return render_template("videos.html", title="Video")

@app.route("/video")
def video():
    return render_template("video.html", title="Video")

@app.route("/images")
def images():
    return render_template("images.html", title="Immagine")

@app.route("/contact")
def contact():
    return render_template("contact.html", title="Contatti")
