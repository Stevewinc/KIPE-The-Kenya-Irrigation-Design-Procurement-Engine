from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from irrigation_engine import IrrigationEngine
from utils.validators import validate_cwr_input
from models import db, Project

calc_bp = Blueprint('calculate', __name__)
engine = IrrigationEngine()

@calc_bp.route('/cwr', methods=['POST'])
@jwt_required()
def calculate_cwr():
    data = request.get_json()
    
    # Validate input
    try:
        validate_cwr_input(data)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    
    # Compute
    try:
        cwr = engine.crop_water_requirement(
            crop=data['crop'],
            planting_date=data['planting_date'],
            latitude=data['latitude'],
            longitude=data['longitude'],
            soil_type=data['soil_type']
        )
    except Exception as e:
        return jsonify({'error': f'Calculation failed: {str(e)}'}), 500
    
    # Optionally save to project if project_id provided
    if data.get('project_id'):
        project = Project.query.get(data['project_id'])
        if project and project.user_id == get_jwt_identity():
            project.design_data = {'cwr': cwr}
            db.session.commit()
    
    return jsonify({'cwr_mm': cwr})

@calc_bp.route('/hydraulic', methods=['POST'])
@jwt_required()
def calculate_hydraulic():
    data = request.get_json()
    pipes = data.get('pipes')
    nodes = data.get('nodes')
    demands = data.get('demands')
    
    if not all([pipes, nodes, demands]):
        return jsonify({'error': 'Missing parameters'}), 400
    
    try:
        result = engine.hydraulic_solver(pipes, nodes, demands)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
    return jsonify(result)

@calc_bp.route('/pump', methods=['POST'])
@jwt_required()
def size_pump():
    data = request.get_json()
    flow = data.get('flow')
    head = data.get('head')
    
    if not flow or not head:
        return jsonify({'error': 'Flow and head required'}), 400
    
    try:
        result = engine.pump_sizing(flow, head)
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
    return jsonify(result)