"""
PyQuiz — Python Programming Quiz
==================================
Test your Python knowledge with 20 random questions.
Categories: Basics, Data Types, Functions, OOP, Libraries.
Features: scoring, feedback, high score leaderboard.
"""

import streamlit as st
import random
import json
import os
from datetime import datetime

# ─────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="PyQuiz — Python Quiz",
    page_icon="🐍",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500&family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background: #0d1117;
    color: #e6edf3;
}

.hero {
    text-align: center;
    padding: 24px 0 8px 0;
}
.hero-title {
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(135deg, #3fb950, #58a6ff, #f78166);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -1px;
}
.hero-sub { font-size: 0.9rem; color: #484f58; margin-top: 4px; }

.question-card {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 24px;
    margin: 16px 0;
}
.q-category {
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #484f58;
    margin-bottom: 8px;
}
.q-text {
    font-size: 1.1rem;
    font-weight: 600;
    color: #e6edf3;
    margin-bottom: 12px;
    line-height: 1.5;
}
.code-block {
    background: #0d1117;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 12px 16px;
    font-family: 'Fira Code', monospace;
    font-size: 0.85rem;
    color: #e6edf3;
    margin: 10px 0;
    white-space: pre;
    overflow-x: auto;
}

.diff-easy {
    background: #0d2e1a; color: #3fb950;
    border: 1px solid #3fb95033;
    border-radius: 99px; padding: 2px 10px;
    font-size: 0.7rem; font-weight: 600;
}
.diff-medium {
    background: #2e1f0d; color: #d29922;
    border: 1px solid #d2992233;
    border-radius: 99px; padding: 2px 10px;
    font-size: 0.7rem; font-weight: 600;
}
.diff-hard {
    background: #2e0d0d; color: #f78166;
    border: 1px solid #f7816633;
    border-radius: 99px; padding: 2px 10px;
    font-size: 0.7rem; font-weight: 600;
}

.correct-box {
    background: #0d2e1a;
    border-left: 3px solid #3fb950;
    border-radius: 0 8px 8px 0;
    padding: 12px 16px;
    color: #3fb950;
    font-size: 0.9rem;
    margin: 8px 0;
}
.wrong-box {
    background: #2e0d0d;
    border-left: 3px solid #f78166;
    border-radius: 0 8px 8px 0;
    padding: 12px 16px;
    color: #f78166;
    font-size: 0.9rem;
    margin: 8px 0;
}
.explanation {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 12px 16px;
    color: #8b949e;
    font-size: 0.85rem;
    margin: 8px 0;
    font-family: 'Inter', sans-serif;
}

.score-card {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 24px;
    text-align: center;
    margin: 16px 0;
}
.big-score {
    font-size: 4rem;
    font-weight: 800;
    background: linear-gradient(135deg, #3fb950, #58a6ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.lb-row {
    display: flex;
    align-items: center;
    padding: 10px 0;
    border-bottom: 1px solid #21262d;
    font-size: 0.9rem;
}
.lb-row:last-child { border-bottom: none; }
.lb-rank { color: #484f58; min-width: 32px; font-weight: 600; }
.lb-name { flex: 1; color: #e6edf3; }
.lb-score { color: #58a6ff; font-weight: 600; }

.progress-text { color: #484f58; font-size: 0.85rem; text-align: center; }

.stButton > button {
    background: #161b22 !important;
    border: 1px solid #30363d !important;
    color: #e6edf3 !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
}
.stButton > button:hover {
    border-color: #58a6ff !important;
    color: #58a6ff !important;
}

#MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Question Bank
# ─────────────────────────────────────────────
ALL_QUESTIONS = [
    # ── BASICS ──────────────────────────────────────────────────────────────
    {"category":"Basics","difficulty":"easy","question":"What is the output of print(type(42))?","code":"print(type(42))","options":["<class 'float'>","<class 'int'>","<class 'str'>","<class 'num'>"],"answer":1,"explanation":"42 is an integer literal. type() returns the class of the object."},
    {"category":"Basics","difficulty":"easy","question":"Which keyword is used to define a function in Python?","code":"","options":["function","define","def","func"],"answer":2,"explanation":"'def' is used to define a function in Python. Example: def my_func():"},
    {"category":"Basics","difficulty":"easy","question":"What does len('hello') return?","code":"len('hello')","options":["4","5","6","Error"],"answer":1,"explanation":"'hello' has 5 characters, so len() returns 5."},
    {"category":"Basics","difficulty":"easy","question":"What is the correct way to create a comment in Python?","code":"","options":["// This is a comment","/* comment */","# This is a comment","-- comment"],"answer":2,"explanation":"Python uses # for single-line comments. No /* */ or // like other languages."},
    {"category":"Basics","difficulty":"easy","question":"What does this print?\nx = 5\ny = 2\nprint(x // y)","code":"x = 5\ny = 2\nprint(x // y)","options":["2.5","2","3","1"],"answer":1,"explanation":"// is floor division — it divides and rounds down. 5 // 2 = 2."},
    {"category":"Basics","difficulty":"easy","question":"What is the output of print(10 % 3)?","code":"print(10 % 3)","options":["3","1","0","3.33"],"answer":1,"explanation":"% is the modulo operator — returns the remainder. 10 % 3 = 1."},
    {"category":"Basics","difficulty":"easy","question":"Which of these is a valid variable name in Python?","code":"","options":["2variable","my-var","_myvar","my var"],"answer":2,"explanation":"Variable names can start with a letter or underscore. No spaces or hyphens."},
    {"category":"Basics","difficulty":"easy","question":"What does print(2 ** 3) output?","code":"print(2 ** 3)","options":["6","8","9","Error"],"answer":1,"explanation":"** is the exponentiation operator. 2 ** 3 = 2³ = 8."},
    {"category":"Basics","difficulty":"medium","question":"What is the output?\nx = [1, 2, 3]\nprint(x[-1])","code":"x = [1, 2, 3]\nprint(x[-1])","options":["1","2","3","Error"],"answer":2,"explanation":"Negative indexing in Python starts from the end. x[-1] returns the last element, which is 3."},
    {"category":"Basics","difficulty":"medium","question":"What does this return?\nprint(bool(0))","code":"print(bool(0))","options":["True","False","0","Error"],"answer":1,"explanation":"0, empty strings, empty lists, and None are all falsy in Python. bool(0) = False."},
    {"category":"Basics","difficulty":"medium","question":"What is the output?\nprint('Python' * 2)","code":"print('Python' * 2)","options":["PythonPython","Python2","Python Python","Error"],"answer":0,"explanation":"String multiplication repeats the string. 'Python' * 2 = 'PythonPython'."},
    {"category":"Basics","difficulty":"medium","question":"What keyword is used to exit a loop early?","code":"","options":["exit","stop","break","end"],"answer":2,"explanation":"'break' exits a loop immediately. 'continue' skips to the next iteration."},
    {"category":"Basics","difficulty":"medium","question":"What is the output?\nfor i in range(3):\n    print(i)","code":"for i in range(3):\n    print(i)","options":["1 2 3","0 1 2 3","0 1 2","1 2"],"answer":2,"explanation":"range(3) generates 0, 1, 2. It starts at 0 and excludes the end value."},
    {"category":"Basics","difficulty":"hard","question":"What is the output?\nx = 'hello'\nprint(x[1:3])","code":"x = 'hello'\nprint(x[1:3])","options":["hel","el","ell","he"],"answer":1,"explanation":"Slicing [1:3] returns characters from index 1 up to (not including) index 3: 'el'."},
    {"category":"Basics","difficulty":"hard","question":"What is the output?\nprint(list(range(2, 10, 3)))","code":"print(list(range(2, 10, 3)))","options":["[2, 5, 8]","[2, 4, 6, 8]","[2, 5, 8, 11]","[3, 6, 9]"],"answer":0,"explanation":"range(start, stop, step): starts at 2, steps by 3: 2, 5, 8. Stops before 10."},
    {"category":"Basics","difficulty":"hard","question":"What does this print?\nx = 5\nprint(f'Value is {x * 2}')","code":"x = 5\nprint(f'Value is {x * 2}')","options":["Value is x * 2","Value is {x * 2}","Value is 10","Error"],"answer":2,"explanation":"f-strings evaluate expressions inside {}. x * 2 = 10, so output is 'Value is 10'."},

    # ── DATA TYPES ──────────────────────────────────────────────────────────
    {"category":"Data Types","difficulty":"easy","question":"Which data type is immutable in Python?","code":"","options":["List","Dictionary","Tuple","Set"],"answer":2,"explanation":"Tuples are immutable — you cannot change their elements after creation. Lists, dicts, and sets are mutable."},
    {"category":"Data Types","difficulty":"easy","question":"What is the output?\nprint(type([1, 2, 3]))","code":"print(type([1, 2, 3]))","options":["<class 'tuple'>","<class 'array'>","<class 'list'>","<class 'set'>"],"answer":2,"explanation":"[1, 2, 3] uses square brackets, which creates a list in Python."},
    {"category":"Data Types","difficulty":"easy","question":"How do you create an empty dictionary?","code":"","options":["dict = []","dict = ()","dict = {}","dict = set()"],"answer":2,"explanation":"{} creates an empty dictionary. set() creates an empty set (not {}, which is a dict)."},
    {"category":"Data Types","difficulty":"medium","question":"What is the output?\nx = {1, 2, 2, 3}\nprint(len(x))","code":"x = {1, 2, 2, 3}\nprint(len(x))","options":["4","3","2","Error"],"answer":1,"explanation":"Sets don't allow duplicates. {1, 2, 2, 3} becomes {1, 2, 3}, so len = 3."},
    {"category":"Data Types","difficulty":"medium","question":"What does this return?\nx = (1, 2, 3)\nprint(x[1])","code":"x = (1, 2, 3)\nprint(x[1])","options":["1","2","3","Error"],"answer":1,"explanation":"Tuples support indexing. x[1] returns the element at index 1, which is 2."},
    {"category":"Data Types","difficulty":"medium","question":"What is the output?\nd = {'a': 1, 'b': 2}\nprint(d.get('c', 0))","code":"d = {'a': 1, 'b': 2}\nprint(d.get('c', 0))","options":["None","Error","KeyError","0"],"answer":3,"explanation":"dict.get(key, default) returns the default value if key doesn't exist. 'c' not in d, so returns 0."},
    {"category":"Data Types","difficulty":"medium","question":"What does list.append() do?","code":"","options":["Adds item at beginning","Removes last item","Adds item at end","Sorts the list"],"answer":2,"explanation":"append() adds an element to the END of a list. Use insert(0, item) to add at the beginning."},
    {"category":"Data Types","difficulty":"hard","question":"What is the output?\nx = [1, 2, 3]\ny = x\ny.append(4)\nprint(x)","code":"x = [1, 2, 3]\ny = x\ny.append(4)\nprint(x)","options":["[1, 2, 3]","[1, 2, 3, 4]","Error","[4, 1, 2, 3]"],"answer":1,"explanation":"y = x doesn't copy the list — both variables point to the same object. Modifying y also modifies x."},
    {"category":"Data Types","difficulty":"hard","question":"What is the output?\nprint('a' in {'a': 1, 'b': 2})","code":"print('a' in {'a': 1, 'b': 2})","options":["True","False","1","Error"],"answer":0,"explanation":"'in' checks for keys in a dictionary. 'a' is a key, so it returns True."},
    {"category":"Data Types","difficulty":"hard","question":"What does this output?\nx = [1, 2, 3, 4, 5]\nprint(x[::2])","code":"x = [1, 2, 3, 4, 5]\nprint(x[::2])","options":["[1, 3, 5]","[2, 4]","[1, 2, 3]","[5, 3, 1]"],"answer":0,"explanation":"[::2] slices with step 2, starting from the beginning: indices 0, 2, 4 → [1, 3, 5]."},

    # ── FUNCTIONS ───────────────────────────────────────────────────────────
    {"category":"Functions","difficulty":"easy","question":"What does a function return if no return statement?","code":"","options":["0","Empty string","None","Error"],"answer":2,"explanation":"Python functions return None implicitly if there's no return statement."},
    {"category":"Functions","difficulty":"easy","question":"What is a lambda function?","code":"","options":["A function in a class","A recursive function","An anonymous one-line function","A built-in function"],"answer":2,"explanation":"Lambda creates small anonymous functions: lambda x: x * 2 is equivalent to def f(x): return x * 2."},
    {"category":"Functions","difficulty":"medium","question":"What is the output?\ndef add(a, b=5):\n    return a + b\nprint(add(3))","code":"def add(a, b=5):\n    return a + b\nprint(add(3))","options":["3","5","8","Error"],"answer":2,"explanation":"b has a default value of 5. add(3) uses a=3 and default b=5. 3 + 5 = 8."},
    {"category":"Functions","difficulty":"medium","question":"What does *args allow in a function?","code":"","options":["Only keyword arguments","Variable number of positional arguments","Only one argument","Named arguments"],"answer":1,"explanation":"*args allows a function to accept any number of positional arguments as a tuple."},
    {"category":"Functions","difficulty":"medium","question":"What is the output?\nresult = list(map(lambda x: x**2, [1, 2, 3]))\nprint(result)","code":"result = list(map(lambda x: x**2, [1, 2, 3]))\nprint(result)","options":["[1, 4, 9]","[1, 2, 3]","[2, 4, 6]","Error"],"answer":0,"explanation":"map() applies the lambda to each element. x**2 squares each: 1→1, 2→4, 3→9."},
    {"category":"Functions","difficulty":"hard","question":"What is the output?\ndef counter():\n    count = 0\n    def inc():\n        nonlocal count\n        count += 1\n        return count\n    return inc\nc = counter()\nprint(c(), c())","code":"def counter():\n    count = 0\n    def inc():\n        nonlocal count\n        count += 1\n        return count\n    return inc\nc = counter()\nprint(c(), c())","options":["0 1","1 1","1 2","Error"],"answer":2,"explanation":"nonlocal allows inner function to modify outer variable. c() increments count each call: 1, then 2."},
    {"category":"Functions","difficulty":"hard","question":"What does a list comprehension do?","code":"[x*2 for x in range(5)]","options":["Creates a generator","Creates a new list using a loop expression","Filters a list","Sorts a list"],"answer":1,"explanation":"List comprehension creates a new list by applying an expression to each item. [x*2 for x in range(5)] = [0, 2, 4, 6, 8]."},
    {"category":"Functions","difficulty":"hard","question":"What is the output?\nprint(list(filter(lambda x: x > 2, [1, 2, 3, 4])))","code":"print(list(filter(lambda x: x > 2, [1, 2, 3, 4])))","options":["[1, 2]","[3, 4]","[2, 3, 4]","[1, 2, 3, 4]"],"answer":1,"explanation":"filter() keeps only elements where the lambda returns True. x > 2 is True for 3 and 4."},

    # ── OOP ─────────────────────────────────────────────────────────────────
    {"category":"OOP","difficulty":"easy","question":"What keyword is used to define a class in Python?","code":"","options":["object","struct","class","type"],"answer":2,"explanation":"'class' keyword defines a class in Python. Example: class MyClass:"},
    {"category":"OOP","difficulty":"easy","question":"What is __init__ in Python?","code":"","options":["A destructor","A constructor method","A static method","A class variable"],"answer":1,"explanation":"__init__ is the constructor method — called automatically when a new object is created."},
    {"category":"OOP","difficulty":"medium","question":"What does 'self' refer to in a class method?","code":"","options":["The class itself","The parent class","The current instance","A global variable"],"answer":2,"explanation":"'self' refers to the current instance of the class. It's passed automatically as the first argument."},
    {"category":"OOP","difficulty":"medium","question":"What is inheritance in Python?","code":"","options":["Copying a class","A class acquiring properties of another class","Creating multiple objects","Hiding class data"],"answer":1,"explanation":"Inheritance allows a class to acquire attributes and methods from a parent class using class Child(Parent)."},
    {"category":"OOP","difficulty":"medium","question":"What does this output?\nclass Dog:\n    def speak(self):\n        return 'Woof'\nd = Dog()\nprint(d.speak())","code":"class Dog:\n    def speak(self):\n        return 'Woof'\nd = Dog()\nprint(d.speak())","options":["speak","Woof","Dog","Error"],"answer":1,"explanation":"d.speak() calls the speak method on the Dog instance, which returns 'Woof'."},
    {"category":"OOP","difficulty":"hard","question":"What is encapsulation?","code":"","options":["Inheriting from parent","Hiding internal data using private attributes","Using multiple classes","Overriding methods"],"answer":1,"explanation":"Encapsulation hides internal implementation details. In Python, use _ (protected) or __ (private) prefix."},
    {"category":"OOP","difficulty":"hard","question":"What is a @staticmethod?","code":"","options":["A method that modifies class state","A method that doesn't need self or cls","A method only for subclasses","A method that runs at startup"],"answer":1,"explanation":"@staticmethod defines a method that doesn't receive self or cls — it belongs to the class but doesn't access instance/class data."},

    # ── LIBRARIES ───────────────────────────────────────────────────────────
    {"category":"Libraries","difficulty":"easy","question":"Which library is used for data manipulation in Python?","code":"","options":["NumPy","Matplotlib","Pandas","Scikit-learn"],"answer":2,"explanation":"Pandas is the go-to library for data manipulation with DataFrames and Series."},
    {"category":"Libraries","difficulty":"easy","question":"What does import numpy as np do?","code":"import numpy as np","options":["Installs numpy","Imports numpy with alias 'np'","Creates a numpy file","Removes numpy"],"answer":1,"explanation":"'import ... as' imports a library with a shorter alias. np is the conventional alias for numpy."},
    {"category":"Libraries","difficulty":"medium","question":"What does np.array([1,2,3]).shape return?","code":"np.array([1,2,3]).shape","options":["3","(3,)","[3]","(1,3)"],"answer":1,"explanation":"shape returns a tuple of dimensions. A 1D array of 3 elements has shape (3,)."},
    {"category":"Libraries","difficulty":"medium","question":"What library is used for machine learning in Python?","code":"","options":["Pandas","Flask","Scikit-learn","Requests"],"answer":2,"explanation":"Scikit-learn (sklearn) is the most popular ML library for classical machine learning algorithms."},
    {"category":"Libraries","difficulty":"medium","question":"What does requests.get(url) do?","code":"","options":["Downloads a file","Sends a GET HTTP request","Opens a browser","Creates a server"],"answer":1,"explanation":"requests.get() sends an HTTP GET request to a URL and returns a Response object."},
    {"category":"Libraries","difficulty":"hard","question":"What does pd.DataFrame.groupby() do?","code":"","options":["Sorts the DataFrame","Groups rows by a column for aggregation","Filters rows","Merges two DataFrames"],"answer":1,"explanation":"groupby() groups rows by column values, then you can apply aggregation functions like sum(), mean()."},
    {"category":"Libraries","difficulty":"hard","question":"What is the purpose of Matplotlib?","code":"","options":["Web scraping","Data visualization and plotting","Database management","API requests"],"answer":1,"explanation":"Matplotlib is Python's primary plotting library for creating charts, graphs, and visualizations."},
    {"category":"Libraries","difficulty":"easy","question":"What does os.path.join() do?","code":"","options":["Downloads a file","Joins path components correctly for the OS","Opens a file","Checks if path exists"],"answer":1,"explanation":"os.path.join() joins path components using the correct separator for the operating system."},
    {"category":"Libraries","difficulty":"medium","question":"What does json.dumps() do?","code":"","options":["Reads a JSON file","Converts Python object to JSON string","Parses JSON string","Deletes JSON data"],"answer":1,"explanation":"json.dumps() serializes a Python object (dict, list) into a JSON-formatted string."},
    {"category":"Libraries","difficulty":"hard","question":"What is a virtual environment in Python?","code":"","options":["A cloud server","An isolated Python environment with its own packages","A virtual machine","A testing framework"],"answer":1,"explanation":"A virtual environment (venv) creates an isolated space with its own Python packages, preventing conflicts between projects."},
]

# ─────────────────────────────────────────────
# Leaderboard
# ─────────────────────────────────────────────
SCORES_FILE = "pyquiz_scores.json"

def load_scores():
    if os.path.exists(SCORES_FILE):
        with open(SCORES_FILE) as f:
            return json.load(f)
    return []

def save_score(name, score):
    scores = load_scores()
    scores.append({"name": name, "score": score, "date": datetime.now().strftime("%Y-%m-%d")})
    scores = sorted(scores, key=lambda x: x["score"], reverse=True)[:10]
    with open(SCORES_FILE, "w") as f:
        json.dump(scores, f)

# ─────────────────────────────────────────────
# Session State
# ─────────────────────────────────────────────
if "game_state" not in st.session_state:
    st.session_state.game_state = "start"
if "questions" not in st.session_state:
    st.session_state.questions = []
if "current" not in st.session_state:
    st.session_state.current = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "answered" not in st.session_state:
    st.session_state.answered = False
if "selected" not in st.session_state:
    st.session_state.selected = None
if "score_saved" not in st.session_state:
    st.session_state.score_saved = False

# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-title">🐍 PyQuiz</div>
    <div class="hero-sub">Python Programming Quiz</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# START SCREEN
# ─────────────────────────────────────────────
if st.session_state.game_state == "start":
    st.markdown("""
    <div class="question-card" style="text-align:center;">
        <div style="font-size:3rem; margin-bottom:12px;">🐍</div>
        <div style="font-size:1.3rem; font-weight:700; margin-bottom:8px;">Test your Python skills!</div>
        <div style="color:#484f58; margin-bottom:20px;">20 questions · Basics, Data Types, Functions, OOP, Libraries · Mixed difficulty</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Start Quiz", use_container_width=True):
            st.session_state.questions = random.sample(ALL_QUESTIONS, min(20, len(ALL_QUESTIONS)))
            st.session_state.current = 0
            st.session_state.score = 0
            st.session_state.answered = False
            st.session_state.selected = None
            st.session_state.score_saved = False
            st.session_state.game_state = "playing"
            st.rerun()

    scores = load_scores()
    if scores:
        st.markdown("---")
        st.markdown("### 🏆 High Scores")
        for i, s in enumerate(scores):
            medal = ["🥇", "🥈", "🥉"][i] if i < 3 else f"{i+1}."
            st.markdown(f"""
            <div class="lb-row">
                <span class="lb-rank">{medal}</span>
                <span class="lb-name">{s['name']}</span>
                <span class="lb-score">{s['score']}/20</span>
                <span style="color:#30363d; font-size:0.8rem; margin-left:8px;">{s['date']}</span>
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PLAYING SCREEN
# ─────────────────────────────────────────────
elif st.session_state.game_state == "playing":
    q = st.session_state.questions[st.session_state.current]
    qnum = st.session_state.current + 1

    st.progress(qnum / 20)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="progress-text">Question {qnum}/20</div>', unsafe_allow_html=True)
    with col2:
        diff_class = f"diff-{q['difficulty']}"
        st.markdown(f'<div style="text-align:center"><span class="{diff_class}">{q["difficulty"]}</span></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="progress-text" style="text-align:right;">Score: {st.session_state.score}</div>', unsafe_allow_html=True)

    # Question
    code_html = f'<div class="code-block">{q["code"]}</div>' if q.get("code") else ""
    st.markdown(f"""
    <div class="question-card">
        <div class="q-category">{q['category']}</div>
        <div class="q-text">{q['question']}</div>
        {code_html}
    </div>
    """, unsafe_allow_html=True)

    # Options
    if not st.session_state.answered:
        cols = st.columns(2)
        for i, option in enumerate(q["options"]):
            with cols[i % 2]:
                if st.button(option, key=f"opt_{i}", use_container_width=True):
                    st.session_state.answered = True
                    st.session_state.selected = i
                    if i == q["answer"]:
                        st.session_state.score += 1
                    st.rerun()
    else:
        selected = st.session_state.selected
        correct = selected == q["answer"]

        cols = st.columns(2)
        for i, option in enumerate(q["options"]):
            with cols[i % 2]:
                if i == q["answer"]:
                    st.success(f"✓ {option}")
                elif i == selected and not correct:
                    st.error(f"✗ {option}")
                else:
                    st.button(option, key=f"opt_shown_{i}", disabled=True, use_container_width=True)

        if correct:
            st.markdown('<div class="correct-box">✓ Correct! Well done!</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="wrong-box">✗ Wrong. Correct: <strong>{q["options"][q["answer"]]}</strong></div>', unsafe_allow_html=True)

        st.markdown(f'<div class="explanation">💡 {q["explanation"]}</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        btn_label = "See Results 🎉" if qnum == 20 else "Next Question →"
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button(btn_label, use_container_width=True):
                st.session_state.current += 1
                st.session_state.answered = False
                st.session_state.selected = None
                if st.session_state.current >= 20:
                    st.session_state.game_state = "result"
                st.rerun()

# ─────────────────────────────────────────────
# RESULT SCREEN
# ─────────────────────────────────────────────
elif st.session_state.game_state == "result":
    score = st.session_state.score
    pct = score / 20

    if pct >= 0.9:
        grade = "🏆 Python Expert!"
        grade_color = "#3fb950"
    elif pct >= 0.7:
        grade = "⭐ Advanced Pythonista!"
        grade_color = "#58a6ff"
    elif pct >= 0.5:
        grade = "👍 Intermediate — Keep Going!"
        grade_color = "#d29922"
    else:
        grade = "💪 Beginner — Practice More!"
        grade_color = "#f78166"

    st.markdown(f"""
    <div class="score-card">
        <div class="big-score">{score}/20</div>
        <div style="color:#484f58; margin: 8px 0;">You answered {score} out of 20 correctly</div>
        <div style="color:{grade_color}; font-weight:700; font-size:1.1rem; margin-top:8px;">{grade}</div>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.score_saved:
        st.markdown("### 🏆 Save your score")
        name = st.text_input("Enter your name", placeholder="Your name...", max_chars=20)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("💾 Save Score", use_container_width=True):
                if name.strip():
                    save_score(name.strip(), score)
                    st.session_state.score_saved = True
                    st.rerun()
                else:
                    st.warning("Please enter your name")
        with col2:
            if st.button("Skip", use_container_width=True):
                st.session_state.score_saved = True
                st.rerun()

    st.markdown("### 🏆 High Scores")
    scores = load_scores()
    if scores:
        for i, s in enumerate(scores):
            medal = ["🥇", "🥈", "🥉"][i] if i < 3 else f"{i+1}."
            st.markdown(f"""
            <div class="lb-row">
                <span class="lb-rank">{medal}</span>
                <span class="lb-name">{s['name']}</span>
                <span class="lb-score">{s['score']}/20</span>
                <span style="color:#30363d; font-size:0.8rem; margin-left:8px;">{s['date']}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🔄 Play Again", use_container_width=True):
            st.session_state.game_state = "start"
            st.session_state.score_saved = False
            st.rerun()

st.markdown("""
<div style="text-align:center; color:#21262d; font-size:0.8rem; margin-top:48px; padding-top:16px; border-top:1px solid #21262d;">
    PyQuiz · Python Programming Quiz · Team Aatank Capstone Project
</div>
""", unsafe_allow_html=True)
