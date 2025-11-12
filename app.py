import streamlit as st
from db import create_user, add_product, get_products, place_order
from auth import login_form

def admin_panel():
    st.subheader("Admin Panel")
    st.text("Add a new product")
    name = st.text_input("Product Name")
    price = st.number_input("Product Price", min_value=1)
    if st.button("Add Product") and name:
        add_product(name, price)
        st.success("Product added")
    st.text("Create a new user")
    uname = st.text_input("New Username")
    pwd = st.text_input("New Password", type="password")
    role = st.selectbox("Role", ["admin", "user"])
    if st.button("Create User") and uname and pwd:
        create_user(uname, pwd, role)
        st.success("User created")

def user_panel():
    st.subheader("Products")
    products = get_products()
    cart = []
    for p in products:
        st.write(f"{p['name']} — ₹{p['price']}")
        if st.button(f"Add {p['name']} to cart"):
            cart.append(p)
    if st.button("Place Order") and cart:
        place_order(st.session_state["user"]["username"], cart)
        st.success("Order placed successfully!")
    elif st.button("Place Order"):
        st.error("Cart is empty.")

def main():
    st.title("Online Store")
    if "user" not in st.session_state:
        login_form()
    else:
        user = st.session_state["user"]
        if user["role"] == "admin":
            admin_panel()
        else:
            user_panel()

if __name__ == "__main__":
    main()
