# app.py
import streamlit as st
import math
from typing import Optional

st.set_page_config(page_title="Simple Calculator", page_icon="🧮", layout="centered")

st.title("🧮 Simple Calculator")
st.write("A small calculator you can deploy to Streamlit Community (share.streamlit).")

# ---- Utility helpers ----
def to_number(s: str) -> Optional[float]:
    try:
        return float(s)
    except:
        return None

def format_number(n):
    if isinstance(n, float) and n.is_integer():
        return int(n)
    return n

# ---- Inputs ----
st.subheader("Inputs")
col1, col2 = st.columns([1,1])
with col1:
    a_text = st.text_input("First number (a)", value="")
with col2:
    b_text = st.text_input("Second number (b)", value="")

a = to_number(a_text) if a_text != "" else None
b = to_number(b_text) if b_text != "" else None

# ---- Operation selection (buttons + dropdown) ----
st.subheader("Choose operation")
ops_top = st.columns(4)
if ops_top[0].button("Add +"):
    op = "add"
elif ops_top[1].button("Sub -"):
    op = "sub"
elif ops_top[2].button("Mul ×"):
    op = "mul"
elif ops_top[3].button("Div ÷"):
    op = "div"
else:
    op = st.selectbox("Or pick operation from list",
                      ["Add", "Subtract", "Multiply", "Divide", "Power", "Modulo", "Floor Divide",
                       "Square root (√a) — ignores b", "Logarithm (log_a(b))", "sin(a°)", "cos(a°)", "tan(a°)"])

# map textual op to internal
map_ops = {
    "Add": "add",
    "Subtract": "sub",
    "Multiply": "mul",
    "Divide": "div",
    "Power": "pow",
    "Modulo": "mod",
    "Floor Divide": "floordiv",
    "Square root (√a) — ignores b": "sqrt",
    "Logarithm (log_a(b))": "log",
    "sin(a°)": "sin",
    "cos(a°)": "cos",
    "tan(a°)": "tan"
}
if isinstance(op, str) and op in map_ops:
    op = map_ops[op]

# ---- Compute ----
result = None
error = None
try:
    if op == "add":
        if a is None or b is None: raise ValueError("Provide a and b.")
        result = a + b
    elif op == "sub":
        if a is None or b is None: raise ValueError("Provide a and b.")
        result = a - b
    elif op == "mul":
        if a is None or b is None: raise ValueError("Provide a and b.")
        result = a * b
    elif op == "div":
        if a is None or b is None: raise ValueError("Provide a and b.")
        if b == 0: raise ZeroDivisionError("Division by zero.")
        result = a / b
    elif op == "pow":
        if a is None or b is None: raise ValueError("Provide a and b.")
        result = a ** b
    elif op == "mod":
        if a is None or b is None: raise ValueError("Provide a and b.")
        result = a % b
    elif op == "floordiv":
        if a is None or b is None: raise ValueError("Provide a and b.")
        if b == 0: raise ZeroDivisionError("Division by zero.")
        result = a // b
    elif op == "sqrt":
        if a is None: raise ValueError("Provide a.")
        if a < 0: raise ValueError("Square root of negative number.")
        result = math.sqrt(a)
    elif op == "log":
        if a is None or b is None: raise ValueError("Provide base (a) and value (b).")
        if a <= 0 or a == 1 or b <= 0: raise ValueError("Invalid base or value for log.")
        result = math.log(b, a)
    elif op == "sin":
        if a is None: raise ValueError("Provide a.")
        result = math.sin(math.radians(a))
    elif op == "cos":
        if a is None: raise ValueError("Provide a.")
        result = math.cos(math.radians(a))
    elif op == "tan":
        if a is None: raise ValueError("Provide a.")
        result = math.tan(math.radians(a))
    else:
        error = "Unknown operation selected."
except ZeroDivisionError as e:
    error = str(e)
except Exception as e:
    error = str(e)

# ---- Output ----
st.write("---")
if error:
    st.error(f"Error: {error}")
else:
    st.metric("Result", value=str(format_number(result)))
    st.write("Type:", type(result).__name__)

# ---- History (session state) ----
if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Save to history"):
    st.session_state.history.append({
        "a": a_text,
        "b": b_text,
        "op": op,
        "result": str(format_number(result))
    })

if st.session_state.history:
    st.write("### History (last 10)")
    for i, item in enumerate(reversed(st.session_state.history[-10:]), 1):
        st.write(f"{i}. `{item['a']}` **{item['op']}** `{item['b']}` → **{item['result']}**")

# ---- Footer ----
st.write("---")
st.caption("Tip: Fill inputs and use buttons or the dropdown. Deploy to share.streamlit.io by pointing to this repo and file `app.py`.")
