import streamlit as st
import math

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    temp = 5
    while temp * temp <= n:
        if n % temp == 0 or n % (temp + 2) == 0:
            return False
        temp += 6
    return True

st.title("Simple Calculator Web App")

operation = st.selectbox(
    "Select Operation",
    [
        "Add", "Subtract", "Multiply", "Divide", "Square", "Power", "Square Root",
        "Odd/Even", "Check if Prime", "Logarithm", "Sine", "Cosine", "Tangent", "Quit"
    ]
)

if operation == "Add":
    a = st.number_input("Enter first number:", key="add1")
    b = st.number_input("Enter second number:", key="add2")
    if st.button("Calculate"):
        st.success(f"Result: {a + b}")

elif operation == "Subtract":
    a = st.number_input("Enter first number:", key="sub1")
    b = st.number_input("Enter second number:", key="sub2")
    if st.button("Calculate"):
        st.success(f"Result: {a - b}")

elif operation == "Multiply":
    a = st.number_input("Enter first number:", key="mul1")
    b = st.number_input("Enter second number:", key="mul2")
    if st.button("Calculate"):
        st.success(f"Result: {a * b}")

elif operation == "Divide":
    a = st.number_input("Enter first number:", key="div1")
    b = st.number_input("Enter second number:", key="div2")
    if st.button("Calculate"):
        if b == 0:
            st.error("Error: Division by zero")
        else:
            st.success(f"Result: {a / b}")

elif operation == "Square":
    a = st.number_input("Enter a number:", key="sq")
    if st.button("Calculate"):
        st.success(f"Result: {a ** 2}")

elif operation == "Power":
    a = st.number_input("Enter the base:", key="pow1")
    b = st.number_input("Enter the exponent:", key="pow2")
    if st.button("Calculate"):
        st.success(f"Result: {a ** b}")

elif operation == "Square Root":
    a = st.number_input("Enter a number:", key="sqrt")
    if st.button("Calculate"):
        if a < 0:
            st.error("Error: Negative input")
        else:
            st.success(f"Result: {a ** 0.5}")

elif operation == "Odd/Even":
    a = st.number_input("Enter a number:", key="oddeven")
    if st.button("Check"):
        if int(a) % 2 == 0:
            st.info("Even")
        else:
            st.info("Odd")

elif operation == "Check if Prime":
    a = st.number_input("Enter a number:", key="prime")
    if st.button("Check"):
        if is_prime(int(a)):
            st.success(f"{int(a)} is a Prime Number")
        else:
            st.info(f"{int(a)} is not a Prime Number")

elif operation == "Logarithm":
    x = st.number_input("Enter number:", key="logx")
    base = st.number_input("Enter base:", value=math.e, key="logbase")
    if st.button("Calculate"):
        if x <= 0 or base <= 0:
            st.error("Error: Invalid input")
        else:
            st.success(f"Log base {base} of {x} = {math.log(x, base):.4f}")

elif operation == "Sine":
    angle = st.number_input("Enter angle in degrees:", key="sin")
    if st.button("Calculate"):
        st.success(f"sin({angle}) = {math.sin(math.radians(angle)):.4f}")

elif operation == "Cosine":
    angle = st.number_input("Enter angle in degrees:", key="cos")
    if st.button("Calculate"):
        st.success(f"cos({angle}) = {math.cos(math.radians(angle)):.4f}")

elif operation == "Tangent":
    angle = st.number_input("Enter angle in degrees:", key="tan")
    if st.button("Calculate"):
        st.success(f"tan({angle}) = {math.tan(math.radians(angle)):.4f}")

elif operation == "Quit":
    st.write("Thank you for using the calculator!")
