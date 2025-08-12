# Car Quiz & Collector

## Overview

Car Quiz & Collector is a Flask-based web application that combines automotive trivia with a virtual car collection system. Users can test their car knowledge through an interactive quiz and earn virtual cars for their garage based on their performance. The application features a modern dark-themed UI with Bootstrap styling and provides an engaging gamified learning experience for automotive enthusiasts.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with a base template inheritance pattern
- **UI Framework**: Bootstrap 5 with dark theme variant for consistent modern styling
- **Icons**: Font Awesome 6.4.0 for automotive and interface icons
- **JavaScript**: Vanilla JavaScript for enhanced quiz interactions and keyboard navigation
- **Responsive Design**: Mobile-first approach using Bootstrap's grid system

### Backend Architecture
- **Web Framework**: Flask with session-based state management
- **Application Structure**: Single-file Flask application (app.py) with main.py as entry point
- **Session Management**: Flask sessions for quiz progress tracking and garage state persistence
- **Data Loading**: JSON file-based data storage with error handling for missing files
- **Routing**: RESTful route design with GET/POST method separation

### Data Storage
- **Quiz Questions**: JSON file storage (data/quiz_questions.json) with structured question objects
- **Car Models**: JSON file storage (data/car_models.json) with detailed car specifications
- **User State**: Session-based storage for quiz progress and garage collections
- **No Database**: File-based data approach for simplicity and portability

### Authentication & Authorization
- **Session Security**: Configurable secret key via environment variables
- **No User Authentication**: Simplified single-user session-based approach
- **State Persistence**: Quiz progress and garage state maintained across browser sessions

## External Dependencies

### CDN Resources
- **Bootstrap CSS**: `https://cdn.replit.com/agent/bootstrap-agent-dark-theme.min.css` - Dark theme styling framework
- **Font Awesome**: `https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css` - Icon library

### Python Dependencies
- **Flask**: Core web framework for routing and templating
- **Standard Library**: os, json, logging modules for configuration and data handling

### Environment Configuration
- **SESSION_SECRET**: Environment variable for Flask session security (falls back to development key)
- **Host/Port**: Configured for Replit deployment (0.0.0.0:5000)

### Data Files
- **Quiz Questions JSON**: Contains automotive trivia with multiple choice answers
- **Car Models JSON**: Database of collectible cars with manufacturer details and descriptions