import streamlit as st
import pandas as pd
import random

# Page configuration
st.set_page_config(page_title="Recipe Chatbot 🍳", layout="centered")

# Load dataset
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("recipes.csv")
        return df
    except FileNotFoundError:
        st.error("❌ recipes.csv file not found. Please make sure it's in the same folder.")
        return pd.DataFrame()

# Find recipe suggestions based on ingredients
def get_recipe_suggestions(user_ingredients, df):
    suggestions = []
    for _, row in df.iterrows():
        recipe_ings = [i.strip().lower() for i in row["ingredients"].split(",")]
        if any(ing in recipe_ings for ing in user_ingredients):
            suggestions.append(row)
    return suggestions

# Chatbot logic
def chatbot_response(user_input, df):
    user_ingredients = [i.strip().lower() for i in user_input.split(",")]
    results = get_recipe_suggestions(user_ingredients, df)

    if not results:
        return "😔 Sorry, no recipes found with those ingredients. Try adding more common ones like rice, tomato, or potato."
    
    response = "🍽️ **Here are some recipes you can try:**\n\n"
    for recipe in results[:3]:  # Show top 3
        response += f"**{recipe['recipe_name']}**\n"
        response += f"🕒 Time: {recipe['cooking_time']} mins | 💪 Difficulty: {recipe['difficulty']}\n"
        response += f"📋 Ingredients: {recipe['ingredients']}\n"
        response += f"👨‍🍳 Instructions: {recipe['instructions']}\n\n"
    return response

# Main UI
def main():
    st.title("🤖 Recipe Chatbot")
    st.markdown("**Tell me what ingredients you have, and I’ll suggest recipes you can cook!** 🥗")

    df = load_data()
    if df.empty:
        return

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # User input
    user_input = st.text_input("Enter your ingredients (comma separated):", placeholder="e.g., tomato, onion, rice")

    # Chat buttons
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("Get Recipe 🍲"):
            if user_input.strip():
                bot_reply = chatbot_response(user_input, df)
                st.session_state.chat_history.append(("🧑‍🍳 You", user_input))
                st.session_state.chat_history.append(("🤖 ChefBot", bot_reply))
            else:
                st.warning("Please enter at least one ingredient.")
    with col2:
        if st.button("🔄 Reset Chat"):
            st.session_state.chat_history = []
            st.success("Chat cleared!")

    # Display chat
    st.markdown("---")
    for sender, message in st.session_state.chat_history:
        if sender == "🧑‍🍳 You":
            st.markdown(f"<div style='background-color:#FFF3CD;padding:10px;border-radius:10px;margin:5px 0;'>**{sender}:** {message}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div style='background-color:#E9ECEF;padding:10px;border-radius:10px;margin:5px 0;'>**{sender}:** {message}</div>", unsafe_allow_html=True)

    # Footer credit
    st.markdown("---")
    st.markdown("<div style='text-align:center;color:gray;'>✨ Project by <b>Sidra Fatima</b> | Built with ❤️ using Streamlit</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
