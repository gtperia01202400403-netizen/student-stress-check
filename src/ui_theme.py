import streamlit as st
import streamlit.components.v1 as components


def apply_botanical_theme(enable_particles: bool = True):
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        /* Calm alabaster background */
        .stApp {
            background-color: #F6F9F7;
            background-image:
                radial-gradient(circle at 12% 15%, rgba(216, 243, 220, 0.45) 0%, transparent 45%),
                radial-gradient(circle at 88% 82%, rgba(251, 207, 232, 0.25) 0%, transparent 42%);
            color: #1B2A24;
            font-family: 'Inter', sans-serif;
        }

        /* Sidebar soft botanical tint */
        section[data-testid="stSidebar"] {
            background-color: #EFF5F1;
            border-right: 1px solid #DCE6DF;
        }

        /* Hero banner with blooming tree */
        .botanical-hero {
            background: linear-gradient(135deg, #FFFFFF 0%, #E9F5EE 100%);
            border: 1px solid #DCE6DF;
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 6px 20px rgba(27, 67, 50, 0.05);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.25rem;
        }

        .botanical-kicker {
            font-size: 0.76rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #2D6A4F;
            margin-bottom: 0.25rem;
        }

        /* Crisp white cards with soft sage borders */
        .sage-card {
            background-color: #FFFFFF;
            border: 1px solid #DCE6DF;
            border-radius: 14px;
            padding: 1.2rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 14px rgba(27, 42, 36, 0.04);
        }

        .sage-callout {
            background-color: #E9F5EE;
            border-left: 4px solid #2D6A4F;
            border-radius: 10px;
            padding: 0.95rem 1.15rem;
            margin-top: 0.65rem;
            color: #1B2A24;
        }

        /* Tactile 1-5 Likert pills */
        div[data-testid="stPills"] button {
            background-color: #F6F9F7 !important;
            border: 1px solid #DCE6DF !important;
            border-radius: 10px !important;
            color: #1B2A24 !important;
            font-weight: 500 !important;
            padding: 0.42rem 0.95rem !important;
            transition: all 0.16s ease;
        }

        div[data-testid="stPills"] button:hover {
            border-color: #52B788 !important;
            background-color: #E9F5EE !important;
        }

        div[data-testid="stPills"] button[aria-pressed="true"] {
            background-color: #2D6A4F !important;
            border-color: #2D6A4F !important;
            color: #FFFFFF !important;
            box-shadow: 0 3px 10px rgba(45, 106, 79, 0.22);
        }

        /* Action buttons */
        div.stButton > button {
            background-color: #FFFFFF;
            border: 1px solid #C5D6CB;
            color: #1B2A24;
            border-radius: 10px;
            font-weight: 500;
            transition: all 0.16s ease;
        }
        div.stButton > button:hover {
            border-color: #2D6A4F;
            background-color: #E9F5EE;
            color: #1B4332;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    if enable_particles:
        # Injects drifting pink blossom petals & sage leaves into the parent Streamlit window
        components.html(
            """
            <script>
            (function() {
                const parentDoc = window.parent.document;
                const existing = parentDoc.getElementById('botanical-particle-canvas');
                if (existing) existing.remove();

                const canvas = parentDoc.createElement('canvas');
                canvas.id = 'botanical-particle-canvas';
                canvas.style.position = 'fixed';
                canvas.style.top = '0';
                canvas.style.left = '0';
                canvas.style.width = '100vw';
                canvas.style.height = '100vh';
                canvas.style.pointerEvents = 'none';
                canvas.style.zIndex = '0';
                parentDoc.body.appendChild(canvas);

                const ctx = canvas.getContext('2d');
                let w = canvas.width = window.parent.innerWidth;
                let h = canvas.height = window.parent.innerHeight;

                window.parent.addEventListener('resize', () => {
                    w = canvas.width = window.parent.innerWidth;
                    h = canvas.height = window.parent.innerHeight;
                });

                const colors = ['#F9A8D4', '#FBCFE8', '#95D5B2', '#74C69D', '#F472B6'];
                const particles = Array.from({ length: 28 }, () => ({
                    x: Math.random() * w,
                    y: Math.random() * h,
                    r: 3.5 + Math.random() * 4.5,
                    vx: 0.25 + Math.random() * 0.45,
                    vy: 0.35 + Math.random() * 0.55,
                    angle: Math.random() * Math.PI * 2,
                    spin: (Math.random() - 0.5) * 0.02,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    isPetal: Math.random() > 0.35
                }));

                function draw() {
                    if (!parentDoc.getElementById('botanical-particle-canvas')) return;
                    ctx.clearRect(0, 0, w, h);
                    for (const p of particles) {
                        p.x += p.vx + Math.sin(p.angle) * 0.25;
                        p.y += p.vy;
                        p.angle += p.spin;

                        if (p.y > h + 15) { p.y = -15; p.x = Math.random() * w; }
                        if (p.x > w + 15) { p.x = -15; }

                        ctx.save();
                        ctx.translate(p.x, p.y);
                        ctx.rotate(p.angle);
                        ctx.globalAlpha = 0.55;
                        ctx.fillStyle = p.color;
                        ctx.beginPath();
                        if (p.isPetal) {
                            ctx.ellipse(0, 0, p.r * 1.2, p.r * 0.75, 0, 0, Math.PI * 2);
                        } else {
                            ctx.ellipse(0, 0, p.r * 1.5, p.r * 0.55, 0.4, 0, Math.PI * 2);
                        }
                        ctx.fill();
                        ctx.restore();
                    }
                    requestAnimationFrame(draw);
                }
                draw();
            })();
            </script>
            """,
            height=0,
            width=0,
        )
    else:
        components.html(
            """
            <script>
            const existing = window.parent.document.getElementById('botanical-particle-canvas');
            if (existing) existing.remove();
            </script>
            """,
            height=0,
            width=0,
        )


def render_blooming_tree_hero(n_respondents: int):
    tree_svg = """
    <svg width="135" height="135" viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
      <!-- Ground fallen petals -->
      <ellipse cx="100" cy="184" rx="68" ry="6" fill="#D8F3DC"/>
      <circle cx="62" cy="183" r="2.5" fill="#F472B6"/>
      <circle cx="78" cy="185" r="2.2" fill="#52B788"/>
      <circle cx="122" cy="184" r="2.6" fill="#F9A8D4"/>
      <circle cx="138" cy="182" r="2.2" fill="#74C69D"/>
      <!-- Trunk & branches -->
      <path d="M94 184 C95 150, 96 125, 92 98 L72 78 M98 112 L124 82 M100 184 C101 148, 103 122, 106 96"
            stroke="#5C4033" stroke-width="8" stroke-linecap="round"/>
      <path d="M92 98 L68 72 M103 102 L130 76 M99 90 L98 62"
            stroke="#5C4033" stroke-width="4.5" stroke-linecap="round"/>
      <!-- Layered sage & emerald canopy -->
      <circle cx="100" cy="72" r="52" fill="#40916C"/>
      <circle cx="68" cy="84" r="34" fill="#52B788"/>
      <circle cx="132" cy="84" r="34" fill="#52B788"/>
      <circle cx="84" cy="54" r="32" fill="#74C69D"/>
      <circle cx="118" cy="56" r="30" fill="#74C69D"/>
      <circle cx="100" cy="78" r="36" fill="#95D5B2" fill-opacity="0.55"/>
      <!-- Pink blossoms on canopy -->
      <circle cx="72" cy="66" r="4" fill="#FBCFE8"/><circle cx="72" cy="66" r="1.5" fill="#EC4899"/>
      <circle cx="96" cy="44" r="4.5" fill="#FBCFE8"/><circle cx="96" cy="44" r="1.6" fill="#EC4899"/>
      <circle cx="124" cy="62" r="4" fill="#FBCFE8"/><circle cx="124" cy="62" r="1.5" fill="#EC4899"/>
      <circle cx="60" cy="90" r="3.8" fill="#FBCFE8"/><circle cx="60" cy="90" r="1.4" fill="#EC4899"/>
      <circle cx="112" cy="84" r="4.2" fill="#FBCFE8"/><circle cx="112" cy="84" r="1.5" fill="#EC4899"/>
      <circle cx="138" cy="88" r="3.8" fill="#FBCFE8"/><circle cx="138" cy="88" r="1.4" fill="#EC4899"/>
      <circle cx="88" cy="78" r="4" fill="#FBCFE8"/><circle cx="88" cy="78" r="1.5" fill="#EC4899"/>
      <!-- Drifting blossom petals -->
      <ellipse cx="42" cy="122" rx="3.5" ry="2" transform="rotate(-25 42 122)" fill="#F9A8D4"/>
      <ellipse cx="156" cy="118" rx="3.5" ry="2" transform="rotate(30 156 118)" fill="#F9A8D4"/>
      <ellipse cx="148" cy="144" rx="3" ry="1.8" transform="rotate(-15 148 144)" fill="#74C69D"/>
      <ellipse cx="52" cy="148" rx="3" ry="1.8" transform="rotate(20 52 148)" fill="#95D5B2"/>
    </svg>
    """
    st.markdown(
        f"""
        <div class="botanical-hero">
            <div>
                <div class="botanical-kicker">🌿 University Wellness & Psychometric Observatory</div>
                <h1 style="margin:0 0 0.35rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2rem; color:#1B4332;">
                    Student Stress Check
                </h1>
                <p style="margin:0; font-size:0.95rem; color:#52665D; line-height:1.55;">
                    Reflect on how university life is affecting you and compare your profile with
                    <strong>{n_respondents} surveyed university students</strong> in a calm, private workspace.
                </p>
            </div>
            <div style="flex-shrink:0;">{tree_svg}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
