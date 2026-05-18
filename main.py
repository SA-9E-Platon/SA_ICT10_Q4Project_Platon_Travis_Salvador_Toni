# main.py

from pyscript import document
import numpy as np
import matplotlib.pyplot as plt

days = []
absences = []

def displaying(e):

    day = document.getElementById('dayOfTheWeek').value

    absence = int(
        document.getElementById('absences').value
    )

    days.append(day)
    absences.append(absence)

    converted_absences = np.array(absences)

    plt.clf()

    plt.plot(
        days,
        converted_absences,
        marker='o'
    )

    plt.title("Weekly Attendance")

    plt.xlabel("Day")

    plt.ylabel("Absences")

    plt.grid()

    plt.show()