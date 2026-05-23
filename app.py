from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# เชื่อมต่อ database
def get_db_connection():

    conn = sqlite3.connect('orchard (1).db')
    conn.row_factory = sqlite3.Row

    return conn

# หน้าแรก
@app.route('/')
def fruitmenu():

    conn = get_db_connection()

    fruits = conn.execute("""

        SELECT fruits.f_id,
               fruits.fruit,
               fruits.stock,
               orchard_owner.or_ow_name

        FROM fruits

        JOIN orchard_owner
        ON fruits.or_ow_id = orchard_owner.or_ow_id

    """).fetchall()

    conn.close()

    return render_template(
        'fruitmenu.html',
        fruits=fruits
    )

# เพิ่มสินค้า
@app.route('/append', methods=['GET', 'POST'])
def append():

    conn = get_db_connection()

    owners = conn.execute(
        "SELECT * FROM orchard_owner"
    ).fetchall()

    if request.method == 'POST':

        fruit = request.form['fruit']
        stock = request.form['stock']
        owner = request.form['owner']

        conn.execute("""

            INSERT INTO fruits
            (fruit, stock, or_ow_id)

            VALUES (?, ?, ?)

        """, (fruit, stock, owner))

        conn.commit()
        conn.close()

        return redirect('/')

    conn.close()

    return render_template(
        'append.html',
        owners=owners
    )

# แก้ไขสินค้า
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    conn = get_db_connection()

    fruit = conn.execute(
        "SELECT * FROM fruits WHERE f_id = ?",
        (id,)
    ).fetchone()

    owners = conn.execute(
        "SELECT * FROM orchard_owner"
    ).fetchall()

    if request.method == 'POST':

        fruit_name = request.form['fruit']
        stock = request.form['stock']
        owner = request.form['owner']

        conn.execute("""

            UPDATE fruits

            SET fruit = ?,
                stock = ?,
                or_ow_id = ?

            WHERE f_id = ?

        """, (fruit_name, stock, owner, id))

        conn.commit()
        conn.close()

        return redirect('/')

    conn.close()

    return render_template(
        'edit.html',
        fruit=fruit,
        owners=owners
    )

# ลบสินค้า
@app.route('/delete/<int:id>')
def delete(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM fruits WHERE f_id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)