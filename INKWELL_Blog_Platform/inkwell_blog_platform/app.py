import os
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app=Flask(__name__)
app.config["SECRET_KEY"]=os.getenv("SECRET_KEY","change-this-secret-key")
app.config["SQLALCHEMY_DATABASE_URI"]=os.getenv("DATABASE_URL","sqlite:///inkwell.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app)

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(40),unique=True,nullable=False)
    email=db.Column(db.String(150),unique=True,nullable=False)
    password_hash=db.Column(db.String(255),nullable=False)
    created_at=db.Column(db.DateTime,default=datetime.utcnow)
    posts=db.relationship("Post",backref="author",cascade="all, delete-orphan")
    comments=db.relationship("Comment",backref="author",cascade="all, delete-orphan")

class Post(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(180),nullable=False)
    excerpt=db.Column(db.String(300),default="")
    content=db.Column(db.Text,nullable=False)
    category=db.Column(db.String(60),default="General")
    cover_image=db.Column(db.String(500),default="")
    created_at=db.Column(db.DateTime,default=datetime.utcnow)
    updated_at=db.Column(db.DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)
    author_id=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    comments=db.relationship("Comment",backref="post",cascade="all, delete-orphan")

class Comment(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    content=db.Column(db.String(1200),nullable=False)
    created_at=db.Column(db.DateTime,default=datetime.utcnow)
    user_id=db.Column(db.Integer,db.ForeignKey("user.id"),nullable=False)
    post_id=db.Column(db.Integer,db.ForeignKey("post.id"),nullable=False)

def user_now():
    return db.session.get(User,session.get("user_id")) if session.get("user_id") else None

def auth(fn):
    @wraps(fn)
    def wrapped(*a,**kw):
        if not user_now(): return jsonify(error="Please sign in to continue."),401
        return fn(*a,**kw)
    return wrapped

def post_data(p):
    return dict(id=p.id,title=p.title,excerpt=p.excerpt,content=p.content,category=p.category,
        cover_image=p.cover_image,author=p.author.username,author_id=p.author_id,
        created_at=p.created_at.strftime("%d %b %Y"),updated_at=p.updated_at.strftime("%d %b %Y"),
        comment_count=len(p.comments))

def comment_data(c):
    return dict(id=c.id,content=c.content,author=c.author.username,user_id=c.user_id,
                created_at=c.created_at.strftime("%d %b %Y, %I:%M %p"))

@app.context_processor
def inject_user(): return {"logged_user":user_now()}

@app.get("/")
def home(): return render_template("index.html")
@app.get("/login")
def login_page(): return render_template("login.html")
@app.get("/register")
def register_page(): return render_template("register.html")
@app.get("/write")
def write_page(): return render_template("write.html") if user_now() else redirect("/login")
@app.get("/edit/<int:pid>")
def edit_page(pid):
    p=db.session.get(Post,pid); u=user_now()
    if not p:return redirect("/")
    if not u:return redirect("/login")
    return render_template("write.html",edit_id=pid) if p.author_id==u.id else redirect(url_for("post_page",pid=pid))
@app.get("/post/<int:pid>")
def post_page(pid):
    return render_template("post.html",post_id=pid) if db.session.get(Post,pid) else redirect("/")

@app.get("/api/me")
def me():
    u=user_now()
    return jsonify(user=dict(id=u.id,username=u.username,email=u.email) if u else None)

@app.post("/api/register")
def register():
    d=request.get_json(silent=True) or {}; name=(d.get("username") or "").strip()
    email=(d.get("email") or "").strip().lower(); password=d.get("password") or ""
    if len(name)<3 or len(name)>40 or " " in name:return jsonify(error="Username must be 3–40 characters with no spaces."),400
    if "@" not in email or len(password)<6:return jsonify(error="Enter a valid email and password of at least 6 characters."),400
    if User.query.filter((User.email==email)|(User.username==name)).first():return jsonify(error="Username or email is already registered."),409
    u=User(username=name,email=email,password_hash=generate_password_hash(password));db.session.add(u);db.session.commit()
    session.clear();session["user_id"]=u.id
    return jsonify(message="Account created.",username=u.username),201

@app.post("/api/login")
def login():
    d=request.get_json(silent=True) or {}; ident=(d.get("identity") or "").strip()
    u=User.query.filter((User.email==ident.lower())|(User.username==ident)).first()
    if not u or not check_password_hash(u.password_hash,d.get("password") or ""):return jsonify(error="Incorrect username/email or password."),401
    session.clear();session["user_id"]=u.id
    return jsonify(message="Signed in.",username=u.username)

@app.post("/api/logout")
def logout():session.clear();return jsonify(message="Signed out.")

@app.get("/api/posts")
def posts():
    q=(request.args.get("q") or "").strip(); cat=(request.args.get("category") or "").strip()
    query=Post.query
    if q:
        like=f"%{q}%";query=query.filter((Post.title.ilike(like))|(Post.excerpt.ilike(like))|(Post.content.ilike(like)))
    if cat and cat!="All":query=query.filter_by(category=cat)
    return jsonify([post_data(p) for p in query.order_by(Post.created_at.desc()).all()])

@app.get("/api/posts/<int:pid>")
def one_post(pid):
    p=db.session.get(Post,pid)
    if not p:return jsonify(error="Post not found."),404
    u=user_now();d=post_data(p);d["comments"]=[comment_data(c) for c in sorted(p.comments,key=lambda x:x.created_at)]
    d["can_edit"]=bool(u and u.id==p.author_id);d["current_user_id"]=u.id if u else None
    return jsonify(d)

@app.post("/api/posts")
@auth
def create_post():
    d=request.get_json(silent=True) or {};title=(d.get("title") or "").strip();body=(d.get("content") or "").strip()
    if not title or len(title)>180 or not body:return jsonify(error="A title and post content are required."),400
    p=Post(title=title,content=body,excerpt=(d.get("excerpt") or body[:180]).strip(),
        category=(d.get("category") or "General").strip()[:60],cover_image=(d.get("cover_image") or "").strip()[:500],author_id=user_now().id)
    db.session.add(p);db.session.commit()
    return jsonify(message="Published.",id=p.id),201

@app.put("/api/posts/<int:pid>")
@auth
def update_post(pid):
    p=db.session.get(Post,pid)
    if not p:return jsonify(error="Post not found."),404
    if p.author_id!=user_now().id:return jsonify(error="You can only edit your own posts."),403
    d=request.get_json(silent=True) or {};title=(d.get("title") or "").strip();body=(d.get("content") or "").strip()
    if not title or len(title)>180 or not body:return jsonify(error="A title and post content are required."),400
    p.title=title;p.content=body;p.excerpt=(d.get("excerpt") or body[:180]).strip()
    p.category=(d.get("category") or "General").strip()[:60];p.cover_image=(d.get("cover_image") or "").strip()[:500]
    p.updated_at=datetime.utcnow();db.session.commit()
    return jsonify(message="Post updated.")

@app.delete("/api/posts/<int:pid>")
@auth
def delete_post(pid):
    p=db.session.get(Post,pid)
    if not p:return jsonify(error="Post not found."),404
    if p.author_id!=user_now().id:return jsonify(error="You can only delete your own posts."),403
    db.session.delete(p);db.session.commit();return jsonify(message="Post deleted.")

@app.post("/api/posts/<int:pid>/comments")
@auth
def add_comment(pid):
    p=db.session.get(Post,pid)
    if not p:return jsonify(error="Post not found."),404
    body=((request.get_json(silent=True) or {}).get("content") or "").strip()
    if not body or len(body)>1200:return jsonify(error="Comment must contain 1–1200 characters."),400
    c=Comment(content=body,user_id=user_now().id,post_id=pid);db.session.add(c);db.session.commit()
    return jsonify(message="Comment added.",comment=comment_data(c)),201

@app.delete("/api/comments/<int:cid>")
@auth
def delete_comment(cid):
    c=db.session.get(Comment,cid)
    if not c:return jsonify(error="Comment not found."),404
    if c.user_id!=user_now().id:return jsonify(error="You can only delete your own comments."),403
    db.session.delete(c);db.session.commit();return jsonify(message="Comment deleted.")

def seed():
    if Post.query.count()==0:
        u=User.query.filter_by(username="editor").first()
        if not u:
            u=User(username="editor",email="editor@inkwell.demo",password_hash=generate_password_hash("Editor@123"))
            db.session.add(u);db.session.flush()
        samples=[
        ("The quiet art of starting again","A small note on fresh starts, creative routines, and giving yourself permission to begin.","Life","https://images.unsplash.com/photo-1455390582262-044cdead277a?w=1200","There is a particular kind of courage in beginning again. Not the loud, cinematic kind, but the quieter decision to open a blank page and try once more.\n\nWe often wait for the perfect moment. But momentum is usually built by taking the first step, then another.\n\nStart small. Write one paragraph. Take one walk. Ask one question. Let the work become clearer as you move through it."),
        ("Designing a life with fewer distractions","Practical thoughts on attention, digital boundaries, and making space for meaningful work.","Productivity","https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=1200","Attention is one of the few resources we spend without noticing. A notification here, a quick tab switch there, and suddenly the day is divided into tiny pieces.\n\nA calmer digital life begins with choosing when and why to use technology. Keep the tools that serve your goals and remove the noise that does not.\n\nThe goal is not perfect focus. It is to make your attention more intentional."),
        ("Why every good idea needs a notebook","A notebook can become a home for observations, questions, and the beginnings of something bigger.","Creativity","https://images.unsplash.com/photo-1517842645767-c639042777db?w=1200","Ideas are not always convenient. They show up while travelling, talking, waiting, or doing something unrelated. A notebook gives those thoughts somewhere to land.\n\nIt does not need to be beautiful or organized. Capture a sentence, sketch a shape, or write down a question.\n\nOver time, these fragments start speaking to one another. Keep a notebook. Let it be a workshop, not a performance.")]
        for title,excerpt,cat,img,body in samples:
            db.session.add(Post(title=title,excerpt=excerpt,category=cat,cover_image=img,content=body,author_id=u.id))
    db.session.commit()

with app.app_context():
    db.create_all();seed()
if __name__=="__main__":app.run(debug=os.getenv("FLASK_DEBUG","1")=="1")
