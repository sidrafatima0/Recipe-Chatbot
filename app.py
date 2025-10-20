import streamlit as st
import pandas as pd
import random

# Page configuration
st.set_page_config(
    page_title="Recipe Master",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 3rem;
    }
    .recipe-card {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #FF6B6B;
        margin-bottom: 1.5rem;
        box-shadow: 0 6px 15px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease;
    }
    .recipe-card:hover {
        transform: translateY(-5px);
    }
    .ingredient-list {
        background-color: #ffffff;
        padding: 1.2rem;
        border-radius: 10px;
        margin: 0.8rem 0;
        border: 1px solid #dee2e6;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .instruction-box {
        background-color: #fff;
        padding: 1.2rem;
        border-radius: 10px;
        border: 1px solid #dee2e6;
        margin: 0.8rem 0;
        line-height: 1.6;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .difficulty-easy { 
        color: #28a745; 
        font-weight: bold;
        background: #d4edda;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.8rem;
    }
    .difficulty-medium { 
        color: #ffc107; 
        font-weight: bold;
        background: #fff3cd;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.8rem;
    }
    .difficulty-hard { 
        color: #dc3545; 
        font-weight: bold;
        background: #f8d7da;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.8rem;
    }
    .cuisine-tag {
        background: linear-gradient(135deg, #6c757d 0%, #495057 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        display: inline-block;
        margin: 0.2rem;
        font-weight: 500;
    }
    .time-badge {
        background: linear-gradient(135deg, #007bff 0%, #0056b3 100%);
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        display: inline-block;
        margin: 0.2rem;
        font-weight: 500;
    }
    .stats-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B6B;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("recipes.csv")
        return df
    except FileNotFoundError:
        st.error("❌ recipes.csv file not found. Please make sure it's in the same directory.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        return pd.DataFrame()

def display_recipe_card(recipe):
    """Display a single recipe card"""
    st.markdown(f'<div class="recipe-card">', unsafe_allow_html=True)
    
    # Header columns
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"### 🍽️ {recipe['recipe_name']}")
    
    with col2:
        # Difficulty badge
        difficulty_class = f"difficulty-{recipe['difficulty'].lower()}"
        st.markdown(f'<div class="{difficulty_class}">{recipe["difficulty"]}</div>', unsafe_allow_html=True)

        # ✅ Fixed layout (no nested columns)
        st.markdown(
            f"""
            <div style="display: flex; justify-content: space-between; margin-top: 0.5rem;">
                <div class="cuisine-tag">{recipe["cuisine_type"]}</div>
                <div class="time-badge">⏱️ {recipe["cooking_time"]}min</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Ingredients section
    with st.expander("📝 Ingredients"):
        st.markdown('<div class="ingredient-list">', unsafe_allow_html=True)
        for ingredient in recipe['ingredients'].split(','):
            st.markdown(f"• **{ingredient.strip()}**")
        st.markdown('</div>', unsafe_allow_html=True)

    # Instructions section
    with st.expander("👨‍🍳 Cooking Instructions"):
        st.markdown('<div class="instruction-box">', unsafe_allow_html=True)
        steps = [s.strip() for s in recipe['instructions'].split('.') if s.strip()]
        for i, step in enumerate(steps, 1):
            st.markdown(f"**{i}.** {step}.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def main():
    # Header section
    st.markdown('<h1 class="main-header">🍳 Recipe Master</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Discover Amazing Recipes from Around the World 🌍 | Your Ultimate Cooking Companion</p>', unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    
    if df.empty:
        st.warning("📝 No recipes found. Please check your data file.")
        return
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🔍 Search & Filter")
        st.markdown("---")
        
        search_term = st.text_input("🔎 Search recipes:", placeholder="Search by name or ingredient...")
        cuisines = ["All"] + sorted(df['cuisine_type'].unique().tolist())
        selected_cuisine = st.selectbox("🌍 Cuisine Type:", cuisines)
        difficulties = ["All"] + sorted(df['difficulty'].unique().tolist())
        selected_difficulty = st.selectbox("📊 Difficulty Level:", difficulties)
        max_time = st.slider("⏱️ Max Cooking Time (minutes):", 15, 120, 120, 15)
        
        st.markdown("---")
        st.markdown("## 📈 Quick Stats")
        st.markdown(f'<div class="stats-card">Total Recipes: <b>{len(df)}</b></div>', unsafe_allow_html=True)
        st.markdown("### 🌎 Cuisine Distribution")
        cuisine_counts = df['cuisine_type'].value_counts()
        for cuisine, count in cuisine_counts.head(5).items():
            st.write(f"• {cuisine}: **{count}**")
        
        st.markdown("---")
        st.markdown("## 🎲 Try This Recipe!")
        if st.button("Shuffle Random Recipe 🎯"):
            st.session_state.random_recipe = df.sample(1).iloc[0]
        if 'random_recipe' in st.session_state:
            r = st.session_state.random_recipe
            st.markdown(f"**{r['recipe_name']}**")
            st.write(f"*{r['cuisine_type']} • {r['cooking_time']}min • {r['difficulty']}*")
    
    # Main content
    col1, col2 = st.columns([4, 1])
    with col1:
        filtered_df = df.copy()
        if search_term:
            mask = (filtered_df['recipe_name'].str.contains(search_term, case=False)) | \
                   (filtered_df['ingredients'].str.contains(search_term, case=False)) | \
                   (filtered_df['instructions'].str.contains(search_term, case=False))
            filtered_df = filtered_df[mask]
        if selected_cuisine != "All":
            filtered_df = filtered_df[filtered_df['cuisine_type'] == selected_cuisine]
        if selected_difficulty != "All":
            filtered_df = filtered_df[filtered_df['difficulty'] == selected_difficulty]
        filtered_df = filtered_df[filtered_df['cooking_time'] <= max_time]

        st.subheader(f"📋 Recipe Collection ({len(filtered_df)} recipes found)")
        if len(filtered_df) == 0:
            st.info("🔍 No recipes match your filters. Try adjusting your search criteria.")
        else:
            for _, recipe in filtered_df.iterrows():
                display_recipe_card(recipe)
    
    with col2:
        st.markdown("## 🚀 Quick Actions")
        if st.button("📥 Export Recipes"):
            csv = filtered_df.to_csv(index=False)
            st.download_button("Download CSV", csv, file_name="recipes.csv", mime="text/csv")
        if st.button("🔄 Clear Filters"):
            st.rerun()
        st.markdown("---")
        st.markdown("## 📊 Filter Stats")
        st.markdown(f'<div class="stats-card">Filtered: <b>{len(filtered_df)}</b></div>', unsafe_allow_html=True)
        if len(filtered_df) > 0:
            avg_time = filtered_df['cooking_time'].mean()
            st.markdown(f'<div class="stats-card">Avg Time: <b>{avg_time:.0f}min</b></div>', unsafe_allow_html=True)
            common_diff = filtered_df['difficulty'].mode()[0]
            st.markdown(f'<div class="stats-card">Common Level: <b>{common_diff}</b></div>', unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown("### 🎯 Features")
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown("🔍 **Smart Search**  \nFind recipes by name, ingredients, or instructions")
    with c2: st.markdown("🌍 **Multi-Cuisine**  \nExplore recipes from around the world")
    with c3: st.markdown("⏱️ **Time Management**  \nFilter by cooking time to suit your schedule")
    with c4: st.markdown("📱 **Mobile Friendly**  \nAccess your recipes anywhere, anytime")
    st.markdown("---")
    st.markdown("<div style='text-align: center; color: #666;'>🍳 Recipe Master | Built with Streamlit | Happy Cooking! 👨‍🍳👩‍🍳</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
