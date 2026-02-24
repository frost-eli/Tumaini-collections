# flask 
from flask import * 
import pymysql
# create flask app
app = Flask(__name__)
@app.route('/api/signup',methods=['POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        phone = request.form['phone']
        # establishing connection
        connection = pymysql.connect(host='localhost', user='root', password='', database='Elijah_Fungo')
        cursor = connection.cursor()
        
        # sql command to insert users
        sql = 'INSERT INTO `users`(`username`,`email`,`password`,`phone`)VALUES(%s,%s,%s,%s)'
        data = (username,email,password,phone)

        # executing the sql command
        cursor.execute(sql,data)
        # saving the data
        connection.commit()
    
    return jsonify({"success":"Thank you for joining"})





if __name__ == '__main__':
    app.run(debug=True)


