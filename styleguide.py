import streamlit as st

# Page setup
st.set_page_config(page_title="Personal Fashion Designer", layout="centered")

st.title("Your Personal Fashion Designer")
st.markdown("Hi, I'm your personal fashion designer! What can I do for you today?")

# Occasion selection
occasion = st.selectbox("Choose an Occasion", ["Festival", "Wedding", "Outing / Party", "Adventure / Tour", "Celebration Event"])

# Category dropdown based on occasion
categories = []
if occasion == "Festival":
    categories = ["Diwali", "Navratri", "Holi", "Eid", "Christmas"]
elif occasion == "Wedding":
    categories = ["Engagement / Ring Ceremony", "Sangeet / Mehndi", "Wedding Day", "Reception", "Haldi Ceremony"]
elif occasion == "Outing / Party":
    categories = ["Casual Hangout", "Birthday Party", "Evening Party", "Movie Night", "Concert / Club Night"]
elif occasion == "Adventure / Tour":
    categories = ["Mountain Trek", "Beach Vacation", "Camping Trip", "Road Trip", "City Tour / Sightseeing"]
elif occasion == "Celebration Event":
    categories = ["Farewell Party", "Graduation Ceremony", "Anniversary / Family Gathering", "Valentine’s Day", "Cultural / College Fest"]

category = st.selectbox(f"Choose your {occasion} type", categories)

# Skin and makeup details
st.subheader("Let's get to know your skin")
st.markdown("""
**Skin tone:** refers to your surface skin color (Fair, Medium, Dusky, Deep).  
**Undertone:** refers to the subtle hue beneath your skin:  
- **Cool:** pink, red, or bluish hues  
- **Warm:** golden, yellow, or peachy hues  
- **Neutral:** a mix of both""")

skin_tone = st.selectbox("Select your skin tone", ["Fair", "Medium", "Dusky", "Deep"])
undertone = st.selectbox("Select your undertone", ["Cool", "Warm", "Neutral"])

climate = st.selectbox("How’s today’s weather?", ["Sunny", "Rainy", "Humid", "Cold"])
time_of_day = st.selectbox("What time is it?", ["Daytime", "Nighttime"])
style_preference = st.selectbox("Preferred Outfit Style", ["Traditional", "Indo-Western", "Western"])

# When user clicks button
if st.button("Get My Personalized Fashion Look"):

    st.markdown(f"## Your {category} Look Suggestions")

    # Makeup recommendations
    st.markdown("### Makeup Recommendations:")

    # Base makeup
    if skin_tone in ["Fair", "Medium"]:
        st.write("- Use a light or medium coverage foundation with SPF.")
    else:
        st.write("- Go for warm or deep-toned foundation for natural radiance.")

    # Undertone-based makeup
    if undertone == "Cool":
        st.write("- Lip shades: rose, berry, plum.")
        st.write("- Eye makeup: silver shimmer or cool brown tones.")
        st.write("- Jewelry: silver or white-gold accents.")
    elif undertone == "Warm":
        st.write("- Lip shades: coral, peach, golden nudes.")
        st.write("- Eye makeup: gold or bronze shimmer tones.")
        st.write("- Jewelry: gold accessories enhance glow.")
    else:
        st.write("- Lip shades: nude, mauve, soft pinks.")
        st.write("- Eye makeup: both gold and silver work well.")
        st.write("- Jewelry: you can switch between both metals!")

    # Climate-based advice
    st.markdown("### Climate-based Makeup Tips:")
    if climate == "Sunny":
        st.write("- Use sunscreen and oil-free matte foundation.")
        st.write("- Prefer waterproof mascara and minimal shimmer.")
    elif climate == "Rainy":
        st.write("- Waterproof everything: mascara, eyeliner, foundation.")
        st.write("- Avoid creamy products; stick to powder-based.")
    elif climate == "Humid":
        st.write("- Avoid heavy foundation, use setting spray.")
        st.write("- Blot oil frequently and prefer lightweight blush.")
    else:
        st.write("- Moisturize well before makeup.")
        st.write("- Dewy foundation and warm blush shades will glow beautifully.")

    # Time-based advice
    st.markdown("### Time-based Makeup Tips:")
    if time_of_day == "Daytime":
        st.write("- Go for fresh, natural looks with soft tones.")
        st.write("- Use minimal highlighter and focus on light shades.")
    else:
        st.write("- Experiment with bold lips or smokey eyes.")
        st.write("-Add shimmer or gloss for evening glow.")
