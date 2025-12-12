# INET 4031 Intro to Systems
#
# Project: Geometry Calculator Web App
#
# Sample Code for the Python Flask Web App Implementation
# of the Geometry Calculator
#
# Author: Joe Axberg
# Orig Date: 3/31/2022
# Mod Date: 12/30/2023
# Mod Date: 12/31/2024

# imports
from flask import Flask, request, render_template, redirect, url_for
import cylinder          # cylinder calculator
import sphere            # sphere calculator

# flask plumbing
app = Flask(__name__)


# flask route for the index aka 'home' page
# uses html template for user selection
@app.route("/", methods=["GET", "POST"])
def mainForm():
    if request.method == "POST":
        sphere_sel = request.form.get("sphere")
        cylinder_sel = request.form.get("cylinder")

        print("Selection was: ", sphere_sel, cylinder_sel)  # debug

        if sphere_sel == "on":
            print("User selected sphere")
            # go to the sphere form route
            return redirect(url_for("sphereForm"))

        elif cylinder_sel == "on":
            print("User selected cylinder")
            # go to the cylinder form route
            return redirect(url_for("cylinderForm"))

    # first time loading the page (GET)
    return render_template("index.html")


# flask route for the cylinder calculations page
@app.route("/cylinder", methods=["GET", "POST"])
def cylinderForm():
    if request.method == "POST":
        # getting input with name = rad in HTML form
        radius = request.form.get("rad")
        # getting input with name = hgt in HTML form
        height = request.form.get("hgt")

        vol = cylinder.volume(int(radius), int(height))

        return (
            "User entered: Radius "
            + str(radius)
            + " and Height: "
            + str(height)
            + ". The Volume is: "
            + str(vol)
        )

    return render_template("cylinder.html")


# flask route for the sphere calculations page
# the student needs to complete the code in sphere.py,
# write a unit test for sphere.py and add a sphere.html template
# to the ./templates folder
@app.route("/sphere", methods=["GET", "POST"])
def sphereForm():
    if request.method == "POST":
        # getting input with name = rad in HTML form
        radius = request.form.get("rad")

        vol = sphere.volume(int(radius))

        return (
            "User entered Radius: "
            + str(radius)
            + ". The Volume is: "
            + str(vol)
        )

    # first time we hit /sphere just show the form
    return render_template("sphere.html")


# more code here for more calculators: cube, etc.

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

