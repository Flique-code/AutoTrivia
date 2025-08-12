import os
import json
import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash

# Set up logging
logging.basicConfig(level=logging.DEBUG)

# Create the Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

def load_quiz_questions():
    """Load quiz questions from JSON file"""
    try:
        with open('data/quiz_questions.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error("Quiz questions file not found")
        return []

def load_car_models():
    """Load car models from JSON file"""
    try:
        with open('data/car_models.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error("Car models file not found")
        return []

@app.route('/')
def index():
    """Home page with navigation to quiz and garage"""
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    """Start or continue the quiz"""
    questions = load_quiz_questions()
    
    if not questions:
        flash('Quiz questions could not be loaded. Please try again later.', 'error')
        return redirect(url_for('index'))
    
    # Initialize quiz session if not exists
    if 'quiz_started' not in session:
        session['quiz_started'] = True
        session['current_question'] = 0
        session['score'] = 0
        session['answers'] = []
    
    current_q = session.get('current_question', 0)
    
    # Check if quiz is complete
    if current_q >= len(questions):
        return redirect(url_for('results'))
    
    question = questions[current_q]
    progress = ((current_q + 1) / len(questions)) * 100
    
    return render_template('quiz.html', 
                         question=question, 
                         question_num=current_q + 1,
                         total_questions=len(questions),
                         progress=progress)

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    """Submit an answer and move to next question"""
    questions = load_quiz_questions()
    current_q = session.get('current_question', 0)
    
    if current_q >= len(questions):
        return redirect(url_for('results'))
    
    selected_answer = request.form.get('answer')
    if not selected_answer:
        flash('Please select an answer.', 'warning')
        return redirect(url_for('quiz'))
    
    # Check if answer is correct
    question = questions[current_q]
    is_correct = selected_answer == question['correct_answer']
    
    # Update session
    if is_correct:
        session['score'] = session.get('score', 0) + 1
    
    session['answers'].append({
        'question': question['question'],
        'selected': selected_answer,
        'correct': question['correct_answer'],
        'is_correct': is_correct
    })
    
    session['current_question'] = current_q + 1
    
    return redirect(url_for('quiz'))

@app.route('/results')
def results():
    """Show quiz results"""
    if 'quiz_started' not in session:
        return redirect(url_for('index'))
    
    score = session.get('score', 0)
    answers = session.get('answers', [])
    total_questions = len(answers)
    
    if total_questions == 0:
        return redirect(url_for('quiz'))
    
    percentage = (score / total_questions) * 100 if total_questions > 0 else 0
    
    return render_template('results.html', 
                         score=score, 
                         total=total_questions,
                         percentage=percentage,
                         answers=answers)

@app.route('/restart_quiz')
def restart_quiz():
    """Restart the quiz"""
    # Clear quiz session data
    session.pop('quiz_started', None)
    session.pop('current_question', None)
    session.pop('score', None)
    session.pop('answers', None)
    
    flash('Quiz restarted!', 'success')
    return redirect(url_for('quiz'))

@app.route('/garage')
def garage():
    """Show virtual garage"""
    car_models = load_car_models()
    garage_cars = session.get('garage', [])
    
    return render_template('garage.html', 
                         car_models=car_models,
                         garage_cars=garage_cars)

@app.route('/add_to_garage', methods=['POST'])
def add_to_garage():
    """Add a car to the virtual garage"""
    car_id = request.form.get('car_id')
    if not car_id:
        flash('Please select a car to add.', 'warning')
        return redirect(url_for('garage'))
    
    car_models = load_car_models()
    selected_car = next((car for car in car_models if str(car['id']) == str(car_id)), None)
    
    if not selected_car:
        flash('Invalid car selection.', 'error')
        return redirect(url_for('garage'))
    
    # Initialize garage if not exists
    if 'garage' not in session:
        session['garage'] = []
    
    # Check if car is already in garage
    garage_cars = session['garage']
    if any(car['id'] == selected_car['id'] for car in garage_cars):
        flash(f'{selected_car["name"]} is already in your garage!', 'info')
    else:
        garage_cars.append(selected_car)
        session['garage'] = garage_cars
        flash(f'{selected_car["name"]} added to your garage!', 'success')
    
    return redirect(url_for('garage'))

@app.route('/remove_from_garage', methods=['POST'])
def remove_from_garage():
    """Remove a car from the virtual garage"""
    car_id = request.form.get('car_id')
    if not car_id:
        flash('Invalid car selection.', 'error')
        return redirect(url_for('garage'))
    
    garage_cars = session.get('garage', [])
    session['garage'] = [car for car in garage_cars if str(car['id']) != str(car_id)]
    
    flash('Car removed from your garage!', 'success')
    return redirect(url_for('garage'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
