from flask import Flask, jsonify
import socket
from datetime import datetime

app = Flask(__name__)


@app.route('/api/v1/details')
def details():
    return jsonify({"Hostname": socket.gethostname(),
                    "IP Address": socket.gethostbyname(socket.gethostname()),
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")})

@app.route('/api/v1/healthz')
def healthz():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run("0.0.0.0", port=5000, debug=True)


#'/api/v1/details'
#'/api/v1/healthz'   
