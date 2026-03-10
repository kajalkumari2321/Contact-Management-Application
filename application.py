from flask import Flask, render_template, request, redirect
import sqlite3

application = Flask(__name__)

# Database connection
def get_db():
    conn = sqlite3.connect('contacts.db')
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the contacts table if it doesn't exist."""
    conn = sqlite3.connect('contacts.db')
    conn.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name TEXT,
        address TEXT,
        email TEXT,
        phone TEXT
    )
    """)
    conn.commit()
    conn.close()


# Home page (Read Contacts)
@application.route('/')
def index():
    # redirect root to the main home view
    return redirect('/home')

@application.route('/home', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # Handle add contact from the form in home.html
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        address = request.form['address']
        email = request.form['email']
        phone = request.form['phone']

        conn = get_db()
        conn.execute(
        'INSERT INTO contacts (first_name,last_name,address,email,phone) VALUES (?,?,?,?,?)',
        (first_name,last_name,address,email,phone)
        )
        conn.commit()
        conn.close()

        return redirect('/home')

    conn = get_db()
    contacts = conn.execute('SELECT * FROM contacts').fetchall()
    conn.close()
    return render_template('home.html', contacts=contacts)


# Add Contact (Create)
# route uses "/add" to match the link in home.html and the template file name

@application.route('/add', methods=['GET', 'POST'])
def add_contact():

    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        address = request.form['address']
        email = request.form['email']
        phone = request.form['phone']

        conn = get_db()
        conn.execute(
        'INSERT INTO contacts (first_name,last_name,address,email,phone) VALUES (?,?,?,?,?)',
        (first_name,last_name,address,email,phone)
        )
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('add.html')
    # render the actual template file that exists
    return render_template('add.html')


# Edit Contact (Update)
@application.route('/edit/<int:id>', methods=['GET','POST'])
def edit_contact(id):

    conn = get_db()
    contact = conn.execute('SELECT * FROM contacts WHERE id=?',(id,)).fetchone()

    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        address = request.form['address']
        email = request.form['email']
        phone = request.form['phone']

        conn.execute(
        'UPDATE contacts SET first_name=?,last_name=?,address=?,email=?,phone=? WHERE id=?',
        (first_name,last_name,address,email,phone,id)
        )
        conn.commit()
        conn.close()

        return redirect('/home')

    conn.close()
    # use the existing template name with correct casing
    return render_template('Edit.html', contact=contact)


# Delete Contact
@application.route('/delete/<int:id>', methods=['POST'])
def delete_contact(id):

    conn = get_db()
    conn.execute('DELETE FROM contacts WHERE id=?',(id,))
    conn.commit()
    conn.close()

    return redirect('/home')


if __name__ == '__main__':
    # create database table if missing
    init_db()
    application.run(debug=True)