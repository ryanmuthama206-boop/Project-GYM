# import flask 
from flask import *
import pymysql
import os

# iintialize the app 
app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/images"

# initialize the app
@app.route("/api/signup" , methods=["POST"]) 

# define signup
def signup() :
    # getting userinformation from the form data
    username =request.form["username"]
    email = request.form["email"]
    password = request.form["password"]
    phone = request.form["phone"]

    # connection to database
    connection = pymysql.connect(user="root" , password="" , database="gymequipment" , host="localhost")

    # define cursor
    cursor = connection.cursor()

    # define sql querry
    sql = "insert into users (username , email , password , phone) values(%s,%s,%s,%s)"

    # define data
    data = (username , email , password , phone)

    # run sql
    cursor.execute(sql , data )

    # save changes
    connection.commit()

    # return response to the user
    return jsonify ({"message" : "signup successfull"})


#signin for the application 
# define route/endpoint
@app.route("/api/signin" , methods =["POST"])

# define signin
def signin() :
    # getting userinformation fromthe form data
    email = request.form["email"]
    password = request.form["password"]

    # connection to database
    connection = pymysql.connect(user ="root" , host="localhost" , password="" ,database="gymequipment")
    
    # define cursor
    cursor =connection.cursor(pymysql.cursors.DictCursor)

    # define sql
    sql = "select * from users where email = %s and password = %s"

    #  define data 
    data = ( email,password)

    # run/execute querry
    cursor . execute(sql , data)

    # check if user exists 
    if cursor.rowcount==0 :
        return jsonify({"message" : "login failed"})
    else :
        # fetch user 
        user = cursor.fetchone()
        return jsonify({"message" : "login successful" , "user" : user})
    

# add products
# define route
@app.route("/api/add_product" , methods = ["POST"])

# define add_products
def add_products () :
    # getproduct information
    name = request.form["name"]
    brand =request.form["brand"]
    category = request.form["category"]
    weight =request.form["weight"]
    price =request.form["price"]
    stock =request.form["stock"]
    photo =request.files["photo"]

    # geting file name
    filename = photo.filename

    # show where images will be saved
    photopath = os.path.join(app.config["UPLOAD_FOLDER"],filename)
    # save the photo
    photo.save(photopath)
    # connection to database
    connection =pymysql.connect(user="root" , database="gymequipment" , host="localhost" , password = "")

    # define cursor 
    cursor = connection.cursor()
    #  define your sql to insert
    sql="insert into gymequipment (name , brand , category, weight , price ,stock , photo) values(%s , %s , %s , %s ,%s ,%s , %s)"

    # define data 
    data = (name , brand , category , weight , price , stock, filename)

    # run sql
    cursor.execute(sql , data)

    # save changes
    connection.commit()

    # return response
    return jsonify ({"message" : "added product successful"})



#fetch/get products
# define route/ endpoint
@app.route("/api/getproducts") 
# define your functions
def getproducts ():
    # connection to database
    connection = pymysql.connect(host="localhost" , user="root" , password="" , database="gymequipment")
    # define cursor 
    cursor = connection.cursor(pymysql.cursors.DictCursor)
    # define sql to select
    sql = "Select * from gymequipment"
    # execute /run query
    cursor.execute(sql)
    #fecth all the products
    allproducts = cursor.fetchall()

    # return all the products 
    return jsonify (allproducts)




# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth
 
@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"
 
        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))
 
        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']
 
        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')
 
        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount": amount,  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }
 
        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }
 
        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL
 
        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})























































# run the application 
app.run(debug=True)