from flask import Flask, request, jsonify
app = Flask(__name__)


@app.route('/calculate', methods=['GET', 'POST'])
def calculate():
    if request.method == 'GET':
        a = request.args.get('a', type=int)
        b = request.args.get('b', type=int)
        op = request.args.get('op')
    else:  # POST请求
        data = request.json if request.is_json else request.form
        a = data.get('a', type=int)
        b = data.get('b', type=int)
        op = data.get('op')
    if not all([a is not None, b is not None, op in ['+', '-', '*', '/']]):
        return jsonify({"status": "error", "msg": "参数错误：需传入整数a、整数b和运算符号op（+/-/*//）"}), 400
    result = None
    if op == '+':
        result = a + b
    elif op == '-':
        result = a - b
    elif op == '*':
        result = a * b
    elif op == '/':
        if b == 0:
            return jsonify({"status": "error", "msg": "除数不能为0"}), 400
        result = a // b
    return jsonify({"status": "success", "result": result})


if __name__ == '__main__':
    app.run()