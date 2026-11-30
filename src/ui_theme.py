import streamlit as st
import streamlit.components.v1 as components


def apply_botanical_theme(enable_particles: bool = True):
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        /* Calm warm alabaster background */
        .stApp {
            background-color: #F6F9F7;
            background-image:
                radial-gradient(circle at 12% 15%, rgba(216, 243, 220, 0.55) 0%, transparent 45%),
                radial-gradient(circle at 88% 82%, rgba(251, 207, 232, 0.30) 0%, transparent 42%);
            color: #1B2A24;
            font-family: 'Inter', sans-serif;
        }

        /* Sidebar soft botanical tint */
        section[data-testid="stSidebar"] {
            background-color: #EFF5F1;
            border-right: 1px solid #DCE6DF;
        }

        /* Hero banner with blooming blossom tree */
        .botanical-hero {
            background: linear-gradient(135deg, #FFFFFF 0%, #E9F5EE 100%);
            border: 1px solid #DCE6DF;
            border-radius: 18px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 8px 24px rgba(27, 67, 50, 0.06);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.5rem;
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
            padding: 1.25rem 1.4rem;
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
        components.html(
            """
            <script>
            (function() {
                const parentDoc = window.parent.document;
                let canvas = parentDoc.getElementById('botanical-particle-canvas');
                if (canvas) return;

                canvas = parentDoc.createElement('canvas');
                canvas.id = 'botanical-particle-canvas';
                canvas.style.position = 'fixed';
                canvas.style.top = '0';
                canvas.style.left = '0';
                canvas.style.width = '100vw';
                canvas.style.height = '100vh';
                canvas.style.pointerEvents = 'none';
                canvas.style.zIndex = '9999';
                parentDoc.body.appendChild(canvas);

                const ctx = canvas.getContext('2d');
                let w = canvas.width = window.parent.innerWidth;
                let h = canvas.height = window.parent.innerHeight;

                window.parent.addEventListener('resize', () => {
                    w = canvas.width = window.parent.innerWidth;
                    h = canvas.height = window.parent.innerHeight;
                });

                const colors = ['#F9A8D4', '#FBCFE8', '#95D5B2', '#74C69D', '#F472B6'];
                const particles = Array.from({ length: 32 }, () => ({
                    x: Math.random() * w,
                    y: Math.random() * h,
                    r: 4 + Math.random() * 4.5,
                    vx: 0.25 + Math.random() * 0.45,
                    vy: 0.35 + Math.random() * 0.55,
                    angle: Math.random() * Math.PI * 2,
                    spin: (Math.random() - 0.5) * 0.025,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    isPetal: Math.random() > 0.35
                }));

                function draw() {
                    if (!parentDoc.getElementById('botanical-particle-canvas')) return;
                    ctx.clearRect(0, 0, w, h);
                    for (const p of particles) {
                        p.x += p.vx + Math.sin(p.angle) * 0.3;
                        p.y += p.vy;
                        p.angle += p.spin;

                        if (p.y > h + 15) { p.y = -15; p.x = Math.random() * w; }
                        if (p.x > w + 15) { p.x = -15; }

                        ctx.save();
                        ctx.translate(p.x, p.y);
                        ctx.rotate(p.angle);
                        ctx.globalAlpha = 0.65;
                        ctx.fillStyle = p.color;
                        ctx.beginPath();
                        if (p.isPetal) {
                            ctx.ellipse(0, 0, p.r * 1.25, p.r * 0.78, 0, 0, Math.PI * 2);
                        } else {
                            ctx.ellipse(0, 0, p.r * 1.55, p.r * 0.55, 0.4, 0, Math.PI * 2);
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


def render_blooming_tree_hero(
    title: str,
    subtitle: str,
    kicker: str = "🌿 University Wellness & Psychometric Observatory",
):
    tree_svg = """
    <svg width="165" height="165" viewBox="0 0 220 220" fill="none" xmlns="http://www.w3.org/2000/svg">
      <!-- Ground shadow & fallen blossoms -->
      <ellipse cx="110" cy="202" rx="82" ry="7" fill="#D8F3DC"/>
      <circle cx="58" cy="201" r="3" fill="#F472B6"/>
      <circle cx="76" cy="203" r="2.5" fill="#52B788"/>
      <circle cx="92" cy="200" r="2.8" fill="#F9A8D4"/>
      <circle cx="128" cy="202" r="3" fill="#F9A8D4"/>
      <circle cx="146" cy="200" r="2.5" fill="#74C69D"/>
      <circle cx="162" cy="203" r="2.8" fill="#F472B6"/>

      <!-- Trunk & spreading branches -->
      <path d="M103 202 C104 162, 105 135, 100 105 L74 82 M108 122 L140 86 M111 202 C112 160, 114 132, 118 103"
            stroke="#5C4033" stroke-width="10" stroke-linecap="round"/>
      <path d="M100 105 L68 74 M114 110 L148 78 M109 98 L108 62 M86 92 L62 96 M128 94 L156 96"
            stroke="#5C4033" stroke-width="5" stroke-linecap="round"/>

      <!-- Full layered sage & emerald canopy -->
      <circle cx="110" cy="78" r="62" fill="#2D6A4F"/>
      <circle cx="70" cy="92" r="40" fill="#40916C"/>
      <circle cx="150" cy="92" r="40" fill="#40916C"/>
      <circle cx="90" cy="54" r="38" fill="#52B788"/>
      <circle cx="132" cy="56" r="36" fill="#52B788"/>
      <circle cx="110" cy="84" r="44" fill="#74C69D" fill-opacity="0.65"/>
      <circle cx="82" cy="76" r="28" fill="#95D5B2" fill-opacity="0.5"/>
      <circle cx="138" cy="78" r="28" fill="#95D5B2" fill-opacity="0.5"/>

      <!-- Pink blossoms across canopy -->
      <g fill="#FBCFE8">
        <circle cx="74" cy="68" r="5"/><circle cx="104" cy="42" r="5.5"/><circle cx="138" cy="64" r="5"/>
        <circle cx="58" cy="98" r="4.8"/><circle cx="122" cy="92" r="5.2"/><circle cx="156" cy="96" r="4.8"/>
        <circle cx="94" cy="82" r="5"/><circle cx="116" cy="66" r="4.5"/><circle cx="82" cy="108" r="4.5"/>
        <circle cx="142" cy="108" r="4.5"/><circle cx="108" cy="104" r="4.5"/><circle cx="126" cy="44" r="4.5"/>
      </g>
      <g fill="#EC4899">
        <circle cx="74" cy="68" r="1.8"/><circle cx="104" cy="42" r="2"/><circle cx="138" cy="64" r="1.8"/>
        <circle cx="58" cy="98" r="1.7"/><circle cx="122" cy="92" r="1.9"/><circle cx="156" cy="96" r="1.7"/>
        <circle cx="94" cy="82" r="1.8"/><circle cx="116" cy="66" r="1.6"/><circle cx="82" cy="108" r="1.6"/>
        <circle cx="142" cy="108" r="1.6"/><circle cx="108" cy="104" r="1.6"/><circle cx="126" cy="44" r="1.6"/>
      </g>

      <!-- Drifting petals & leaves around tree -->
      <ellipse cx="36" cy="132" rx="4.5" ry="2.5" transform="rotate(-25 36 132)" fill="#F9A8D4"/>
      <ellipse cx="182" cy="126" rx="4.5" ry="2.5" transform="rotate(30 182 126)" fill="#F9A8D4"/>
      <ellipse cx="172" cy="158" rx="4" ry="2.2" transform="rotate(-15 172 158)" fill="#74C69D"/>
      <ellipse cx="46" cy="164" rx="4" ry="2.2" transform="rotate(20 46 164)" fill="#95D5B2"/>
      <ellipse cx="156" cy="176" rx="3.8" ry="2" transform="rotate(35 156 176)" fill="#FBCFE8"/>
      <ellipse cx="64" cy="180" rx="3.8" ry="2" transform="rotate(-30 64 180)" fill="#F9A8D4"/>
    </svg>
    """
    st.markdown(
        f"""
        <div class="botanical-hero">
            <div>
                <div class="botanical-kicker">{kicker}</div>
                <h1 style="margin:0 0 0.4rem 0; font-family:'Plus Jakarta Sans',sans-serif; font-size:2.05rem; color:#1B4332;">
                    {title}
                </h1>
                <p style="margin:0; font-size:0.96rem; color:#52665D; line-height:1.6;">
                    {subtitle}
                </p>
            </div>
            <div style="flex-shrink:0;">{tree_svg}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
