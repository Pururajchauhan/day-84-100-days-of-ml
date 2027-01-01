"""
Day 84: Text Preprocessing for NLP
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

# Core Python practice with a small marks dataset.
students = [{"name": "Asha", "marks": 88}, {"name": "Ravi", "marks": 57},
            {"name": "Meera", "marks": 73}, {"name": "Kunal", "marks": 41}]

def grade(marks):
    """Return a grade letter for a mark out of 100."""
    if marks >= 75: return "A"
    if marks >= 60: return "B"
    if marks >= 45: return "C"
    return "D"

passed = [s["name"] for s in students if s["marks"] >= 45]
average = sum(s["marks"] for s in students) / len(students)

print("Topic: Text Preprocessing for NLP")
for s in students:
    print(s["name"], s["marks"], "->", grade(s["marks"]))
print("Passed:", passed)
print("Class average:", round(average, 2))
