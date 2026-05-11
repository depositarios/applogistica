from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from models.database import db
from models.vehicle import Vehicle
from models.movement import Movement

movements_bp = Blueprint('movements', __name__, template_folder='../templates')


@movements_bp.route('/movements', methods=['GET', 'POST'])
def list_movements():
    vehicles = Vehicle.query.order_by(Vehicle.license_plate).all()

    if request.method == 'POST':
        vehicle_id = request.form.get('vehicle_id')
        license_plate = request.form.get('license_plate', '').strip().upper()
        brand = request.form.get('brand', '').strip()
        model = request.form.get('model', '').strip()
        movement_type = request.form.get('type')
        date_value = request.form.get('date')
        notes = request.form.get('notes', '').strip()

        if not license_plate or not brand or not model or not movement_type or not date_value:
            flash('Asegúrese de completar matrícula, marca, modelo, tipo y fecha.', 'danger')
            return render_template('movements.html', vehicles=vehicles, form=request.form)

        vehicle = None
        if vehicle_id:
            vehicle = Vehicle.query.get(vehicle_id)
        if not vehicle and license_plate:
            vehicle = Vehicle.query.filter_by(license_plate=license_plate).first()

        if not vehicle:
            vehicle = Vehicle(
                license_plate=license_plate,
                brand=brand,
                model=model,
                status='In stock',
                location='Depósito MOSAICO'
            )
            db.session.add(vehicle)
            db.session.commit()
            flash('Vehículo nuevo creado automáticamente para el movimiento.', 'success')

        movement = Movement(
            vehicle_id=vehicle.id,
            type=movement_type,
            date=datetime.fromisoformat(date_value),
            notes=notes,
            location=vehicle.location
        )

        db.session.add(movement)
        db.session.commit()
        flash('Movimiento registrado correctamente.', 'success')
        return redirect(url_for('movements.list_movements'))

    vehicle_id = request.args.get('vehicle_id')
    selected_vehicle = None
    if vehicle_id:
        selected_vehicle = Vehicle.query.get(vehicle_id)
        movements = Movement.query.filter_by(vehicle_id=vehicle_id).order_by(Movement.date.desc()).all()
    else:
        movements = Movement.query.order_by(Movement.date.desc()).limit(120).all()

    return render_template('movements.html', vehicles=vehicles, movements=movements, selected_vehicle=selected_vehicle, form={})


@movements_bp.route('/movements/vehicle/<int:vehicle_id>')
def vehicle_history(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    history = Movement.query.filter_by(vehicle_id=vehicle_id).order_by(Movement.date.desc()).all()
    return render_template('movements.html', vehicles=Vehicle.query.order_by(Vehicle.license_plate).all(), movements=history, selected_vehicle=vehicle)
