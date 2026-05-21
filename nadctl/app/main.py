#!/usr/bin/env python3

from flask import Flask, request, render_template
from nad import NAD
from config import controls
from services import get_status_blocking, rename


app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':
        
        value = request.form.get('control')
        NAD(command=value)
        status = get_status_blocking()

        return render_template('index.html', message=value, controls=controls, status=status, rename=rename)

    status = get_status_blocking()

    return render_template('index.html', controls=controls, status=status, rename=rename)

if __name__ == '__main__':
    app.run()