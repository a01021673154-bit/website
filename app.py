import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

posts = []

post_id = 1

FILE_NAME = "posts.json"
def load_posts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_posts():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(posts, file, ensure_ascii=False, indent=4)

posts = load_posts()

if posts:
    post_id = max(post["id"] for post in posts) + 1

else:
    post_id = 1

@app.route("/")
def index():
    keyword = request.args.get("keyword", "")
    if keyword:
        search_posts = []

        for post in posts:
            if keyword in post["title"] or keyword in post["content"]:
                search_posts.append(post)

        return render_template("index.html", posts=search_posts, keyword=keyword)

    return render_template("index.html", posts=posts)

@app.route("/write", methods=["GET", "POST"])
def write():
    global post_id

    if request.method == "POST":
        title = request.form["title"]
        writer = request.form["writer"]
        content = request.form["content"]

        if title == "" or writer =="" or content=="":
            return "제목, 작성자, 내용을 모두 입력하세요"

        post = {
            "id" : post_id,
            "title" : title,
            "writer" : writer,
            "content" : content
        }

        posts.append(post)
        post_id += 1

        save_posts()

        return redirect(url_for("index"))

    return render_template("write.html")

@app.route("/post/<int:id>")
def detail(id):
    for post in posts:
        if post["id"] == id:
            return render_template("detail.html", post=post)

    return "게시물이 없습니다"

@app.route("/delete/<int:id>")
def delete(id):
    for post in posts:
        if post["id"] == id:
            posts.remove(post)

            save_posts()

            break

    return redirect(url_for("index"))

@app.route("/edit/<int:id>",methods=["GET", "POST"])
def edit(id):
    for post in posts:
        if post["id"] == id:

            if request.method == "POST":
                title = request.form["title"]
                writer = request.form["writer"]
                content = request.form["content"]

                post["title"] = title
                post["writer"] = writer
                post["content"] = content

                save_posts()

                return redirect(url_for("detail", id=id))

            return render_template("edit.html", post=post)

        return "게시글을 찾을 수 없습니다."

if __name__ == "__main__":
    app.run(debug=True)