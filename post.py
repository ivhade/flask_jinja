import requests
from flask import Flask, render_template


class Post:

    def __init__(self):
        self.app = Flask(__name__)
        self.app.config['SERVER_NAME'] = "localhost:5000"
        self.call_function()
        self.post_ite()
        self.app.run()

    def call_function(self):
        @self.app.route("/")
        def home():
            return render_template("index.html")

        return home

    def post_ite(self):
        @self.app.route("/post")
        def post():
            response_blog = requests.get("https://api.npoint.io/914c348426030d7f5cd6")
            post1 = response_blog.json()
            return render_template("post.html", p=post1)

        return post


if __name__ == "__main__":
    post = Post()
    post.call_function()
    post.post_ite()
