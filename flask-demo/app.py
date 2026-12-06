"""
Flask demo.
"""
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def hello():
    return """
    <h1>Hello Flask!</h1>
    <h2> fjdksfhjkds </h2>
    first row<br>
    second row
    """

@app.route("/greet/<user_name>")
def greet(user_name):
    return f"Hello {user_name}!"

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


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)

