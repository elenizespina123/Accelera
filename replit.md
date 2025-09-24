# Overview

This is a comprehensive Fintech Approval Portal built with Streamlit that simulates real-world financial product approval systems. The application provides an interactive interface for evaluating credit card, mortgage, and personal loan applications based on configurable business rules and financial criteria. It features decision engines that analyze applicant data against predefined requirements, generates approval/denial decisions with detailed reasoning, and provides data visualization capabilities for financial metrics and trends.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit web application framework for rapid development and deployment
- **UI Components**: Multi-tab interface design with separate sections for different financial products
- **Visualization**: Plotly integration for interactive charts and graphs, with matplotlib support for static visualizations
- **Styling**: Professional color palette with navy, teal, and blue-gray theme for corporate fintech appearance

## Decision Engine Architecture
- **Rule-Based System**: Configurable business rules stored as dictionaries for each product type (credit cards, mortgages, loans)
- **Validation Logic**: Separate decision functions for each financial product with standardized input/output patterns
- **Risk Assessment**: Multi-factor evaluation including credit scores, debt-to-income ratios, employment history, and financial history
- **Response Format**: Structured decision output with boolean approval status, detailed reasons list, and calculated metrics

## Data Processing
- **Input Validation**: Form-based data collection with type checking and range validation
- **Financial Calculations**: Real-time computation of key ratios (DTI, LTV, income ratios) and risk metrics
- **Currency Formatting**: Standardized monetary display functions for consistent user experience

## Application Structure
- **Modular Design**: Separate functions for each approval type allowing independent rule modifications
- **Configuration Management**: Centralized requirements dictionaries enabling easy policy updates
- **Error Handling**: Graceful handling of edge cases like division by zero and invalid inputs

## Deployment Considerations
- **Colab Compatibility**: Alternative Gradio implementation provided for Google Colab environments
- **Package Management**: Streamlined dependency management with popular data science libraries
- **Responsive Design**: Wide layout configuration optimized for desktop financial workflows

# External Dependencies

## Core Framework Dependencies
- **Streamlit**: Primary web application framework for the main portal interface
- **Gradio**: Alternative interface framework for Colab deployment scenarios

## Data Science and Visualization
- **Pandas**: Data manipulation and analysis for handling applicant information
- **NumPy**: Numerical computing for financial calculations and array operations
- **Plotly**: Interactive visualization library for charts, graphs, and financial dashboards
- **Matplotlib**: Static plotting library for backup visualization and Colab compatibility

## Utility Libraries
- **Math**: Built-in Python module for mathematical operations and validations
- **Random**: Random number generation for demo data and testing scenarios
- **Datetime**: Date and time handling for employment history and financial timeline tracking

## Development Tools
- **Python Standard Library**: Core functionality including string manipulation, email validation, and data formatting