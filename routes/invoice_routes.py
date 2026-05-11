from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime
from models.database import db
from models.invoice import Invoice
from models.movement import Movement

invoice_bp = Blueprint('invoices', __name__, template_folder='../templates')
RATE_PER_MOVEMENT = 140.0


def validate_invoice(invoice):
    same_day_movements = Movement.query.filter(
        Movement.date >= datetime.combine(invoice.date, datetime.min.time()),
        Movement.date <= datetime.combine(invoice.date, datetime.max.time()),
        Movement.location == invoice.location
    ).all()
    movement_count = len(same_day_movements)
    expected_amount = movement_count * RATE_PER_MOVEMENT
    difference = invoice.amount - expected_amount
    status = 'OK' if abs(difference) < 1e-2 else 'Mismatch'
    return {
        'movement_count': movement_count,
        'expected_amount': expected_amount,
        'difference': difference,
        'status': status
    }


@invoice_bp.route('/invoices')
def list_invoices():
    invoices = Invoice.query.order_by(Invoice.date.desc()).all()
    invoice_validations = [
        (invoice, validate_invoice(invoice))
        for invoice in invoices
    ]
    return render_template('invoices.html', invoice_validations=invoice_validations)


@invoice_bp.route('/invoices/new', methods=['GET', 'POST'])
def new_invoice():
    if request.method == 'POST':
        date_value = request.form.get('date')
        location = request.form.get('location', '').strip()
        amount = request.form.get('amount')

        if not date_value or not location or not amount:
            flash('Fecha, ubicación y monto son obligatorios.', 'danger')
            return render_template('invoice_form.html', form=request.form)

        try:
            invoice = Invoice(
                date=datetime.fromisoformat(date_value).date(),
                location=location,
                amount=float(amount)
            )
            db.session.add(invoice)
            db.session.commit()
            flash('Factura registrada correctamente.', 'success')
            return redirect(url_for('invoices.list_invoices'))
        except ValueError:
            flash('Monto inválido. Use un número válido.', 'danger')

    return render_template('invoice_form.html', form={})
