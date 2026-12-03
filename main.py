from flask import Flask, render_template, abort
import settings
from db_scripts import get_user, get_category, get_category_by_name, get_posts, get_post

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
        
    posts = get_posts(category['category_id'])
    return render_template("post_category.html",
                           category=category, posts=posts)


@app.route("/post/view/<int:post_id>")
def post_view(post_id):
    post = get_post(post_id)
    if not post:
        abort(404)
    category = get_category(post['category_id'])
    return render_template("post_view.html",
                           post=post, category=category)

if __name__ == "__main__":
    app.run(debug=True)