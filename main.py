import streamlit as st
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()
USERNAME = os.getenv("TWILIO_USERNAME")
PASSWORD = os.getenv("TWILIO_PASSWORD")

st.title("📱 Twilio Lookup (Basic Auth + .env + Country Selector)")

# Common country codes
country_codes = {
    "🇺🇸 United States (+1)": "+1",
    "🇵🇭 Philippines (+63)": "+63",
    "🇮🇳 India (+91)": "+91",
    "🇬🇧 United Kingdom (+44)": "+44",
    "🇨🇦 Canada (+1)": "+1",
    "🇦🇺 Australia (+61)": "+61"
}

# Select country code
selected_country = st.selectbox("Select Country", list(country_codes.keys()))
country_code = country_codes[selected_country]

# Enter local number (without country code)
local_number = st.text_input("Enter phone number (without country code, e.g., 9993541054)")

if st.button("Check Number"):
    if not USERNAME or not PASSWORD:
        st.error("⚠️ Missing credentials. Check your .env file.")
    elif not local_number:
        st.error("⚠️ Please enter a phone number.")
    else:
        phone_number = f"{country_code}{local_number}"
        # ✅ Only request supported field
        url = f"https://lookups.twilio.com/v2/PhoneNumbers/{phone_number}?Fields=line_type_intelligence"

        try:
            response = requests.get(url, auth=HTTPBasicAuth(USERNAME, PASSWORD))
            
            if response.status_code == 200:
                data = response.json()
                st.success(f"✅ Lookup successful for {phone_number}")
                
                # Display main fields safely
                st.write("**Phone Number:**", data.get("phone_number", "N/A"))
                st.write("**Country Code:**", data.get("country_code", "N/A"))
                st.write("**National Format:**", data.get("national_format", "N/A"))
                
                line_type_info = data.get("line_type_intelligence") or {}
                st.write("**Line Type:**", line_type_info.get("type", "N/A"))
                st.write("**Carrier:**", line_type_info.get("carrier_name", "N/A"))

                # Expandable section for raw JSON
                with st.expander("Raw JSON Response"):
                    st.json(data)
            else:
                st.error(f"❌ Lookup failed. Status: {response.status_code}")
                st.code(response.text, language="json")
        except Exception as e:
            st.error(f"❌ Error making request: {e}")
