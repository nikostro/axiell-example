"""
Configuration file for Axiell Collections Support Assistant
Copy this file and modify the values as needed
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenRouter Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4.1")
OPENROUTER_MAX_TOKENS = int(os.getenv("OPENROUTER_MAX_TOKENS", "1000"))
OPENROUTER_TEMPERATURE = float(os.getenv("OPENROUTER_TEMPERATURE", "0.7"))

# OpenAI Configuration (for backward compatibility)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
OPENAI_MAX_TOKENS = int(os.getenv("OPENAI_MAX_TOKENS", "1000"))
OPENAI_TEMPERATURE = float(os.getenv("OPENAI_TEMPERATURE", "0.7"))

# Application Configuration
APP_TITLE = "Axiell Collections Support Assistant"
APP_ICON = "🏛️"
APP_LAYOUT = "wide"

# Branding Configuration
BRAND_COLORS = {
    "primary": "#1e3a8a",
    "secondary": "#3b82f6",
    "accent": "#0ea5e9",
    "background": "#f8fafc",
    "text": "#1e293b"
}

# Support Resources
SUPPORT_RESOURCES = {
    "documentation": "https://www.axiell.com/support/",
    "community": "https://community.axiell.com/",
    "training": "https://www.axiell.com/training/",
    "support_email": "support@axiell.com"
}

# Quick Action Templates
QUICK_ACTIONS = {
    "user_management": {
        "title": "📚 User Management Help",
        "user_message": "I need help with user management in Axiell Collections",
        "assistant_response": """I'd be happy to help you with user management in Axiell Collections! What specific aspect would you like assistance with? For example:

• Creating new user accounts
• Setting user permissions and roles
• Managing user groups
• Password policies and security
• User activity monitoring

Please let me know what you need help with."""
    },
    "system_config": {
        "title": "🔧 System Configuration",
        "user_message": "I need help with system configuration settings",
        "assistant_response": """I can help you with Axiell Collections system configuration! Common configuration areas include:

• Database settings and connections
• Email and notification settings
• Backup and maintenance schedules
• Integration configurations
• Performance tuning

What specific configuration are you working with?"""
    },
    "reporting": {
        "title": "📊 Reporting Issues",
        "user_message": "I'm having trouble with reports and data export",
        "assistant_response": """Let me help you with reporting and data export in Axiell Collections! Common reporting challenges include:

• Creating custom reports
• Data export formats (CSV, XML, etc.)
• Report scheduling and automation
• Data filtering and sorting
• Report templates

What type of report or export are you trying to create?"""
    },
    "data_import_export": {
        "title": "🔄 Data Import/Export",
        "user_message": "I need help importing or exporting data",
        "assistant_response": """Data import and export are crucial functions in Axiell Collections! I can help with:

• Import file formats and preparation
• Data mapping and validation
• Export configurations
• Batch processing
• Error handling and troubleshooting

What type of data are you working with?"""
    }
}

# Common Issues
COMMON_ISSUES = [
    {
        "icon": "🔐",
        "title": "Login Problems",
        "description": "Password resets, account locks, permission issues"
    },
    {
        "icon": "📁",
        "title": "Data Management",
        "description": "Import errors, missing records, data validation"
    },
    {
        "icon": "⚡",
        "title": "Performance Issues",
        "description": "Slow queries, system responsiveness, optimization"
    },
    {
        "icon": "🔗",
        "title": "Integration Issues",
        "description": "API connections, external system links, data sync"
    }
]

# Validation
def validate_config():
    """Validate that required configuration is present"""
    # Check for either OpenRouter or OpenAI configuration
    if not OPENROUTER_API_KEY and not OPENAI_API_KEY:
        raise ValueError("Either OPENROUTER_API_KEY or OPENAI_API_KEY environment variable is required")
    
    if OPENROUTER_API_KEY and not OPENROUTER_MODEL:
        raise ValueError("OPENROUTER_MODEL environment variable is required when using OpenRouter")
    
    if OPENAI_API_KEY and not OPENAI_MODEL:
        raise ValueError("OPENAI_MODEL environment variable is required when using OpenAI")
    
    return True
