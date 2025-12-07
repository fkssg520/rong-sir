# 导入核心工具（小白不用改）
from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/', methods=['GET'])
def simple_response():
    # 固定返回JSON数据，浏览器能直接显示
    return jsonify({
        "状态": "成功",
        "提示": "浏览器访问成功啦！",
        "数据": "这是最简单的接口返回内容"
    })
# 启动服务：端口5000，调试模式开启（改代码不用重启）
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)