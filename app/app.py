from flask import Flask, jsonify
import time

app = Flask(__name__)


@app.route('/hello')
def hello():
    return jsonify({"message": "Hello World"})


@app.route('/cpu')
def cpu_task():
    result = 0
    for i in range(10_000_000):
        result += i
    return jsonify({"result": result})


@app.route('/io')
def io_task():
    time.sleep(2)
    return jsonify({"message": "I/O done"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
