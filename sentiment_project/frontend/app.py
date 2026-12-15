import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="My Grocery Store",
    page_icon="🛒"
)

st.title("🛒 My Grocery Store")

page = st.sidebar.selectbox(
    "Select Page",
    ["Shop", "Order History"]
)


# SHOP PAGE
if page == "Shop":

    st.subheader("Available Products")

    try:
        response = requests.get(f"{API}/products")
        response.raise_for_status()

        products = response.json()

        for product in products:

            with st.container(border=True):

                st.subheader(product["name"])

                st.write(f"Price: Rs. {product['price']}")

                st.write(f"Available Stock: {product['stock']}")

                quantity = st.number_input(
                    f"Quantity - {product['name']}",
                    min_value=1,
                    max_value=product["stock"],
                    value=1,
                    key=product["id"]
                )

                if st.button(
                    f"Buy {product['name']}",
                    key=f"buy_{product['id']}"
                ):

                    order = requests.post(
                        f"{API}/order",
                        json={
                            "product_id": product["id"],
                            "quantity": quantity
                        }
                    )

                    if order.ok:
                        result = order.json()

                        st.success(result["message"])

                        st.write(
                            f"Total Bill: Rs. {result['total']}"
                        )

                    else:
                        st.error(order.json()["detail"])

    except requests.RequestException:
        st.error("Backend is not running!")


# ORDER HISTORY PAGE
elif page == "Order History":

    st.subheader("Your Order History")

    try:
        response = requests.get(f"{API}/orders")
        response.raise_for_status()

        orders = response.json()

        if orders:
            st.dataframe(
                orders,
                use_container_width=True
            )
        else:
            st.info("No orders yet.")

    except requests.RequestException:
        st.error("Backend is not running!")