import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="RFI Risk Assessment Tool",
    page_icon="📋",
    layout="wide"
)

# App title and description
st.title("📋 Clinical Trial RFI Risk Assessment Tool")
st.markdown("Identify and prevent common Regulatory Request for Information triggers before submission")

# Initialize our RFI database
def create_rfi_database():
    data = {
        'RFI_ID': ['RFI-001', 'RFI-002', 'RFI-003', 'RFI-004', 'RFI-005', 'RFI-006'],
        'Category': ['Protocol Design', 'Statistical', 'ICF', 'Protocol Design', 'Administrative', 'CMC'],
        'Trigger': [
            'Vague eligibility criteria for liver function',
            'Weak sample size justification', 
            'Missing required informed consent elements',
            'Unclear primary endpoint definition',
            'Missing signed Form FDA 1572',
            'Insufficient drug stability data'
        ],
        'Likelihood': ['High', 'High', 'Medium', 'High', 'Low', 'Medium'],
        'Impact': ['High', 'High', 'High', 'High', 'Medium', 'High'],
        'Therapeutic_Area': ['Oncology', 'All', 'All', 'Cardiology', 'All', 'All'],
        'Preventive_Action': [
            'Use specific numerical values (e.g., ALT < 3x ULN) instead of qualitative terms',
            'Include statistical power calculation with assumptions and references',
            'Use validated ICF template with all required regulatory sections',
            'Define endpoints using standardized criteria (e.g., RECIST, CHMP guidelines)',
            'Implement pre-submission form completion checklist',
            'Provide accelerated stability data and commitment for ongoing studies'
        ]
    }
    return pd.DataFrame(data)

# Load our RFI database
rfi_db = create_rfi_database()

# Display success message
st.success("🚀Anticipate RFIs. Eliminate Delays. Accelerate Clinical Success.")

# Create main tabs
tab1, tab2, tab3 = st.tabs(["🔍 Risk Assessment", "📚 Knowledge Base", "✅ Checklist"])

# TAB 1: Risk Assessment
with tab1:
    st.header("🔍 Study Risk Assessment")
    
    # Study information inputs
    col1, col2, col3 = st.columns(3)
    
    with col1:
        therapeutic_area = st.selectbox(
            "Therapeutic Area",
            ["Oncology", "Cardiology", "Neurology", "Immunology", "Endocrinology", "Other"],
            key="ta_assessment"
        )
    
    with col2:
        study_phase = st.selectbox(
            "Study Phase",
            ["Phase I", "Phase II", "Phase III", "Phase IV"],
            key="phase_assessment"
        )
    
    with col3:
        health_authority = st.multiselect(
            "Health Authorities",
            ["FDA", "EMA", "PMDA", "Health Canada", "NMPA", "TGA"],
            default=["FDA"],
            key="ha_assessment"
        )
    
    # Risk assessment results
    st.subheader("🎯 Identified RFI Risks")
    
    # Filter RFIs based on user input
    filtered_rfis = rfi_db[
        (rfi_db['Therapeutic_Area'] == therapeutic_area) | 
        (rfi_db['Therapeutic_Area'] == 'All')
    ]
    
    if filtered_rfis.empty:
        st.info("No specific risks identified for this therapeutic area. Review general risks in the Knowledge Base tab.")
    else:
        # Display each risk in an expandable section
        for _, rfi in filtered_rfis.iterrows():
            # Determine risk level and icon
            if rfi['Likelihood'] == 'High' and rfi['Impact'] == 'High':
                risk_icon = "🚨"
                risk_level = "HIGH RISK"
            elif rfi['Likelihood'] == 'High' or rfi['Impact'] == 'High':
                risk_icon = "⚠️"
                risk_level = "MEDIUM RISK"
            else:
                risk_icon = "ℹ️"
                risk_level = "LOW RISK"
            
            with st.expander(f"{risk_icon} {rfi['Trigger']} - {risk_level}"):
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.write(f"**Category:** {rfi['Category']}")
                    st.write(f"**Likelihood:** {rfi['Likelihood']} | **Impact:** {rfi['Impact']}")
                    st.write(f"**Preventive Action:** {rfi['Preventive_Action']}")
                
                with col2:
                    if risk_level == "HIGH RISK":
                        st.error("Immediate Attention Needed")
                    elif risk_level == "MEDIUM RISK":
                        st.warning("Review Before Submission")
                    else:
                        st.info("Monitor")
    
    # Summary statistics
    st.subheader("📊 Risk Summary")
    high_risks = len([r for _, r in filtered_rfis.iterrows() if r['Likelihood'] == 'High' and r['Impact'] == 'High'])
    total_risks = len(filtered_rfis)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Risks Identified", total_risks)
    with col2:
        st.metric("High Risks", high_risks)
    with col3:
        if total_risks > 0:
            risk_percentage = (high_risks / total_risks) * 100
            st.metric("High Risk %", f"{risk_percentage:.0f}%")

# TAB 2: Knowledge Base
with tab2:
    st.header("📚 RFI Knowledge Base")
    st.write("Complete database of historical RFI triggers and preventive actions")
    
    # Search and filter controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        search_term = st.text_input("🔍 Search triggers...", placeholder="e.g., eligibility, sample size, ICF")
    
    with col2:
        category_filter = st.multiselect(
            "Filter by category",
            options=rfi_db['Category'].unique(),
            default=rfi_db['Category'].unique()
        )
    
    with col3:
        risk_filter = st.multiselect(
            "Filter by risk level",
            options=['High', 'Medium', 'Low'],
            default=['High', 'Medium', 'Low']
        )
    
    # Apply filters
    filtered_db = rfi_db.copy()
    
    if search_term:
        filtered_db = filtered_db[filtered_db['Trigger'].str.contains(search_term, case=False, na=False)]
    
    if category_filter:
        filtered_db = filtered_db[filtered_db['Category'].isin(category_filter)]
    
    if risk_filter:
        filtered_db = filtered_db[filtered_db['Likelihood'].isin(risk_filter)]
    
    # Display the filtered database
    st.subheader(f"📋 Displaying {len(filtered_db)} RFI triggers")
    
    if not filtered_db.empty:
        display_columns = ['Category', 'Trigger', 'Likelihood', 'Impact', 'Therapeutic_Area', 'Preventive_Action']
        st.dataframe(filtered_db[display_columns], use_container_width=True, height=400)
    else:
        st.info("No RFI triggers match your filters. Try broadening your search.")
    
    # Quick stats
    st.subheader("📈 Knowledge Base Statistics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total RFI Triggers", len(rfi_db))
    with col2:
        high_count = len(rfi_db[rfi_db['Likelihood'] == 'High'])
        st.metric("High Likelihood", high_count)
    with col3:
        protocol_count = len(rfi_db[rfi_db['Category'] == 'Protocol Design'])
        st.metric("Protocol Issues", protocol_count)
    with col4:
        unique_categories = len(rfi_db['Category'].unique())
        st.metric("Categories", unique_categories)

# TAB 3: Checklist
with tab3:
    st.header("✅ Pre-Submission Readiness Checklist")
    st.write("Use this interactive checklist to verify your submission package completeness")
    
    # Checklist sections
    st.subheader("Protocol Review")
    
    protocol_items = [
        "Primary and secondary endpoints are precisely defined and measurable",
        "Eligibility criteria use specific numerical values (no ambiguous terms)",
        "Study procedures and assessments are aligned with endpoints",
        "Safety monitoring plan is robust and clearly described",
        "Statistical analysis plan is detailed and comprehensive",
        "Sample size justification includes statistical rationale and assumptions"
    ]
    
    st.subheader("Informed Consent Form (ICF) Review")
    
    icf_items = [
        "ICF includes all required local regulatory elements",
        "Risk language matches the current Investigator Brochure",
        "Language is at appropriate reading level (typically 6th-8th grade)",
        "Procedures and time commitments are accurately described",
        "Compensation and injury language is included if applicable"
    ]
    
    st.subheader("Administrative Review")
    
    admin_items = [
        "All required forms are completed and signed (e.g., FDA 1572, Financial Disclosure)",
        "Investigator CVs are current and complete",
        "Investigator Brochure is updated with latest safety data",
        "Clinical trial application form is fully completed",
        "All required certifications are included"
    ]
    
    # Combine all checklist items
    all_checklist_items = []
    all_checklist_items.extend([("Protocol", item) for item in protocol_items])
    all_checklist_items.extend([("ICF", item) for item in icf_items])
    all_checklist_items.extend([("Administrative", item) for item in admin_items])
    
    # Interactive checklist
    st.markdown("---")
    st.subheader("📝 Interactive Checklist")
    
    completed_count = 0
    section_completion = {"Protocol": 0, "ICF": 0, "Administrative": 0}
    section_total = {"Protocol": len(protocol_items), "ICF": len(icf_items), "Administrative": len(admin_items)}
    
    # Display checklist items by section
    for section, item in all_checklist_items:
        # Fixed: Added proper label to checkbox
        checked = st.checkbox(f"{section}: {item}", key=f"check_{section}_{item}")
        
        if checked:
            completed_count += 1
            section_completion[section] += 1
    
    # Progress tracking
    st.markdown("---")
    st.subheader("📊 Submission Readiness")
    
    total_items = len(all_checklist_items)
    completion_rate = completed_count / total_items if total_items > 0 else 0
    
    # Overall progress
    st.write("**Overall Completion**")
    st.progress(completion_rate)
    st.write(f"**{completed_count}/{total_items} items completed ({completion_rate:.0%})**")
    
    # Section progress
    st.write("**Section Completion**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        protocol_progress = section_completion["Protocol"] / section_total["Protocol"] if section_total["Protocol"] > 0 else 0
        st.write("Protocol Review")
        st.progress(protocol_progress)
        st.write(f"{section_completion['Protocol']}/{section_total['Protocol']}")
    
    with col2:
        icf_progress = section_completion["ICF"] / section_total["ICF"] if section_total["ICF"] > 0 else 0
        st.write("ICF Review")
        st.progress(icf_progress)
        st.write(f"{section_completion['ICF']}/{section_total['ICF']}")
    
    with col3:
        admin_progress = section_completion["Administrative"] / section_total["Administrative"] if section_total["Administrative"] > 0 else 0
        st.write("Administrative Review")
        st.progress(admin_progress)
        st.write(f"{section_completion['Administrative']}/{section_total['Administrative']}")
    
    # Risk assessment based on completion
    st.markdown("---")
    st.subheader("🎯 RFI Risk Assessment")
    
    risk_score = (1 - completion_rate) * 100
    
    if completion_rate == 1:
        st.success("🎉 **READY FOR SUBMISSION!** - All checklist items completed. RFI risk is minimal.")
        st.balloons()
    elif completion_rate >= 0.8:
        st.warning("⚠️ **NEARLY READY** - Address remaining items to further reduce RFI risk.")
        st.metric("Estimated RFI Risk Score", f"{risk_score:.0f}%")
    elif completion_rate >= 0.5:
        st.error("❌ **NEEDS WORK** - Significant review required before submission.")
        st.metric("Estimated RFI Risk Score", f"{risk_score:.0f}%")
    else:
        st.error("🚨 **NOT READY** - Extensive work needed. Do not submit until all critical items are addressed.")
        st.metric("Estimated RFI Risk Score", f"{risk_score:.0f}%")
    
    # Recommendations
    if completion_rate < 1:
        st.info("💡 **Recommendation:** Focus on incomplete sections above. High-risk protocol items should be prioritized.")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center'>
        <p>Built with Streamlit • For Clinical Trial Associates</p>
        <p><small>Remember: This tool helps identify common risks, but always consult with your Regulatory Affairs team for specific submissions.</small></p>
    </div>
    """,
    unsafe_allow_html=True
)

# Sidebar information
with st.sidebar:
    st.header("About This Tool")
    st.write("""
    This RFI Risk Assessment Tool helps clinical trial teams:
    
    • **Identify** common regulatory submission risks
    • **Prevent** Request for Information (RFI) delays  
    • **Streamline** submission preparation
    • **Track** readiness with interactive checklists
    
    *Based on historical RFI data and regulatory guidance.*
    """)
    
    st.header("Quick Tips")
    st.info("""
    🔍 **Risk Assessment**: Select your study details to see personalized risks
    
    📚 **Knowledge Base**: Search historical RFIs and preventive actions
    
    ✅ **Checklist**: Use the interactive checklist before each submission
    """)