from flask import Flask, jsonify, request
from login_data import encrypt_payload,encrypt_payload_phone,encrypt_payload_clinet_phone
from api import main,main2,main3,main4

app = Flask(__name__)

@app.route('/api/client/version', methods=['GET'])
def get_version():
  
    print(f"[+] Received request from {request.remote_addr} - Headers: {dict(request.headers)}")

   
    response = {
        "Result Type": 1,
        "Data": {
            "version": "1.0.5.2",
            "status": "1",
            "Code": "200"
        }
    }

    return jsonify(response), 200

@app.route('/api/client/login', methods=['POST'])
def client_login():
    # Optional: log request details
    print(f"[+] Received login request from {request.remote_addr}")
    print(f"Headers: {dict(request.headers)}")
    print(f"Body: {request.get_data().decode()}") 


    from login_enc import decrypt_trtools_data 
    from salting import encode_blob
    
    



    

    data = request.get_data().decode()
    result = decrypt_trtools_data(data)
    salt = result['salt']
    print(salt)

    edited_pairs = [
    ["password",   "admin"],                     # change this if you want
    ["email",      "admin"],
    ["auth_code",  salt],
    ["r_status",   "1"],                         # e.g. change "1" -> "2"
    ["device_id",  "73EFBF1C22A09CB2E55253400A4C907D"],
    ["device_name","DESKTOP-GTR9CB7"]            # e.g. change to "HACKBOX"
]
    blob_for_server_check = encode_blob(edited_pairs)

    server_check = main(blob_for_server_check)

    response = encrypt_payload(server_check)
    print(response)




    


    return jsonify(response), 200


@app.route('/api/client/phone/vidpid', methods=['POST'])
def phone_login():
    # Optional: log request details
    print(f"[+] Received login request from {request.remote_addr}")
    print(f"Headers: {dict(request.headers)}")
    print(f"Body: {request.get_data().decode()}") 


    from login_enc import decrypt_trtools_data 
    from salting import encode_blob
   
    



    

    data = request.get_data().decode()
    result = decrypt_trtools_data(data)
    salt = result['salt']
    print(salt)

    edited_pairs = [
    ["password",   "admin"],                     # change this if you want
    ["email",      "admin"],
    ["auth_code",  salt],
    ["r_status",   "1"],                         
    ["device_id",  "73EFBF1C22A09CB2E55253400A4C907D"],
    ["device_name","DESKTOP-GTR9CB7"]           
]
    blob_for_server_check = encode_blob(edited_pairs)

    server_check = main(blob_for_server_check)

    response = encrypt_payload_phone(server_check)
    print(response)




    


    return jsonify(response), 200


@app.route('/api/client/phone/commands', methods=['POST'])
def client_phone():
    # Optional: log request details
    print(f"[+] Received login request from {request.remote_addr}")
    print(f"Headers: {dict(request.headers)}")
    print(f"Body: {request.get_data().decode()}") 

    
    



    

    data = request.get_data().decode()
    print('data:  ',data)
   
    server_check = main2(data)

   
    print('server_check_value :',server_check)
    return jsonify(server_check), 200

@app.route('/api/client/phone/dafile-list', methods=['POST'])
def client_phone_data():
    # Optional: log request details
    print(f"[+] Received login request from {request.remote_addr}")
    print(f"Headers: {dict(request.headers)}")
    print(f"Body: {request.get_data().decode()}") 

    
    



    

    data = request.get_data().decode()
    print('data:  ',data)
   
    server_checks = main3(data)

   
    print('server_check_value :',server_checks)    




    


    return jsonify(server_checks), 200

 

@app.route('/api/client/phone/trfilenew', methods=['POST'])
def client_phone_data_trfilenew():
    # Optional: log request details
    print(f"[+] Received login request from {request.remote_addr}")
    print(f"Headers: {dict(request.headers)}")
    print(f"Body: {request.get_data().decode()}") 

    
    



    

    data = request.get_data().decode()
    print('data:  ',data)
   
    server_checks = main4(data)

   
    print('server_check_value :',server_checks)    

    return jsonify(server_checks), 200





if __name__ == '__main__':
    # Listen on port 80 so requests to http://127.0.0.1/api/client/version work
    app.run(host='0.0.0.0', port=80,debug=True)
