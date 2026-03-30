import streamlit as st

st.set_page_config(page_title="Gurshan Computer Centre - Advanced", layout="wide")

# Session Navigation
if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar
st.sidebar.title("📚 Navigation")
page = st.sidebar.radio("Go to", ["Home", "About", "Courses", "Gallery", "Admission", "Testimonials", "Contact"])
st.session_state.page = page

# ---------- HOME ----------
if page == "Home":
    st.markdown("""
    <style>
    .hero {
        background-image: url('https://images.unsplash.com/photo-1581092334651-ddf26d9a09d0');
        background-size: cover;
        padding: 100px;
        border-radius: 15px;
        text-align: center;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <h1>Welcome to Gurshan Computer Centre</h1>
        <p>Advanced Learning | Bright Future 🚀</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Join Now"):
        st.session_state.page = "Contact"
        st.rerun()

# ---------- ABOUT ----------
elif page == "About":
    st.title("About Us")
    st.write("We provide advanced computer education with practical training and career support.")

# ---------- COURSES ----------
elif page == "Courses":
    st.title("Our Courses")

    cols = st.columns(3)
    courses = [
        ("Basic Computer", "https://images.unsplash.com/photo-1518779578993-ec3579fee39f"),
        ("Python", "https://images.unsplash.com/photo-1555949963-aa79dcee981c"),
        ("Web Development", "https://images.unsplash.com/photo-1517430816045-df4b7de11d1d")
    ]

    for col, (name, img) in zip(cols, courses):
        with col:
            st.image(img)
            st.subheader(name)

# ---------- GALLERY ----------
elif page == "Gallery":
    st.title("Gallery")

    cols = st.columns(3)
    imgs = [
        "https://images.unsplash.com/photo-1498050108023-c5249f4df085",
        "https://images.unsplash.com/photo-1581093588401-22b7b13b7b2f",
        "https://images.unsplash.com/photo-1526378722484-bd91ca387e72"
    ]

    for col, img in zip(cols, imgs):
        with col:
            st.image(img)

# ---------- ADMISSION ----------
elif page == "Admission":
    st.title("Online Admission")

    name = st.text_input("Name")
    email = st.text_input("Email")
    course = st.selectbox("Select Course", ["Basic", "Python", "Web Dev"])

    if st.button("Submit"):
        st.success("Form Submitted Successfully!")

# ---------- TESTIMONIALS ----------
elif page == "Testimonials":
    st.title("Student Testimonials")
    st.info("⭐ Amazing teaching and support!")
    st.info("⭐ Best computer centre in area!")

# ---------- CONTACT ----------
elif page == "Contact":
    st.title("Contact Us")
    st.write("📞 +91 9876543210")

    st.markdown("""
    <iframe src="https://www.google.com/maps?q=Delhi&output=embed" width="100%" height="400"></iframe>
    """, unsafe_allow_html=True)

# WhatsApp Button
st.markdown("""
<a href="https://wa.me/919876543210" target="_blank">💬 Chat on WhatsApp</a>
""", unsafe_allow_html=True)
