from flask import Flask, render_template, request
import time

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    list_time = None
    set_time = None
    result = ""

    if request.method == 'POST':
        numbers = list(map(int, request.form['numbers'].split()))
        target = int(request.form['target'])

        start = time.perf_counter()
        found_list = target in numbers
        list_time = time.perf_counter() - start

        number_set = set(numbers)

        start = time.perf_counter()
        found_set = target in number_set
        set_time = time.perf_counter() - start

        result = "Found" if found_list else "Not Found"

    return render_template(
        "index.html",
        list_time=list_time,
        set_time=set_time,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)