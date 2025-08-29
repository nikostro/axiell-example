import streamlit as st
import openai
import os
from dotenv import load_dotenv
import json
from datetime import datetime
import requests

# Load environment variables
load_dotenv()

# Configure OpenAI
openai.api_key = os.getenv("OPENAI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="Axiell Collections Support Assistant",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Axiell branding
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .axiell-logo {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .support-card {
        background: #f8fafc;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #3b82f6;
        margin-bottom: 1rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .user-message {
        background: #dbeafe;
        border-left: 4px solid #3b82f6;
    }
    .assistant-message {
        background: #f0f9ff;
        border-left: 4px solid #0ea5e9;
    }
    .sidebar-section {
        background: #f1f5f9;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

def get_axiell_context():
    """Return context about Axiell Collections for the LLM"""
    return """
    You are an expert frontline support assistant for Axiell Collections, a comprehensive museum and archive management system.
    
    Key information about Axiell Collections:
    - Axiell Collections is a powerful museum and archive management system used by cultural institutions worldwide
    - It helps manage collections, exhibitions, loans, conservation, and public access
    - The system includes modules for cataloging, digital asset management, and public access
    - Common support areas include: user management, data import/export, reporting, system configuration, and troubleshooting
    
    When responding:
    - Be professional, helpful, and accurate
    - Provide step-by-step solutions when possible
    - Suggest relevant Axiell Collections features
    - If you're unsure about specific technical details, recommend contacting Axiell support
    - Always maintain a helpful and supportive tone
    """

def get_llm_response(user_message, conversation_history):
    """Get response from OpenAI LLM"""
    try:
        # Prepare the conversation context
        system_message = get_axiell_context()
        
        messages = [
            {"role": "system", "content": system_message}
        ]
        
        # Add conversation history
        for msg in conversation_history[-10:]:  # Keep last 10 messages for context
            messages.append({"role": msg["role"], "content": msg["content"]})
        
        # Add current user message
        messages.append({"role": "user", "content": user_message})
        
        # Call OpenAI API
        client = openai.OpenAI()
        response = client.chat.completions.create(
            model="gpt-4",
            messages=messages,  # type: ignore
            max_tokens=1000,
            temperature=0.7
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"I apologize, but I'm experiencing technical difficulties. Please try again or contact Axiell support directly. Error: {str(e)}"

def main():
    # Header with Axiell branding
    st.markdown("""
    <div class="main-header">
        <div class="axiell-logo">🏛️ Axiell Collections</div>
        <h1>Frontline Support Assistant</h1>
        <p>Your expert guide to Axiell Collections support and troubleshooting</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🎯 Quick Actions")
        
        # Quick support topics
        if st.button("📚 User Management Help"):
            st.session_state.messages.append({"role": "user", "content": "I need help with user management in Axiell Collections"})
            st.session_state.messages.append({"role": "assistant", "content": "I'd be happy to help you with user management in Axiell Collections! What specific aspect would you like assistance with? For example:\n\n• Creating new user accounts\n• Setting user permissions and roles\n• Managing user groups\n• Password policies and security\n• User activity monitoring\n\nPlease let me know what you need help with."})
        
        if st.button("🔧 System Configuration"):
            st.session_state.messages.append({"role": "user", "content": "I need help with system configuration settings"})
            st.session_state.messages.append({"role": "assistant", "content": "I can help you with Axiell Collections system configuration! Common configuration areas include:\n\n• Database settings and connections\n• Email and notification settings\n• Backup and maintenance schedules\n• Integration configurations\n• Performance tuning\n\nWhat specific configuration are you working with?"})
        
        if st.button("📊 Reporting Issues"):
            st.session_state.messages.append({"role": "user", "content": "I'm having trouble with reports and data export"})
            st.session_state.messages.append({"role": "assistant", "content": "Let me help you with reporting and data export in Axiell Collections! Common reporting challenges include:\n\n• Creating custom reports\n• Data export formats (CSV, XML, etc.)\n• Report scheduling and automation\n• Data filtering and sorting\n• Report templates\n\nWhat type of report or export are you trying to create?"})
        
        if st.button("🔄 Data Import/Export"):
            st.session_state.messages.append({"role": "user", "content": "I need help importing or exporting data"})
            st.session_state.messages.append({"role": "assistant", "content": "Data import and export are crucial functions in Axiell Collections! I can help with:\n\n• Import file formats and preparation\n• Data mapping and validation\n• Export configurations\n• Batch processing\n• Error handling and troubleshooting\n\nWhat type of data are you working with?"})
        
        st.markdown("---")
        
        # Support resources
        st.markdown("### 📚 Support Resources")
        st.markdown("""
        - [Axiell Collections Documentation](https://www.axiell.com/support/)
        - [User Community Forum](https://community.axiell.com/)
        - [Training Materials](https://www.axiell.com/training/)
        - [Contact Support](mailto:support@axiell.com)
        """)
        
        # Clear conversation button
        if st.button("🗑️ Clear Conversation"):
            st.session_state.messages = []
            st.session_state.conversation_history = []
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 💬 Support Chat")
        
        # Display chat messages
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="chat-message user-message">
                    <strong>You:</strong> {message["content"]}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="chat-message assistant-message">
                    <strong>Support Assistant:</strong> {message["content"]}
                </div>
                """, unsafe_allow_html=True)
        
        # Chat input
        user_input = st.text_area("Describe your issue or question:", height=100, placeholder="e.g., I'm having trouble with user permissions in Axiell Collections...")
        
        col1_1, col1_2 = st.columns([3, 1])
        with col1_1:
            if st.button("🚀 Send Message", use_container_width=True):
                if user_input.strip():
                    # Add user message to chat
                    st.session_state.messages.append({"role": "user", "content": user_input})
                    st.session_state.conversation_history.append({"role": "user", "content": user_input})
                    
                    # Get LLM response
                    with st.spinner("Getting support response..."):
                        response = get_llm_response(user_input, st.session_state.conversation_history)
                    
                    # Add assistant response to chat
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    st.session_state.conversation_history.append({"role": "assistant", "content": response})
                    
                    st.rerun()
        
        with col1_2:
            if st.button("🔄 Refresh", use_container_width=True):
                st.rerun()
    
    with col2:
        st.markdown("### 🎯 Common Issues")
        
        # Quick troubleshooting cards
        st.markdown("""
        <div class="support-card">
            <h4>🔐 Login Problems</h4>
            <p>Password resets, account locks, permission issues</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="support-card">
            <h4>📁 Data Management</h4>
            <p>Import errors, missing records, data validation</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="support-card">
            <h4>⚡ Performance Issues</h4>
            <p>Slow queries, system responsiveness, optimization</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="support-card">
            <h4>🔗 Integration Issues</h4>
            <p>API connections, external system links, data sync</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Current session info
        st.markdown("### 📊 Session Info")
        st.info(f"""
        **Messages in session:** {len(st.session_state.messages)}
        
        **Started:** {datetime.now().strftime('%H:%M:%S')}
        
        **Status:** Active
        """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #64748b; padding: 1rem;">
        <p>🏛️ Axiell Collections Support Assistant | Powered by AI | © 2024 Axiell</p>
        <p>For urgent issues, contact Axiell support directly at support@axiell.com</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
