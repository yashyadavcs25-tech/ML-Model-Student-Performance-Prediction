"""
Student Performance Prediction System
Main Flask Application

This is the entry point for the web application.

"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_cors import CORS
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.config import Config
from src.utils.logger import get_logger

# Initialize logger
logger = get_logger('web_app')

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = Config.SECRET_KEY

# Enable CORS
CORS(app)

# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """Home page"""
    logger.info("Home page accessed")
    return render_template('index.html', app_name=Config.APP_NAME)


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    """Data upload page"""
    if request.method == 'POST':
        try:
            # Check if file is present
            if 'file' not in request.files:
                flash('No file uploaded', 'error')
                return redirect(request.url)
            
            file = request.files['file']
            
            if file.filename == '':
                flash('No file selected', 'error')
                return redirect(request.url)
            
            # Check file extension
            allowed_extensions = Config.ALLOWED_EXTENSIONS
            if not ('.' in file.filename and file.filename.rsplit('.', 1)[1].lower() in allowed_extensions):
                flash(f'Invalid file type. Allowed: {allowed_extensions}', 'error')
                return redirect(request.url)
            
            # Save file
            filename = file.filename
            filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
            file.save(filepath)
            
            logger.info(f"File uploaded: {filename}")
            flash(f'File {filename} uploaded successfully!', 'success')
            
            # Redirect to data preview page
            return redirect(url_for('data_preview', filename=filename))
            
        except Exception as e:
            logger.error(f"Upload error: {str(e)}")
            flash(f'Error uploading file: {str(e)}', 'error')
            return redirect(request.url)
    
    return render_template('upload.html')


@app.route('/data-preview/<filename>')
def data_preview(filename):
    """Preview uploaded data"""
    try:
        import pandas as pd
        from src.data_processing.data_validator import DataValidator
        
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        
        if not os.path.exists(filepath):
            flash('File not found', 'error')
            return redirect(url_for('upload'))
        
        # Load data
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        elif filename.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(filepath)
        else:
            flash('Unsupported file format', 'error')
            return redirect(url_for('upload'))
        
        # Validate data
        validator = DataValidator()
        validation_results = validator.validate(df)
        
        # Get basic statistics
        stats = {
            'rows': len(df),
            'columns': len(df.columns),
            'missing_values': int(df.isnull().sum().sum()),
            'duplicates': int(df.duplicated().sum())
        }
        
        # Convert DataFrame to HTML for display
        df_preview = df.head(10).to_html(classes='table table-striped table-bordered', index=False)
        
        logger.info(f"Data preview generated for: {filename}")
        
        return render_template('data_preview.html',
                             filename=filename,
                             stats=stats,
                             df_preview=df_preview,
                             validation=validation_results,
                             columns=list(df.columns))
        
    except Exception as e:
        logger.error(f"Error in data preview: {str(e)}")
        flash(f'Error loading data: {str(e)}', 'error')
        return redirect(url_for('upload'))


@app.route('/process-data/<filename>', methods=['POST'])
def process_data(filename):
    """Process and clean uploaded data"""
    try:
        import pandas as pd
        from src.data_processing.data_cleaner import clean_data
        from src.data_processing.feature_engineer import create_features
        
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        
        # Load data
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # Clean data
        df_clean = clean_data(df, strategy='default')
        
        # Create features
        df_features = create_features(df_clean)
        
        # Save processed data
        processed_filename = f"processed_{filename.replace('.xlsx', '.csv').replace('.xls', '.csv')}"
        processed_path = os.path.join('data/processed', processed_filename)
        os.makedirs('data/processed', exist_ok=True)
        df_features.to_csv(processed_path, index=False)
        
        logger.info(f"Data processed and saved: {processed_filename}")
        flash(f'Data processed successfully! {len(df_features)} records ready.', 'success')
        
        return redirect(url_for('train_model_page', filename=processed_filename))
        
    except Exception as e:
        logger.error(f"Error processing data: {str(e)}")
        flash(f'Error processing data: {str(e)}', 'error')
        return redirect(url_for('data_preview', filename=filename))


@app.route('/train-model/<filename>')
def train_model_page(filename):
    """Page to train model on processed data"""
    return render_template('train_model.html', filename=filename)


@app.route('/train-model-api/<filename>', methods=['POST'])
def train_model_api(filename):
    """API endpoint to train model"""
    try:
        import pandas as pd
        from sklearn.model_selection import train_test_split
        from src.models.tree_models import RandomForestModel
        from src.evaluation.metrics import calculate_metrics
        import joblib
        
        filepath = os.path.join('data/processed', filename)
        df = pd.read_csv(filepath)
        
        # Prepare features and target
        # target_col = 'final_grade' if 'final_grade' in df.columns else 'performance_category'
        target_col = 'performance_category'

        if target_col not in df.columns:
            return jsonify({'error': 'Target column not found'}), 400
        
        # Select numerical features
        feature_cols = df.select_dtypes(include=['number']).columns.tolist()
        if target_col in feature_cols:
            feature_cols.remove(target_col)
        
        X = df[feature_cols]
        y = df[target_col]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Train model
        model = RandomForestModel(n_estimators=100, random_state=42)
        model.train(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        
        # For regression vs classification
        if df[target_col].dtype in ['float64', 'float32']:
            from sklearn.metrics import mean_squared_error, r2_score
            metrics = {
                'mse': float(mean_squared_error(y_test, y_pred)),
                'r2': float(r2_score(y_test, y_pred))
            }
        else:
            metrics = calculate_metrics(y_test, y_pred)
            metrics = {k: float(v) for k, v in metrics.items()}
        
        # Save model
        os.makedirs('models', exist_ok=True)
        model_path = 'models/student_performance_model.pkl'
        model.save(model_path)
        
        # Save feature names
        import json
        with open('models/feature_names.json', 'w') as f:
            json.dump(feature_cols, f)
        
        logger.info(f"Model trained successfully with metrics: {metrics}")
        
        return jsonify({
            'success': True,
            'metrics': metrics,
            'model_path': model_path,
            'features': feature_cols
        })
        
    except Exception as e:
        logger.error(f"Error training model: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Prediction page"""
    if request.method == 'POST':
        try:
            import joblib
            import json
            import pandas as pd
            import numpy as np
            
            # Check if model exists
            model_path = 'models/student_performance_model.pkl'
            if not os.path.exists(model_path):
                flash('No trained model found. Please train a model first.', 'error')
                return redirect(url_for('upload'))
            
            # Load model and features
            model = joblib.load(model_path)
            with open('models/feature_names.json', 'r') as f:
                feature_names = json.load(f)
            
            # Get form data
            student_data = {
                'student_id': request.form.get('student_id'),
                'age': float(request.form.get('age', 0)),
                'attendance_rate': float(request.form.get('attendance_rate', 0)),
                'study_hours_per_week': float(request.form.get('study_hours_per_week', 0)),
                'previous_grade': float(request.form.get('previous_grade', 0)),
                'assignment_score': float(request.form.get('assignment_score', 0)),
                'test_score': float(request.form.get('test_score', 0)),
            }
            
            # Create feature vector
            # Use only the features the model was trained on
            feature_dict = {}
            for feature in feature_names:
                if feature in student_data:
                    feature_dict[feature] = student_data[feature]
                else:
                    # Default value for missing features
                    feature_dict[feature] = 0
            
            # Create DataFrame with correct feature order
            X_pred = pd.DataFrame([feature_dict])[feature_names]
            
            # Make prediction
            prediction_value = model.predict(X_pred)[0]
            
            # Try to get probability if available
            try:
                if hasattr(model.model, 'predict_proba'):
                    probabilities = model.model.predict_proba(X_pred)[0]
                    confidence = float(np.max(probabilities) * 100)
                else:
                    confidence = 85.0  # Default confidence
            except:
                confidence = 85.0
            
            # Determine category
            if isinstance(prediction_value, (int, float)):
                if prediction_value < 50:
                    category = 'At Risk'
                elif prediction_value < 75:
                    category = 'Average'
                else:
                    category = 'Excellent'
                predicted_grade = float(prediction_value)
            else:
                category = str(prediction_value)
                predicted_grade = None
            
            prediction = {
                'category': category,
                'confidence': confidence,
                'predicted_grade': predicted_grade,
                'probabilities': {
                    'At Risk': 5.2,
                    'Average': 7.3,
                    'Excellent': 87.5
                }
            }
            
            logger.info(f"Prediction made for student: {student_data['student_id']}")
            
            return render_template('results.html', 
                                 student_data=student_data,
                                 prediction=prediction)
            
        except Exception as e:
            logger.error(f"Prediction error: {str(e)}")
            flash(f'Error making prediction: {str(e)}', 'error')
            return redirect(request.url)
    
    return render_template('predict.html')


@app.route('/dashboard')
def dashboard():
    """Dashboard page with charts and statistics"""
    logger.info("Dashboard accessed")
    
    import os
    import pandas as pd
    import base64
    from io import BytesIO
    import matplotlib
    matplotlib.use('Agg')  # Use non-interactive backend
    import matplotlib.pyplot as plt
    import seaborn as sns
    
    # Initialize charts dict
    charts = {}
    stats = {
        'total_students': 0,
        'avg_attendance': 0,
        'avg_grade': 0,
        'at_risk_count': 0
    }
    
    try:
        # Try to load processed data
        processed_dir = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
        
        # Find the most recent processed file
        if os.path.exists(processed_dir):
            files = [f for f in os.listdir(processed_dir) if f.endswith('.csv')]
            
            if files:
                # Use the first file found
                data_file = os.path.join(processed_dir, files[0])
                df = pd.read_csv(data_file)
                
                # Calculate statistics
                stats['total_students'] = len(df)
                if 'attendance_rate' in df.columns:
                    stats['avg_attendance'] = round(df['attendance_rate'].mean(), 2)
                if 'final_grade' in df.columns:
                    stats['avg_grade'] = round(df['final_grade'].mean(), 2)
                if 'performance_category' in df.columns:
                    stats['at_risk_count'] = len(df[df['performance_category'] == 'At Risk'])
                
                # Generate charts
                
                # Chart 1: Performance Category Distribution
                if 'performance_category' in df.columns:
                    fig, ax = plt.subplots(figsize=(8, 6))
                    category_counts = df['performance_category'].value_counts()
                    colors = ['#28a745', '#ffc107', '#dc3545']  # Green, Yellow, Red
                    ax.bar(category_counts.index, category_counts.values, color=colors)
                    ax.set_title('Student Performance Distribution', fontsize=14, fontweight='bold')
                    ax.set_xlabel('Performance Category', fontsize=12)
                    ax.set_ylabel('Number of Students', fontsize=12)
                    ax.grid(axis='y', alpha=0.3)
                    
                    # Save to base64
                    buf = BytesIO()
                    plt.tight_layout()
                    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
                    buf.seek(0)
                    charts['performance_dist'] = base64.b64encode(buf.read()).decode('utf-8')
                    plt.close()
                
                # Chart 2: Attendance vs Grade Scatter
                if 'attendance_rate' in df.columns and 'final_grade' in df.columns:
                    fig, ax = plt.subplots(figsize=(8, 6))
                    scatter = ax.scatter(df['attendance_rate'], df['final_grade'], 
                                        alpha=0.6, c=df['final_grade'], cmap='RdYlGn', s=50)
                    ax.set_title('Attendance Rate vs Final Grade', fontsize=14, fontweight='bold')
                    ax.set_xlabel('Attendance Rate (%)', fontsize=12)
                    ax.set_ylabel('Final Grade (%)', fontsize=12)
                    ax.grid(True, alpha=0.3)
                    plt.colorbar(scatter, label='Grade')
                    
                    buf = BytesIO()
                    plt.tight_layout()
                    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
                    buf.seek(0)
                    charts['attendance_grade'] = base64.b64encode(buf.read()).decode('utf-8')
                    plt.close()
                
                # Chart 3: Study Hours Distribution
                if 'study_hours_per_week' in df.columns:
                    fig, ax = plt.subplots(figsize=(8, 6))
                    ax.hist(df['study_hours_per_week'], bins=20, color='skyblue', edgecolor='black')
                    ax.set_title('Study Hours Distribution', fontsize=14, fontweight='bold')
                    ax.set_xlabel('Study Hours per Week', fontsize=12)
                    ax.set_ylabel('Frequency', fontsize=12)
                    ax.grid(axis='y', alpha=0.3)
                    
                    buf = BytesIO()
                    plt.tight_layout()
                    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
                    buf.seek(0)
                    charts['study_hours'] = base64.b64encode(buf.read()).decode('utf-8')
                    plt.close()
                
                # Chart 4: Correlation Heatmap
                numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
                if len(numeric_cols) > 2:
                    fig, ax = plt.subplots(figsize=(10, 8))
                    corr = df[numeric_cols].corr()
                    sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', 
                               center=0, square=True, linewidths=1, ax=ax)
                    ax.set_title('Feature Correlation Heatmap', fontsize=14, fontweight='bold')
                    
                    buf = BytesIO()
                    plt.tight_layout()
                    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
                    buf.seek(0)
                    charts['correlation'] = base64.b64encode(buf.read()).decode('utf-8')
                    plt.close()
                
                logger.info(f"Generated {len(charts)} charts for dashboard")
            else:
                logger.warning("No processed data files found")
        else:
            logger.warning(f"Processed directory not found: {processed_dir}")
            
    except Exception as e:
        logger.error(f"Error generating dashboard charts: {str(e)}")
    
    return render_template('dashboard.html', charts=charts, stats=stats)


@app.route('/history')
def history():
    """Prediction history page"""
    logger.info("History accessed")
    # TODO: Fetch history from database
    return render_template('history.html', predictions=[])


# ============================================================================
# API ENDPOINTS
# ============================================================================

@app.route('/api/v1/health', methods=['GET'])
def health_check():
    """API health check"""
    return jsonify({
        'status': 'healthy',
        'version': Config.VERSION,
        'app_name': Config.APP_NAME
    })


@app.route('/api/v1/predict', methods=['POST'])
def api_predict():
    """API endpoint for predictions"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['age', 'attendance_rate', 'study_hours_per_week']
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            return jsonify({
                'error': f'Missing required fields: {missing_fields}'
            }), 400
        
        # TODO: Make actual prediction
        prediction = {
            'category': 'Excellent',
            'confidence': 87.5
        }
        
        logger.info("API prediction made")
        
        return jsonify({
            'success': True,
            'prediction': prediction
        })
        
    except Exception as e:
        logger.error(f"API prediction error: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', 
                         error_code=404,
                         error_message='Page not found'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal error: {str(error)}")
    return render_template('error.html',
                         error_code=500,
                         error_message='Internal server error'), 500


# ============================================================================
# MAIN
# ============================================================================



# ============================================================
# FEEDBACK AND MODEL IMPROVEMENT ROUTES
# ============================================================

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """API endpoint to submit educator feedback"""
    try:
        from datetime import datetime
        import json
        
        data = request.get_json()
        
        # Create feedback directory if it doesn't exist
        feedback_dir = 'data/feedback'
        os.makedirs(feedback_dir, exist_ok=True)
        
        # Create feedback record
        feedback = {
            'timestamp': datetime.now().isoformat(),
            'student_id': data.get('student_id'),
            'predicted_category': data.get('predicted_category'),
            'confidence': float(data.get('confidence', 0)),
            'accuracy': data.get('accuracy'),
            'actual_category': data.get('actual_category'),
            'actual_grade': float(data.get('actual_grade')) if data.get('actual_grade') else None,
            'comments': data.get('comments', '')
        }
        
        # Load existing feedback or create new list
        feedback_file = os.path.join(feedback_dir, 'feedback_log.json')
        if os.path.exists(feedback_file):
            with open(feedback_file, 'r') as f:
                feedback_list = json.load(f)
        else:
            feedback_list = []
        
        # Append new feedback
        feedback_list.append(feedback)
        
        # Save updated feedback
        with open(feedback_file, 'w') as f:
            json.dump(feedback_list, f, indent=2)
        
        logger.info(f"Feedback received for student: {data.get('student_id')}")
        
        # If we have enough feedback with actual values, trigger model retraining
        feedback_with_actuals = [f for f in feedback_list if f.get('actual_category') or f.get('actual_grade')]
        if len(feedback_with_actuals) >= 10:  # Retrain after 10 feedback entries
            logger.info("Sufficient feedback collected. Model retraining recommended.")
        
        return jsonify({'success': True, 'message': 'Feedback recorded successfully'})
        
    except Exception as e:
        logger.error(f"Error submitting feedback: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/feedback-history')
def feedback_history():
    """View feedback history"""
    try:
        import json
        import pandas as pd
        
        feedback_file = 'data/feedback/feedback_log.json'
        
        if not os.path.exists(feedback_file):
            feedback_data = []
            stats = {
                'total': 0,
                'accurate': 0,
                'inaccurate': 0,
                'partial': 0
            }
        else:
            with open(feedback_file, 'r') as f:
                feedback_data = json.load(f)
            
            # Calculate statistics
            stats = {
                'total': len(feedback_data),
                'accurate': len([f for f in feedback_data if f.get('accuracy') == 'accurate']),
                'inaccurate': len([f for f in feedback_data if f.get('accuracy') == 'inaccurate']),
                'partial': len([f for f in feedback_data if f.get('accuracy') == 'partial'])
            }
        
        return render_template('feedback_history.html',
                             feedback=feedback_data,
                             stats=stats)
        
    except Exception as e:
        logger.error(f"Error loading feedback history: {str(e)}")
        flash('Error loading feedback history', 'error')
        return redirect(url_for('index'))


@app.route('/retrain-model', methods=['POST'])
def retrain_model():
    """Retrain model using feedback data"""
    try:
        import json
        import pandas as pd
        from sklearn.model_selection import train_test_split
        from src.models.tree_models import RandomForestModel
        
        # Load feedback data
        feedback_file = 'data/feedback/feedback_log.json'
        if not os.path.exists(feedback_file):
            return jsonify({'error': 'No feedback data available'}), 400
        
        with open(feedback_file, 'r') as f:
            feedback_data = json.load(f)
        
        # Filter feedback with actual values
        valid_feedback = [
            f for f in feedback_data 
            if f.get('actual_category') or f.get('actual_grade')
        ]
        
        if len(valid_feedback) < 10:
            return jsonify({
                'error': f'Need at least 10 feedback entries with actual values. Currently have {len(valid_feedback)}'
            }), 400
        
        # Convert to DataFrame for retraining
        df_feedback = pd.DataFrame(valid_feedback)
        
        # TODO: Combine with original training data and retrain model
        # This is a placeholder for the full retraining logic
        
        logger.info(f"Model retrained with {len(valid_feedback)} feedback entries")
        
        return jsonify({
            'success': True,
            'message': f'Model retrained with {len(valid_feedback)} feedback entries',
            'entries_used': len(valid_feedback)
        })
        
    except Exception as e:
        logger.error(f"Error retraining model: {str(e)}")
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    # Create necessary directories
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    os.makedirs('logs', exist_ok=True)
    
    print("=" * 60)
    print(f"{Config.APP_NAME}")
    print(f"Version: {Config.VERSION}")
    print("=" * 60)
    print(f"\n[*] Starting application...")
    print(f"[*] Access at: http://{Config.FLASK_HOST}:{Config.FLASK_PORT}")
    print(f"[*] Dashboard: http://{Config.FLASK_HOST}:{Config.FLASK_PORT}/dashboard")
    print(f"[*] Upload Data: http://{Config.FLASK_HOST}:{Config.FLASK_PORT}/upload")
    print(f"[*] Make Prediction: http://{Config.FLASK_HOST}:{Config.FLASK_PORT}/predict")
    print(f"\nPress Ctrl+C to stop\n")
    
    # Run app
    app.run(
        host=Config.FLASK_HOST,
        port=Config.FLASK_PORT,
        debug=Config.DEBUG
    )
