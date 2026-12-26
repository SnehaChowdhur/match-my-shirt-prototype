# match-my-shirt-prototype
For those who struggle in selecting size while shopping dress online, especially the hostel students or college students of age group 18 to 21 years who always doesn't carry any measuring tape or any such measuring accessories all the time.
The project is deployed and working live on: https://match-my-shirt-prototype.onrender.com/
CDI website
# Match My Shirt — Cross-Brand Size Translator

A clickable Design Thinking prototype built with **Python** and **Streamlit** for **Assignment 6 (Prototyping for Engineers)** under the **Consumer Demand Intelligence** project.

## Problem Statement
Budget-conscious college students shopping for clothes on mobile apps lack a measuring tape in hostels and struggle with inconsistent S/M/L labels and abstract inch/cm size charts—leading to guesswork, double-ordering during flash sales, or cart abandonment.

## What This Prototype Demonstrates
1. **Product Listing & Trigger:** Casual Oxford Shirt (₹699) with a flash-sale timer and a prominent **"Match My Shirt (No Tape)"** button.
2. **Known-Brand Anchor Picker:** Select one well-fitting brand/size already in the user's wardrobe plus fit preference (`Slim` / `Regular` / `Loose`).
3. **Single-Size Match Result:** Recommends one size with a plain chest/shoulder match note (e.g., `±0.5 in`).
4. **Cart & Single-Size Confirmation:** Confirms a 1-size order (₹699) while showing remaining monthly allowance (₹2,801 / ₹3,500) and saving the anchor shirt for future checks.
5. **Unexpected Situation / Recovery State:** When an unbranded tee has a missing spec sheet, the app avoids guessing and redirects the user to `5'8"` peer buyer photos.

## Tech Stack
- Python 3
- Streamlit (UI + `st.session_state` navigation + embedded HTML/CSS)
- Mock garment measurement dictionaries (no live backend, database, or real payment gateway)

## How to Run Locally
    pip install -r requirements.txt
    streamlit run app.py

## Team Members (B.Tech CSE — AI & ML, 2026–27)
- Sneha Chowdhury (241003003092)
- Subhangi Saha (241003003003)
- Maitreyee Mukherjee (241003003022)
- Kabita Debnath (241003003203)
