from flask import Flask, render_template
from models.database import init_db
from routes.vehicle_routes import vehicles_bp
from routes.movement_routes import movements_bp
from routes.report_routes import report_bp
from routes.invoice_routes import invoice_bp


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'change-this-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    init_db(app)

    app.register_blueprint(vehicles_bp)
    app.register_blueprint(movements_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(invoice_bp)

    @app.route('/')
    def dashboard():
        from models.vehicle import Vehicle
        from models.movement import Movement
        from datetime import datetime, date

        today = date.today()
        total_vehicles = Vehicle.query.count()
        vehicles_in_stock = Vehicle.query.filter(Vehicle.status.ilike('%stock%')).count()
        entries_today = Movement.query.filter(
            Movement.type == 'entry',
            Movement.date >= datetime.combine(today, datetime.min.time()),
            Movement.date <= datetime.combine(today, datetime.max.time())
        ).count()
        exits_today = Movement.query.filter(
            Movement.type == 'exit',
            Movement.date >= datetime.combine(today, datetime.min.time()),
            Movement.date <= datetime.combine(today, datetime.max.time())
        ).count()

        return render_template(
            'dashboard.html',
            total_vehicles=total_vehicles,
            vehicles_in_stock=vehicles_in_stock,
            entries_today=entries_today,
            exits_today=exits_today
        )

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', debug=True)
