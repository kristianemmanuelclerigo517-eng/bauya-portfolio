
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Vervie Samuelle Linghon Bauya",
    page_icon="♟️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700;800&display=swap');

.stApp {
    background: #F6F1E9;
    color: #211D20;
    font-family: 'DM Sans', sans-serif;
}
header, footer {visibility: hidden;}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #211D20 !important;
}

p {color: #51474A; line-height: 1.8;}

.hero {
    background: #211D20;
    padding: 65px 55px;
    border-radius: 4px;
    color: #F6F1E9;
    margin-bottom: 35px;
}

.hero small {
    color: #D9A9B5;
    letter-spacing: 4px;
    font-size: 11px;
    font-weight: 700;
}

.hero h1 {
    color: #F6F1E9 !important;
    font-size: clamp(38px, 6vw, 72px) !important;
    line-height: 1.08;
    margin: 20px 0;
}

.hero p {
    color: #E5D9DC;
    max-width: 650px;
}

.eyebrow {
    color: #762C40;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
}

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 38px;
    color: #211D20;
    margin-top: 8px;
    margin-bottom: 15px;
}

.card {
    background: #FFFCF7;
    border: 1px solid #E7DDD5;
    padding: 27px;
    border-radius: 4px;
    min-height: 175px;
    margin-bottom: 15px;
}

.card h3 {font-size: 24px; margin-bottom: 12px;}
.card p {font-size: 14px;}

.quote {
    background: #762C40;
    color: #FFF9F2;
    padding: 35px;
    font-family: 'Playfair Display', serif;
    font-size: 25px;
    line-height: 1.5;
    margin: 25px 0;
    border-radius: 4px;
}

.quote small {
    display: block;
    color: #E8C9D0;
    font-family: 'DM Sans', sans-serif;
    font-size: 10px;
    letter-spacing: 3px;
    margin-top: 15px;
}

.tag {
    display: inline-block;
    background: #EADCE0;
    color: #762C40;
    padding: 8px 14px;
    margin: 4px;
    font-size: 12px;
    border-radius: 20px;
    font-weight: 600;
}

.footer {
    border-top: 1px solid #D9CEC5;
    padding-top: 20px;
    margin-top: 60px;
    color: #8A7B7E;
    font-size: 12px;
    letter-spacing: 1px;
}

div.stButton > button {
    border-radius: 2px;
    border: 1px solid #762C40;
    background: #762C40;
    color: white;
    padding: 9px 20px;
    font-weight: 600;
}
div.stButton > button:hover {
    background: #211D20;
    border-color: #211D20;
    color: white;
}

[data-testid="stRadio"] > div {gap: 8px;}
[data-testid="stRadio"] label {
    background: #FFFCF7;
    padding: 9px 14px;
    border: 1px solid #E7DDD5;
    border-radius: 3px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- IMAGE FUNCTION ----------------
def show_image(filename, caption=None):
    path = IMAGE_DIR / filename

    if path.exists():
        st.image(str(path), use_container_width=True)
        if caption:
            st.caption(caption)
    else:
        st.markdown(f"""
        <div style="
            background:#EADCE0;
            min-height:180px;
            display:flex;
            align-items:center;
            justify-content:center;
            text-align:center;
            color:#762C40;
            padding:20px;
            border:1px solid #D9C4CB;">
            <div>
                <div style="font-size:35px;">✦</div>
                <b>{caption or filename}</b><br>
                <small>Upload {filename} inside the images folder.</small>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ---------------- TOP HEADER ----------------
st.markdown("""
<div style="display:flex;justify-content:space-between;
align-items:center;border-bottom:1px solid #D9CEC5;
padding-bottom:15px;margin-bottom:25px;">
    <div style="font-family:'Playfair Display';font-size:21px;
    font-weight:700;color:#762C40;">VSB.</div>
    <div style="font-size:10px;letter-spacing:3px;color:#8A7B7E;">
        PERSONAL PORTFOLIO / 2026
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION ----------------
pages = [
    "COVER",
    "ABOUT",
    "EDUCATION",
    "CHESS",
    "FASHION",
    "ENGINEERING"
]

page = st.radio(
    "Navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("---")


# ================= COVER =================
if page == "COVER":

    st.markdown("""
    <div class="hero">
        <small>THE PERSONAL EDITION / 001</small>
        <h1>Vervie Samuelle<br>Linghon Bauya</h1>
        <p>
            A mind that thinks strategically, an eye that appreciates
            style, and a curiosity that continues to explore new ideas.
            Welcome to my personal portfolio.
        </p>
        <div style="text-align:right;color:#D9A9B5;
        font-family:'Playfair Display';font-size:85px;">♟</div>
    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1.1, 0.9], gap="large")

    with left:
        st.markdown('<div class="eyebrow">A LITTLE INTRODUCTION</div>',
                    unsafe_allow_html=True)
        st.markdown('<div class="section-title">Beyond the ordinary.</div>',
                    unsafe_allow_html=True)
        st.write("""
        I am Vervie Samuelle Linghon Bauya. I enjoy activities that
        challenge my thinking and allow me to express my creativity.
        Chess gives me an opportunity to develop patience and strategy,
        while fashion allows me to appreciate personal style and
        individuality.

        I am also interested in learning about different fields,
        discovering new ideas, and understanding how creativity and
        knowledge can be applied in everyday life.
        """)

        st.markdown("""
        <span class="tag">Chess</span>
        <span class="tag">Fashion</span>
        <span class="tag">Creativity</span>
        <span class="tag">Engineering</span>
        """, unsafe_allow_html=True)

    with right:
        show_image("profile.jpg", "A portrait of Vervie")

    st.markdown("""
    <div class="quote">
        "Think with purpose. Express with confidence.
        Keep creating your own direction."
        <small>— VERVIE SAMUELLE LINGHON BAUYA</small>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Inside this portfolio</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">01 / STRATEGY</div>
            <h3>Chess</h3>
            <p>Exploring patience, planning, concentration, and thoughtful decisions.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">02 / EXPRESSION</div>
            <h3>Fashion</h3>
            <p>Discovering personal style through clothing, details, and creativity.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">03 / INNOVATION</div>
            <h3>Engineering</h3>
            <p>Discovering how ideas, science, and design can become practical solutions.</p>
        </div>
        """, unsafe_allow_html=True)


# ================= ABOUT =================
elif page == "ABOUT":

    st.markdown('<div class="eyebrow">GET TO KNOW ME</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">The person behind the pages.</div>',
                unsafe_allow_html=True)

    a, b = st.columns([0.85, 1.15], gap="large")

    with a:
        show_image("profile.jpg", "Vervie Samuelle Linghon Bauya")

    with b:
        st.markdown("### A balance of logic and creativity")
        st.write("""
        I believe that everyone has their own way of expressing
        themselves and discovering what they are capable of. For me,
        chess and fashion represent two different sides of my personality.

        Chess encourages me to think ahead, consider different
        possibilities, and make careful decisions. Fashion gives me
        a way to appreciate creativity, design, and individuality.

        I also enjoy learning about different fields, especially
        those that involve problem-solving and innovation.
        """)

        st.markdown("""
        <div class="card">
            <div class="eyebrow">PERSONAL DETAILS</div>
            <p><b>Full Name</b><br>Vervie Samuelle Linghon Bauya</p>
            <p><b>Senior High School</b><br>Maharlika National High School</p>
            <p><b>College</b><br>North Eastern Mindanao State University (NEMSU)</p>
            <p><b>Hobby</b><br>Playing Chess</p>
            <p><b>Interest</b><br>Fashion</p>
        </div>
        """, unsafe_allow_html=True)


# ================= EDUCATION =================
elif page == "EDUCATION":

    st.markdown('<div class="eyebrow">MY ACADEMIC JOURNEY</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">Learning shapes the future.</div>',
                unsafe_allow_html=True)

    st.write("""
    Education is an important part of personal growth. Every stage
    provides opportunities to gain knowledge, develop abilities,
    and prepare for new challenges. My academic journey continues
    as I build a stronger foundation for my future.
    """)

    st.markdown("### 01 — Senior High School")

    a, b = st.columns([0.9, 1.1], gap="large")

    with a:
        show_image("school.jpg", "Maharlika National High School")

    with b:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">SENIOR HIGH SCHOOL</div>
            <h3>Maharlika National High School</h3>
            <p>
                My senior high school experience is an important part
                of my educational journey. It provides opportunities
                to strengthen my knowledge, improve my abilities,
                and discover interests that can help guide my future.
                The lessons and experiences I gain contribute to my
                personal and academic growth.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 02 — College")

    a, b = st.columns([1.1, 0.9], gap="large")

    with a:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">COLLEGE</div>
            <h3>North Eastern Mindanao State University</h3>
            <p>
                NEMSU is the university where I continue my academic
                journey. College offers new opportunities to expand
                my knowledge, become more independent, and develop
                skills that can prepare me for future responsibilities.
                It is a new chapter where I can explore my interests,
                learn from different experiences, and work toward
                my personal and professional goals.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        show_image("college.jpg", "North Eastern Mindanao State University")

    st.markdown("""
    <div class="quote">
        "Every new chapter is another opportunity
        to learn, improve, and become better."
        <small>CONTINUOUS LEARNING</small>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Skills I want to continue developing")

    x, y, z = st.columns(3)

    with x:
        st.markdown("""
        <div class="card">
            <h3>Critical Thinking</h3>
            <p>Analyzing situations and making thoughtful decisions.</p>
        </div>
        """, unsafe_allow_html=True)

    with y:
        st.markdown("""
        <div class="card">
            <h3>Creativity</h3>
            <p>Exploring new ideas and finding different ways to express them.</p>
        </div>
        """, unsafe_allow_html=True)

    with z:
        st.markdown("""
        <div class="card">
            <h3>Problem-Solving</h3>
            <p>Learning how to approach challenges with patience and confidence.</p>
        </div>
        """, unsafe_allow_html=True)


# ================= CHESS =================
elif page == "CHESS":

    st.markdown('<div class="eyebrow">THE STRATEGY SIDE</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">Every move has a purpose.</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1.1, 0.9], gap="large")

    with left:
        st.write("""
        Chess is more than just a board game. It is an activity that
        encourages patience, concentration, and strategic thinking.
        Each move requires attention because every decision can
        influence what happens next.

        Playing chess helps me appreciate the importance of planning
        ahead, recognizing opportunities, and learning from mistakes.
        It reminds me that sometimes the best decision is to pause,
        observe, and think before taking action.
        """)

        st.markdown("""
        <div class="card">
            <div class="eyebrow">LESSONS FROM CHESS</div>
            <h3>Think before you move.</h3>
            <p>Patience, discipline, observation, and decision-making
            are valuable skills both on and off the chessboard.</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        show_image("chess.jpg", "A game of strategy and concentration")

    st.markdown("### What chess teaches me")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
            <h3>01. Patience</h3>
            <p>Taking time to understand a situation before making a move.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
            <h3>02. Strategy</h3>
            <p>Planning ahead and considering possible outcomes.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
            <h3>03. Focus</h3>
            <p>Staying attentive and learning from every position.</p>
        </div>
        """, unsafe_allow_html=True)


# ================= FASHION =================
elif page == "FASHION":

    st.markdown('<div class="eyebrow">THE CREATIVE SIDE</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">Style is personal.</div>',
                unsafe_allow_html=True)

    st.write("""
    Fashion is one of the ways people communicate their personality
    without needing to say a word. I am interested in how different
    clothing styles, colors, patterns, and details can create a
    distinctive look.

    What makes fashion interesting is that it allows people to
    experiment, express themselves, and develop a style that feels
    authentic to who they are.
    """)

    a, b = st.columns(2, gap="large")

    with a:
        show_image("fashion.jpg", "Fashion inspiration and personal style")

    with b:
        show_image("style.jpg", "A collection of style inspirations")

    st.markdown("### What makes fashion interesting to me")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
            <h3>Personal Style</h3>
            <p>Finding outfits and combinations that reflect individuality.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
            <h3>Creativity</h3>
            <p>Exploring colors, textures, silhouettes, and unique combinations.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
            <h3>Confidence</h3>
            <p>Appreciating how personal style can help someone feel comfortable and confident.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote">
        "Fashion is an opportunity to show the world
        a little part of who you are."
        <small>PERSONAL STYLE & SELF-EXPRESSION</small>
    </div>
    """, unsafe_allow_html=True)


# ================= ENGINEERING =================
elif page == "ENGINEERING":

    st.markdown('<div class="eyebrow">THE WORLD OF INNOVATION</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="section-title">Where ideas become reality.</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1, 1], gap="large")

    with left:
        show_image("engineering.jpg", "Engineering, technology, and innovation")

    with right:
        st.markdown("### Exploring Mechanical Engineering")
        st.write("""
        Mechanical Engineering is a field that applies mathematics,
        science, and creative problem-solving to the design and
        development of machines, tools, and systems.

        It plays an important role in many parts of everyday life,
        from transportation and manufacturing to energy systems
        and modern technology.

        Learning about engineering introduces the importance of
        accuracy, logical thinking, creativity, and continuous
        improvement when developing solutions to real-world problems.
        """)

    st.markdown("### Areas of Mechanical Engineering")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">01 / DESIGN</div>
            <h3>Machine Design</h3>
            <p>Understanding how machines and their components are planned, designed, and improved.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">02 / MOTION</div>
            <h3>Mechanics</h3>
            <p>Studying forces, movement, and how objects behave under different conditions.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="card">
            <div class="eyebrow">03 / TECHNOLOGY</div>
            <h3>Innovation</h3>
            <p>Exploring technologies and practical solutions that can improve everyday life.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="quote">
        "Great ideas become meaningful when knowledge
        and creativity work together."
        <small>ENGINEERING & INNOVATION</small>
    </div>
    """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    VERVIE SAMUELLE LINGHON BAUYA
    <span style="float:right;">PERSONAL PORTFOLIO · 2026</span>
</div>
""", unsafe_allow_html=True)
