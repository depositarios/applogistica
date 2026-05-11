# MOSAICO Vehicle Stock Management

A professional Flask-based internal tool for managing vehicle stock, movement tracking, reports, and invoice validation for MOSAICO Servicios Judiciales.

## Features
- Vehicle management with add/edit/delete
- Movement entry and exit history for each vehicle
- Dashboard with visual summary statistics
- Reports filtered by daily, weekly, and monthly movements
- Invoice validation with mismatches highlighted
- Search by license plate, flash messages, and responsive Bootstrap UI

## Run locally
1. Create a Python virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the application:
   ```bash
   python app.py
   ```
4. Open http://127.0.0.1:5000 in your browser.

## Database schema
- `vehicles`:
  - `id`, `license_plate`, `brand`, `model`, `status`, `location`, `created_at`
- `movements`:
  - `id`, `vehicle_id`, `type`, `date`, `notes`, `location`
- `invoices`:
  - `id`, `date`, `location`, `amount`, `created_at`

## Notes
- The app uses SQLite and will create `database.db` automatically.
- For production, update `SECRET_KEY` and use a proper deployment server.
