import streamlit as st

st.set_page_config(page_title="Match My Shirt", page_icon="👕", layout="centered")

# Simple mobile-app style tweaks
st.markdown(
    """
    <style>
        .block-container {max-width: 420px; padding-top: 1.5rem; padding-bottom: 2rem;}
        .card {
            background-color: #f8f9fa;
            border: 1px solid #e0e0e0;
            border-radius: 12px;
            padding: 16px;
            margin-bottom: 12px;
        }
        .badge-sale {
            background-color: #ff4b4b;
            color: white;
            padding: 3px 8px;
            border-radius: 6px;
            font-size: 0.78rem;
            font-weight: 600;
        }
        .badge-match {
            background-color: #0f766e;
            color: white;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
        }
        .badge-warn {
            background-color: #b45309;
            color: white;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 0.85rem;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Mock garment measurement database (chest, shoulder, length in inches)
BRAND_SPECS = {
    "Brand A": {
        "S": {"chest": 38.0, "shoulder": 16.5, "length": 27.0},
        "M": {"chest": 40.0, "shoulder": 17.5, "length": 28.0},
        "L": {"chest": 42.0, "shoulder": 18.5, "length": 29.0},
        "XL": {"chest": 44.0, "shoulder": 19.5, "length": 30.0},
    },
    "Brand B (UrbanFit)": {
        "S": {"chest": 37.0, "shoulder": 16.0, "length": 26.5},
        "M": {"chest": 39.0, "shoulder": 17.0, "length": 27.5},
        "L": {"chest": 41.0, "shoulder": 18.0, "length": 28.5},
        "XL": {"chest": 43.0, "shoulder": 19.0, "length": 29.5},
    },
    "Roadster (Mock)": {
        "S": {"chest": 38.5, "shoulder": 16.8, "length": 27.0},
        "M": {"chest": 40.5, "shoulder": 17.8, "length": 28.0},
        "L": {"chest": 42.5, "shoulder": 18.8, "length": 29.0},
        "XL": {"chest": 44.5, "shoulder": 19.8, "length": 30.0},
    },
}

# Product catalog (including one unbranded item with missing specs for error recovery)
PRODUCTS = {
    "Casual Oxford Shirt (Slim-Regular)": {
        "price": 699,
        "brand": "NewTrend Apparel",
        "timer": "Sale ends in 2 hrs",
        "has_specs": True,
        "specs": {
            "S": {"chest": 36.5, "shoulder": 16.0, "length": 26.5},
            "M": {"chest": 38.5, "shoulder": 17.0, "length": 27.5},
            "L": {"chest": 40.2, "shoulder": 17.7, "length": 28.2},
            "XL": {"chest": 42.5, "shoulder": 18.7, "length": 29.0},
        },
        "emoji": "👔",
    },
    "Unbranded Graphic Tee (Zero Reviews)": {
        "price": 399,
        "brand": "Local Streetwear Seller",
        "timer": "Flash Deal",
        "has_specs": False,
        "specs": None,
        "emoji": "👕",
    },
}

ALLOWANCE = 3500

# Initialize session state
if "screen" not in st.session_state:
    st.session_state.screen = "listing"
if "selected_product" not in st.session_state:
    st.session_state.selected_product = "Casual Oxford Shirt (Slim-Regular)"
if "anchor_brand" not in st.session_state:
    st.session_state.anchor_brand = "Brand A"
if "anchor_size" not in st.session_state:
    st.session_state.anchor_size = "M"
if "fit_pref" not in st.session_state:
    st.session_state.fit_pref = "Regular"
if "matched_size" not in st.session_state:
    st.session_state.matched_size = None
if "match_note" not in st.session_state:
    st.session_state.match_note = ""


def go_to(screen_name: str):
    st.session_state.screen = screen_name
    st.rerun()


def calculate_match(product_specs, anchor_brand, anchor_size, fit_pref):
    ref = BRAND_SPECS[anchor_brand][anchor_size]
    # Small fit preference offset in inches
    offset = {"Slim": -0.5, "Regular": 0.0, "Loose": 1.2}[fit_pref]
    target_chest = ref["chest"] + offset

    best_size, best_diff = None, 999.0
    for size, dims in product_specs.items():
        diff = abs(dims["chest"] - target_chest)
        if diff < best_diff:
            best_diff = diff
            best_size = size

    matched_dims = product_specs[best_size]
    chest_gap = round(matched_dims["chest"] - ref["chest"], 1)
    shoulder_gap = round(matched_dims["shoulder"] - ref["shoulder"], 1)

    note = (
        f"Matches your {anchor_brand} ({anchor_size}, {fit_pref} Fit) "
        f"within ±{max(abs(chest_gap), abs(shoulder_gap)):.1f} in "
        f"(chest {matched_dims['chest']} in vs {ref['chest']} in, "
        f"shoulder {matched_dims['shoulder']} in vs {ref['shoulder']} in)."
    )
    return best_size, note


# Top app header
st.markdown("### 👕 Match My Shirt")
st.caption("Cross-Brand Size Translator • Zero Measuring Tape Needed")

# Quick navigation bar so you can jump to screens during your demo if needed
with st.expander("Prototype Screen Switcher (Demo Helper)", expanded=False):
    cols = st.columns(5)
    labels = [
        ("1. Shop", "listing"),
        ("2. Picker", "picker"),
        ("3. Match", "result"),
        ("4. Cart", "cart"),
        ("5. Fallback", "fallback"),
    ]
    for col, (lbl, target) in zip(cols, labels):
        if col.button(lbl, use_container_width=True):
            if target == "fallback":
                st.session_state.selected_product = "Unbranded Graphic Tee (Zero Reviews)"
            go_to(target)

st.divider()

product = PRODUCTS[st.session_state.selected_product]

# ---------------- SCREEN 1: PRODUCT LISTING ----------------
if st.session_state.screen == "listing":
    st.markdown("#### Screen 1: Product Listing")

    # Allow switching between normal shirt and unbranded tee (to trigger fallback)
    chosen = st.selectbox(
        "Demo Item (Switch to test missing specs):",
        list(PRODUCTS.keys()),
        index=list(PRODUCTS.keys()).index(st.session_state.selected_product),
    )
    if chosen != st.session_state.selected_product:
        st.session_state.selected_product = chosen
        st.session_state.matched_size = None
        st.rerun()

    st.markdown(
        f"""
        <div class="card">
            <div style="font-size: 4rem; text-align: center; padding: 12px 0;">{product['emoji']}</div>
            <span class="badge-sale">{product['timer']}</span>
            <h3 style="margin: 8px 0 2px 0;">{st.session_state.selected_product}</h3>
            <p style="color: #555; margin: 0 0 6px 0;">{product['brand']}</p>
            <h2 style="margin: 0;">₹{product['price']}</h2>
            <p style="font-size: 0.85rem; color: #666; margin-top: 6px;">
                Monthly allowance remaining: ₹{ALLOWANCE} • Hostel room, no tape measure
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("**Select Size:**")
    size_cols = st.columns(4)
    for col, sz in zip(size_cols, ["S", "M", "L", "XL"]):
        is_match = st.session_state.matched_size == sz
        btn_label = f"{sz} ✓" if is_match else sz
        if col.button(btn_label, use_container_width=True, type="primary" if is_match else "secondary"):
            st.session_state.matched_size = sz

    st.info("Not sure between M and L? Avoid locking pocket money in a 5–7 day refund.")

    if st.button("📏 Match My Shirt (No Tape)", type="primary", use_container_width=True):
        if product["has_specs"]:
            go_to("picker")
        else:
            go_to("fallback")

# ---------------- SCREEN 2: ANCHOR PICKER ----------------
elif st.session_state.screen == "picker":
    st.markdown("#### Screen 2: Known-Brand Anchor Picker")
    st.caption("Pick one shirt already in your hostel cupboard that fits well.")

    with st.container(border=True):
        anchor_brand = st.selectbox(
            "1. Select a brand you already wear",
            list(BRAND_SPECS.keys()),
            index=list(BRAND_SPECS.keys()).index(st.session_state.anchor_brand),
        )
        anchor_size = st.radio(
            "2. Your size in that brand",
            ["S", "M", "L", "XL"],
            index=["S", "M", "L", "XL"].index(st.session_state.anchor_size),
            horizontal=True,
        )
        fit_pref = st.radio(
            "3. Preferred fit",
            ["Slim", "Regular", "Loose"],
            index=["Slim", "Regular", "Loose"].index(st.session_state.fit_pref),
            horizontal=True,
        )

    c1, c2 = st.columns(2)
    if c1.button("← Back", use_container_width=True):
        go_to("listing")
    if c2.button("Find My Match →", type="primary", use_container_width=True):
        st.session_state.anchor_brand = anchor_brand
        st.session_state.anchor_size = anchor_size
        st.session_state.fit_pref = fit_pref
        sz, note = calculate_match(product["specs"], anchor_brand, anchor_size, fit_pref)
        st.session_state.matched_size = sz
        st.session_state.match_note = note
        go_to("result")

# ---------------- SCREEN 3: MATCH RESULT CARD ----------------
elif st.session_state.screen == "result":
    st.markdown("#### Screen 3: Single-Size Match Result")

    if not st.session_state.matched_size:
        sz, note = calculate_match(
            PRODUCTS["Casual Oxford Shirt (Slim-Regular)"]["specs"],
            st.session_state.anchor_brand,
            st.session_state.anchor_size,
            st.session_state.fit_pref,
        )
        st.session_state.matched_size = sz
        st.session_state.match_note = note

    st.markdown(
        f"""
        <div class="card">
            <span class="badge-match">RECOMMENDED FOR YOU</span>
            <h1 style="margin: 10px 0 4px 0;">Order Size {st.session_state.matched_size}</h1>
            <p style="font-size: 0.95rem; margin-bottom: 8px;">{st.session_state.match_note}</p>
            <hr style="border: none; border-top: 1px solid #ddd; margin: 10px 0;">
            <p style="font-size: 0.85rem; color: #333; margin: 0;">
                <b>Why not M?</b> In this brand, Size M runs tighter around the chest &amp; shoulders.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    if c1.button("Change Anchor Shirt", use_container_width=True):
        go_to("picker")
    if c2.button(
        f"Select Size {st.session_state.matched_size} & Checkout",
        type="primary",
        use_container_width=True,
    ):
        go_to("cart")

# ---------------- SCREEN 4: CART & ORDER CONFIRMATION ----------------
elif st.session_state.screen == "cart":
    st.markdown("#### Screen 4: Cart & Single-Size Confirmation")
    chosen_size = st.session_state.matched_size or "L"
    remaining = ALLOWANCE - product["price"]

    st.success(f"Order Confirmed! Only **1 size (Size {chosen_size})** ordered.")

    st.markdown(
        f"""
        <div class="card">
            <p style="margin: 0 0 6px 0;"><b>Item:</b> {st.session_state.selected_product}</p>
            <p style="margin: 0 0 6px 0;"><b>Size:</b> {chosen_size} &nbsp;|&nbsp; <b>Qty:</b> 1</p>
            <p style="margin: 0 0 6px 0;"><b>Total Paid (Simulated):</b> ₹{product['price']}</p>
            <p style="margin: 0; color: #0f766e;"><b>Allowance Still Free:</b> ₹{remaining} / ₹{ALLOWANCE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        f"Saved **{st.session_state.anchor_brand} — Size {st.session_state.anchor_size} ({st.session_state.fit_pref})** "
        "for one-tap future size checks."
    )

    if st.button("Test Unexpected Situation (Missing Spec Sheet) →", use_container_width=True):
        st.session_state.selected_product = "Unbranded Graphic Tee (Zero Reviews)"
        go_to("fallback")

    if st.button("← Back to Shop", use_container_width=True):
        st.session_state.selected_product = "Casual Oxford Shirt (Slim-Regular)"
        go_to("listing")

# ---------------- SCREEN 5: UNEXPECTED SITUATION / FALLBACK ----------------
elif st.session_state.screen == "fallback":
    st.markdown("#### Screen 5: Recovery State (Missing Spec Sheet)")

    st.markdown(
        """
        <div class="card">
            <span class="badge-warn">SPEC SHEET MISSING</span>
            <h3 style="margin: 10px 0 4px 0;">We won't guess your size</h3>
            <p style="font-size: 0.92rem; color: #444; margin: 0;">
                This unbranded seller has not uploaded a verified garment measurement table.
                Instead of giving a risky recommendation, try one of the safe options below.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button('📸 View 5\'8" Buyer Photos', type="primary", use_container_width=True):
        st.write("**Verified Peer Fit Notes (Mock Data — Height: 5'8\", Regular Build):**")
        p1, p2 = st.columns(2)
        with p1:
            st.container(border=True).markdown("👤 **Buyer 1 (5'8\", M)**\n\n*\"Fits slightly snug around shoulders after wash.\"*")
        with p2:
            st.container(border=True).markdown("👤 **Buyer 2 (5'8\", L)**\n\n*\"Relaxed regular drape, good for hostel wear.\"*")

    if st.button("← Return to Verified Shirt Listing", use_container_width=True):
        st.session_state.selected_product = "Casual Oxford Shirt (Slim-Regular)"
        go_to("listing")
