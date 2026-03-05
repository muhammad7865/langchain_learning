import streamlit as st
import langchain.langchain as langchain

st.title("Resturant Generator")

cuisine = st.text_input("What type of cuisine do you want?")

if cuisine: 
    response = langchain.generate_restaurant(cuisine)
    st.header("Here's your restaurant")
    st.write(response.strip())
    manu_items= response.strip().split("\n")
    st.subheader("Menu Items")
    for item in manu_items:
        st.write("- ",item.strip())


if __name__ == "__main__":
    main()