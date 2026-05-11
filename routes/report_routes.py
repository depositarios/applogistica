from flask import Blueprint, render_template, request
from datetime import datetime, timedelta
from models.movement import Movement

report_bp = Blueprint('reports', __name__, template_folder='../templates')


@report_bp.route('/reports')
def reports():
    period = request.args.get('period', 'daily')
    now = datetime.now()

    if period == 'weekly':
        start = now - timedelta(days=7)
        title = 'Movimientos Semanales'
    elif period == 'monthly':
        start = now - timedelta(days=30)
        title = 'Movimientos Mensuales'
    else:
        start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        title = 'Movimientos del Día'

    movements = Movement.query.filter(Movement.date >= start).order_by(Movement.date.desc()).all()

    entries = [m for m in movements if m.type == 'entry']
    exits = [m for m in movements if m.type == 'exit']
    total_by_type = {
        'entries': len(entries),
        'exits': len(exits)
    }

    labels = []
    entry_counts = []
    exit_counts = []
    bucket = {}

    for movement in movements:
        bucket_key = movement.date.strftime('%Y-%m-%d')
        if bucket_key not in bucket:
            bucket[bucket_key] = {'entries': 0, 'exits': 0}
        movement_key = 'entries' if movement.type == 'entry' else 'exits'
        bucket[bucket_key][movement_key] += 1

    for label in sorted(bucket.keys()):
        labels.append(label)
        entry_counts.append(bucket[label]['entries'])
        exit_counts.append(bucket[label]['exits'])

    return render_template(
        'reports.html',
        movements=movements,
        period=period,
        title=title,
        total_by_type=total_by_type,
        chart_labels=labels,
        chart_entries=entry_counts,
        chart_exits=exit_counts
    )
