from flask import Flask, render_template, abort
import settings
from db_scripts import get_user, get_category_by_name

app = Flask(__name__)
app.config['SECRET_KEY'] = settings.SECRET_KEY

@app.route("/")
@app.route("/index")
def index():
    user = get_user()
    return render_template("index.html", user=user)

@app.route('/about')
def about():
    user = get_user()
    return render_template("about.html", user=user)

@app.route("/post/category/<category_name>")
def post_category(category_name):
    category = get_category_by_name(category_name)
    if not category:
        abort(404)
        
    return render_template("post_category.html",
                           category=category)

if __name__ == "__main__":
    app.run(debug=True)