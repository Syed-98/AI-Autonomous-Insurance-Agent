"""
Streamlit Web Interface for FNOL Processing Agent
Allows users to upload FNOL documents and view processing results
"""

import streamlit as st
import json
import os
import tempfile
from fnol_agent import FNOLAgent

# Page configuration
st.set_page_config(
    page_title="FNOL Claims Processing Agent",
    page_icon="🚗",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .route-badge {
        padding: 0.5rem 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        font-size: 1.2rem;
        text-align: center;
        margin: 1rem 0;
    }
    .fast-track {
        background-color: #d4edda;
        color: #155724;
    }
    .manual-review {
        background-color: #fff3cd;
        color: #856404;
    }
    .investigation {
        background-color: #f8d7da;
        color: #721c24;
    }
    .specialist-queue {
        background-color: #d1ecf1;
        color: #0c5460;
    }
    .standard-processing {
        background-color: #e2e3e5;
        color: #383d41;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🚗 FNOL Claims Processing Agent</div>', unsafe_allow_html=True)
st.markdown("---")

# Introduction
with st.expander("ℹ️ About this Application", expanded=False):
    st.write("""
    This application processes **First Notice of Loss (FNOL)** documents and automatically:
    - Extracts key fields from insurance claim forms
    - Identifies missing or inconsistent information
    - Routes claims to the appropriate workflow
    - Provides reasoning for routing decisions
    
    **Supported formats:** PDF, TXT
    """)

# File uploader
st.subheader("📤 Upload FNOL Document")
uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=['pdf', 'txt'],
    help="Upload an FNOL document to process"
)

# Sample documents section
st.sidebar.header("📋 Sample Documents")
st.sidebar.write("Try the agent with sample documents:")

sample_dir = "sample_documents"
if os.path.exists(sample_dir):
    sample_files = [f for f in os.listdir(sample_dir) if f.endswith('.txt')]
    selected_sample = st.sidebar.selectbox(
        "Select a sample document",
        ["None"] + sample_files
    )
    
    if selected_sample != "None":
        if st.sidebar.button("Process Sample Document"):
            sample_path = os.path.join(sample_dir, selected_sample)
            
            # Read sample file content
            with open(sample_path, 'rb') as f:
                file_content = f.read()
            
            # Create a mock uploaded file object
            class MockUploadedFile:
                def __init__(self, name, content):
                    self.name = name
                    self._content = content
                
                def read(self):
                    return self._content
            
            uploaded_file = MockUploadedFile(selected_sample, file_content)

# Process document
if uploaded_file is not None:
    st.markdown("---")
    st.subheader("⚙️ Processing Document...")
    
    # Create a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
        tmp_file.write(uploaded_file.read())
        tmp_path = tmp_file.name
    
    try:
        # Initialize agent and process
        with st.spinner("Analyzing document..."):
            agent = FNOLAgent()
            result = agent.process_document(tmp_path)
        
        st.success("✅ Document processed successfully!")
        
        # Display routing decision prominently
        st.markdown("---")
        st.subheader("🎯 Routing Decision")
        
        route = result['recommendedRoute']
        reasoning = result['reasoning']
        
        # Style the route badge based on the route type
        route_class = route.replace('-', '-')
        st.markdown(
            f'<div class="route-badge {route_class}">{route.upper()}</div>',
            unsafe_allow_html=True
        )
        
        st.info(f"**Reasoning:** {reasoning}")
        
        # Display missing fields if any
        if result['missingFields']:
            st.markdown("---")
            st.subheader("⚠️ Missing Fields")
            cols = st.columns(3)
            for idx, field in enumerate(result['missingFields']):
                with cols[idx % 3]:
                    st.warning(f"❌ {field}")
        
        # Display extracted fields
        st.markdown("---")
        st.subheader("📊 Extracted Fields")
        
        # Organize fields into categories
        extracted = result['extractedFields']
        
        # Policy Information
        with st.expander("📋 Policy Information", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Policy Number:** {extracted.get('policyNumber', 'N/A')}")
                st.write(f"**Policyholder:** {extracted.get('policyholderName', 'N/A')}")
            with col2:
                st.write(f"**Effective Dates:** {extracted.get('effectiveDates', 'N/A')}")
                st.write(f"**Claim Type:** {extracted.get('claimType', 'N/A')}")
        
        # Incident Information
        with st.expander("🚨 Incident Information", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Date of Loss:** {extracted.get('dateOfLoss', 'N/A')}")
                st.write(f"**Time of Loss:** {extracted.get('timeOfLoss', 'N/A')}")
            with col2:
                st.write(f"**Location:** {extracted.get('locationOfLoss', 'N/A')}")
            
            if extracted.get('description'):
                st.write(f"**Description:** {extracted.get('description')}")
        
        # Asset Details
        with st.expander("🚗 Asset Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Asset Type:** {extracted.get('assetType', 'N/A')}")
                st.write(f"**VIN:** {extracted.get('vin', 'N/A')}")
                st.write(f"**Vehicle:** {extracted.get('vehicleYear', 'N/A')} {extracted.get('vehicleMake', 'N/A')} {extracted.get('vehicleModel', 'N/A')}")
            with col2:
                damage = extracted.get('estimatedDamage')
                if damage is not None:
                    st.write(f"**Estimated Damage:** ${damage:,.2f}")
                else:
                    st.write(f"**Estimated Damage:** N/A")
                st.write(f"**Plate Number:** {extracted.get('plateNumber', 'N/A')}")
        
        # Contact Information
        with st.expander("📞 Contact Information", expanded=False):
            contact = extracted.get('contactDetails', {})
            if contact:
                st.write(f"**Phone:** {contact.get('phone', 'N/A')}")
                st.write(f"**Email:** {contact.get('email', 'N/A')}")
            else:
                st.write("No contact details extracted")
        
        # Additional Information
        with st.expander("📎 Additional Information", expanded=False):
            st.write(f"**Claimant:** {extracted.get('claimant', 'N/A')}")
            
            third_parties = extracted.get('thirdParties', [])
            if third_parties:
                st.write(f"**Third Parties:** {', '.join(third_parties)}")
            
            attachments = extracted.get('attachments', [])
            if attachments:
                st.write(f"**Attachments:** {', '.join(attachments)}")
        
        # JSON output
        st.markdown("---")
        st.subheader("📄 JSON Output")
        st.json(result)
        
        # Download button
        json_str = json.dumps(result, indent=2, ensure_ascii=False)
        st.download_button(
            label="⬇️ Download JSON Result",
            data=json_str,
            file_name=f"fnol_result_{uploaded_file.name}.json",
            mime="application/json"
        )
        
    except Exception as e:
        st.error(f"❌ Error processing document: {str(e)}")
        st.exception(e)
    
    finally:
        # Clean up temporary file
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

else:
    # Show instructions when no file is uploaded
    st.info("👆 Please upload an FNOL document to begin processing, or select a sample document from the sidebar.")
    
    # Show routing rules
    st.markdown("---")
    st.subheader("📖 Routing Rules")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🟢 Fast-Track**")
        st.write("• Estimated damage < $25,000")
        st.write("• All mandatory fields present")
        
        st.markdown("**🟡 Manual Review**")
        st.write("• Missing mandatory fields")
        st.write("• Incomplete information")
    
    with col2:
        st.markdown("**🔴 Investigation**")
        st.write("• Fraud-related keywords detected")
        st.write("• Suspicious patterns")
        
        st.markdown("**🔵 Specialist Queue**")
        st.write("• Injury claims")
        st.write("• Medical treatment required")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>Built with Streamlit • FNOL Processing Agent v1.0<br>Made by Syed Aman Rukhsar</div>",
    unsafe_allow_html=True
)
