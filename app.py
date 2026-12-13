from flask import Flask,render_template,request,redirect
import sqlite3


def connect_db():
    my_db = sqlite3.connect('example.db')
    cursor = my_db.cursor()
# cursor.execute('''CREATE TABLE IF NOT EXISTS  misali(
# ID INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,surname TEXT NOT NULL, age INTEGER NOT NULL)''')

def add_person(name, surname, age):
    cursor = connect_db()
    cursor.execute("INSERT INTO misali (name, surname, age) VALUES (?, ?, ?)", (name, surname, age))
    cursor.comit()
    

app = Flask(__name__)

@app.route('/')
def homepage():
    return render_template('/homepage.html')

@app.route('/about')
def about():
    datas = ['Timur','Nurik','Aydos']
    return render_template('about.html',datas=datas)

@app.route('/add_person',methods=['GET','POST'])
def add_pr():
    if request.method == 'POST':
         name = request.form.get('name')
         surname = request.form.get('surname')
         age = request.form.get('age')
         return redirect('/')    
    return render_template('add.html')
       



if  __name__=='__main__':
    app.run(debug=True)