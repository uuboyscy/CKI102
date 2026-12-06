"""
Flask demo.
"""
from flask import Flask, jsonify, render_template, request

from db_helper import get_all_staff, insert_staff

app = Flask(__name__)

@app.route("/")
def hello():
    return """
    <h1>Hello Flask!</h1>
    <h2> fjdksfhjkds </h2>
    first row<br>
    second row
    <img src="/static/img/uuboyimage.svg">
    """

@app.route("/greet/<user_name>")
def greet(user_name):
    return f"Hello {user_name}!"

@app.route("/greet_tmpl/<user_name>")
def greet_tmpl(user_name):
    return render_template(
        "greet.html",
        username=user_name,
    )

# GET /api/emp_info/<int:dep_id>/<str:name>
@app.route("/api/emp_info/<int:dep_id>/<string:name>")
def get_emp(dep_id, name):
    sql = f"""
    select
        emp_name,
        emp_id,
        dep_id,
        gender
    from emp
    where dep_id = '{dep_id}'
    and name = '{name}'
    """
    # result = query(sql)
    return {
        "emp_name": name,
        "emp_id": 123321,
        "dep_id": dep_id,
        "gender": "M",
    }

# GET /hello_get?name=Allen&age=22
@app.route("/hello_get")
def hello_get():
    name = request.args.get("name")
    age = request.args.get("age")
    if not name:
        return "Who are you?"
    if not age:
        return f"Hello {name}. How old are you?"
    return f"Hello {name}, you are {age} years old."

@app.route("/hello_post", methods=["GET", "POST"])
def hello_post():
    html = """
    <form method="POST">
        <label for="name">Name:</label><br>
        <input type="text" id="name" name="name" required><br><br>

        <label for="password">Password:</label><br>
        <input type="password" id="password" name="password" required><br><br>

        <button type="submit">Submit</button>
    </form>
    """
    if request.method == "POST":
        name = request.form.get("name")
        password = request.form.get("password")
        html += f"""
        Hello {name}. Your password is {password}
        """
    return html

@app.route("/hello_post_tmpl", methods=["GET", "POST"])
def hello_post_tmpl():
    name = request.form.get("name")
    password = request.form.get("password")

    return render_template(
        "hello_post.html",
        request_method = request.method,
        name=name,
        password=password,
    )

@app.route("/api/get_staff", methods=["GET"])
def api_get_staff():
    try:
        staff_list = get_all_staff()
        return jsonify({
            "status": "success",
            "count": len(staff_list),
            "data": staff_list
        }), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route("/api/add_staff", methods=["POST"])
def api_add_staff():
    # 1. 取得前端傳來的 JSON 資料
    data = request.get_json(silent=True)
    if not data:
        return jsonify({
            "status": "error",
            "message": "請提供有效的 JSON 格式資料 (Content-Type: application/json)"
        }), 400

    # 2. 驗證資料表中的 NOT NULL 必填欄位
    required_fields = ["ID", "Name", "DeptId"]
    missing_fields = [field for field in required_fields if not data.get(field)]
    if missing_fields:
        return jsonify({
            "status": "error",
            "message": f"缺少必填欄位: {', '.join(missing_fields)}"
        }), 400

    # 3. 寫入資料庫
    try:
        insert_staff(data)
        return jsonify({
            "status": "success",
            "message": "員工資料新增成功",
            "data": data
        }), 201
    except ValueError as ve:
        return jsonify({
            "status": "error",
            "message": str(ve)
        }), 409  # 409 Conflict 代表資料衝突 (如 ID 重複)
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)

