from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from models.database import db
from models.vehicle import Vehicle

vehicles_bp = Blueprint('vehicles', __name__, template_folder='../templates')


@vehicles_bp.route('/vehicles')
def list_vehicles():
    query = request.args.get('q', '').strip()
    vehicles = Vehicle.query
    if query:
        search_pattern = f'%{query}%'
        vehicles = vehicles.filter(Vehicle.license_plate.ilike(search_pattern))
    vehicles = vehicles.order_by(Vehicle.created_at.desc()).all()
    return render_template('vehicles.html', vehicles=vehicles, query=query)


@vehicles_bp.route('/vehicles/new', methods=['GET', 'POST'])
def new_vehicle():
    if request.method == 'POST':
        license_plate = request.form.get('license_plate', '').strip().upper()
        brand = request.form.get('brand', '').strip()
        model = request.form.get('model', '').strip()
        status = request.form.get('status', 'In stock').strip()
        location = request.form.get('location', '').strip()

        if not license_plate or not brand or not model or not location:
            flash('Todos los campos obligatorios deben completarse.', 'danger')
            return render_template('vehicle_form.html', form=request.form)

        vehicle = Vehicle(
            license_plate=license_plate,
            brand=brand,
            model=model,
            status=status,
            location=location
        )

        db.session.add(vehicle)
        try:
            db.session.commit()
            flash('Vehículo agregado correctamente.', 'success')
            return redirect(url_for('vehicles.list_vehicles'))
        except IntegrityError:
            db.session.rollback()
            flash('La placa ya existe. Use otra placa única.', 'danger')

    return render_template('vehicle_form.html', form={})


@vehicles_bp.route('/vehicles/edit/<int:vehicle_id>', methods=['GET', 'POST'])
def edit_vehicle(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)

    if request.method == 'POST':
        vehicle.license_plate = request.form.get('license_plate', '').strip().upper()
        vehicle.brand = request.form.get('brand', '').strip()
        vehicle.model = request.form.get('model', '').strip()
        vehicle.status = request.form.get('status', 'In stock').strip()
        vehicle.location = request.form.get('location', '').strip()

        if not vehicle.license_plate or not vehicle.brand or not vehicle.model or not vehicle.location:
            flash('Todos los campos obligatorios deben completarse.', 'danger')
            return render_template('vehicle_form.html', form=request.form, vehicle=vehicle)

        try:
            db.session.commit()
            flash('Vehículo actualizado correctamente.', 'success')
            return redirect(url_for('vehicles.list_vehicles'))
        except IntegrityError:
            db.session.rollback()
            flash('La placa ya existe. Use otra placa única.', 'danger')

    return render_template('vehicle_form.html', vehicle=vehicle, form={})


@vehicles_bp.route('/vehicles/delete/<int:vehicle_id>', methods=['POST'])
def delete_vehicle(vehicle_id):
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    db.session.delete(vehicle)
    db.session.commit()
    flash('Vehículo eliminado con éxito.', 'success')
    return redirect(url_for('vehicles.list_vehicles'))
