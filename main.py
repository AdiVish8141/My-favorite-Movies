from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField,FloatField
from wtforms.validators import DataRequired
import requests
import os
from typing import Optional
import time
import random


api_key = "825882c4"


class Base(DeclarativeBase):
    pass

# form_for_add_book
class Movie_form(FlaskForm):
    Title = StringField('Title', validators=[DataRequired()])

    

# form for edit view.
class Edit(FlaskForm):
    rating = FloatField('Rating', validators=[DataRequired()])
    review = StringField('Review', validators=[DataRequired()])

db = SQLAlchemy(model_class=Base)
app = Flask(__name__)
app.config['SECRET_KEY'] = '8BYkEfBA6O6donzWlSihBXox7C0sKR6b'
Bootstrap5(app)

# CREATE DB
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///Day 64.db"
app.config['SQLALCHEMY_TRACK_MODIFICATION'] = False
db.init_app(app)

class movies(db.Model):
    __tablename__ = "Movies"
    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    title: Mapped[str] = mapped_column(unique=True)
    year: Mapped[int] = mapped_column()
    rating: Mapped[Optional[float]] = mapped_column(nullable=True)
    description: Mapped[Optional[str]] = mapped_column(nullable=True)
    ranking: Mapped[Optional[int]] = mapped_column(nullable=True)
    review: Mapped[Optional[str]] = mapped_column(nullable=True)
    img_url: Mapped[str] = mapped_column()

# CREATE TABLE
if  not os.path.exists('Day 64.db'):  
    with app.app_context():
        db.create_all()

def search_all():
    with app.app_context():
            movie = db.session.execute(db.select(movies)).scalars().all()
    return movie

@app.route("/")
def home():
    search_result = search_all()
    length = len(search_result)
    return render_template("index.html",movies=search_result,length=length)

@app.route('/add_movie/<value>',methods=["POST","GET"])
def add(value):
    form = Movie_form()
    if form.validate_on_submit():
        title = form.Title.data
        response = requests.get(f"http://www.omdbapi.com/?apikey={api_key}&s={title}")
        list_of_names = response.json()['Search']
        index_for_values = int(value)-1
        title = response.json()['Search'][index_for_values]["Title"]
        year = response.json()['Search'][index_for_values]["Year"]
        img= response.json()['Search'][index_for_values]["Poster"]
        with app.app_context():
            new_book = movies(title=title,year=year,img_url=img)
            db.session.add(new_book)
            db.session.commit()
            return redirect(url_for('update',num=index_for_values))
    return render_template("select.html",movies_name_list=list_of_names)
    return render_template('add.html',form=form)

@app.route('/update_movie<num>',methods=["POST","GET"])
def update(num):
    form = Edit()
    book_id = num
    if form.validate_on_submit():
        rating = form.rating.data
        review = form.review.data
        with app.app_context():
            movie_details_to_update = db.session.execute(db.select(movies).where(movies.id == book_id)).scalar()
            movie_details_to_update.review = review
            movie_details_to_update.rating = rating
            db.session.commit()
        return redirect(url_for('home'))
    return render_template('edit.html',form=form,movies=search_all())

@app.route('/delete<num>')
def delete(num):
    book_id = num
    with app.app_context():
        movie_details_to_delete = db.session.execute(db.select(movies).where(movies.id == book_id)).scalar()
         # or book_to_delete = db.get_or_404(Book, book_id)
        db.session.delete(movie_details_to_delete)
        db.session.commit()
        time.sleep(1)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
