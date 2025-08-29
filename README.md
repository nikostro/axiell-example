# Axiell Collections Frontline Support Assistant

## Axiell logo:
https://www.axiell.com/app/themes/axiell/dist/images/logo_b3660c53.svg

A Streamlit-based AI-powered support assistant designed to help frontline support staff assist Axiell Collections customers with common issues and questions.

## Features

- 🤖 **AI-Powered Support**: Integrated with OpenAI's GPT-4 for intelligent responses
- 🎨 **Axiell Branding**: Professional design with Axiell Collections branding
- 💬 **Interactive Chat**: Real-time conversation with support history
- 🎯 **Quick Actions**: Pre-built support scenarios for common issues
- 📚 **Resource Links**: Direct access to Axiell support resources
- 🔄 **Session Management**: Maintains conversation context throughout the session

## Quick Start

### Prerequisites

- Python 3.11 or higher
- OpenRouter API key (recommended) or OpenAI API key

### Installation

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   
   **Option 1: OpenRouter (Recommended for GPT-4.1)**
   ```bash
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_MODEL=openai/gpt-4.1
   ```
   
   **Option 2: OpenAI (Fallback)**
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4
   ```

4. Run the application:
   ```bash
   streamlit run app.py
   ```

5. Open your browser and navigate to `http://localhost:8501`

## Configuration

### Environment Variables

- `OPENROUTER_API_KEY`: Your OpenRouter API key (recommended for GPT-4.1)
- `OPENAI_API_KEY`: Your OpenAI API key (fallback option)

### Context Files

The application automatically loads context from these files:
- `context/axiell.txt`: Information about Axiell as a company
- `context/axiell-intelligence.txt`: Information about Axiell's AI capabilities

These files provide the AI assistant with comprehensive knowledge about Axiell's products, services, and expertise.

### Customization

The application can be customized by modifying:

- **Branding**: Update colors and logos in the CSS section
- **Support Context**: Modify the `get_axiell_context()` function
- **Quick Actions**: Add or modify the sidebar quick action buttons
- **Common Issues**: Update the support cards in the right column

## Usage

### For Support Staff

1. **Start a Support Session**: Open the application and begin a new conversation
2. **Use Quick Actions**: Click predefined support scenarios to jump-start conversations
3. **Chat with AI**: Ask questions about Axiell Collections features and issues
4. **Reference Resources**: Use the sidebar links to access official documentation
5. **Clear Sessions**: Reset conversations when starting with new customers

### Common Support Scenarios

The application includes quick-start buttons for:

- **User Management**: Account creation, permissions, security
- **System Configuration**: Database settings, integrations, performance
- **Reporting Issues**: Custom reports, data export, automation
- **Data Import/Export**: File formats, validation, error handling

## Architecture

- **Frontend**: Streamlit web application
- **AI Integration**: OpenAI GPT-4 API
- **State Management**: Streamlit session state
- **Styling**: Custom CSS with Axiell brand colors
- **Error Handling**: Graceful fallbacks for API failures

## Support Areas Covered

The AI assistant is trained to help with:

- User account management and permissions
- System configuration and optimization
- Data import/export procedures
- Report generation and customization
- Performance troubleshooting
- Integration setup and maintenance
- General Axiell Collections questions

## Security Considerations

- API keys are stored in environment variables
- No sensitive data is logged or stored
- Conversations are session-based and not persisted
- Users are directed to official support for urgent issues

## Troubleshooting

### Common Issues

1. **OpenAI API Errors**: Check your API key and billing status
2. **Import Errors**: Ensure all dependencies are installed
3. **Streamlit Issues**: Verify Python version compatibility

### Getting Help

- Check the [Streamlit documentation](https://docs.streamlit.io/)
- Review [OpenAI API documentation](https://platform.openai.com/docs)
- Contact Axiell support for Collections-specific questions

## License

This project is provided as-is for Axiell customers and support staff.

## Contributing

For internal Axiell use only. Please contact the development team for modifications or improvements.
