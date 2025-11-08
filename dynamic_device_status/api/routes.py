from flask import Blueprint, jsonify, current_app
from db import db
from models import Company, Device, DeviceReading
from sqlalchemy import func
from datetime import datetime, timezone
from config import ONLINE_THRESHOLD_SECONDS

bp = Blueprint('api', __name__, url_prefix='/api')

@bp.route('/companies', methods=['GET'])
def get_companies():
    companies = Company.query.order_by(Company.name).all()
    return jsonify([{'id': c.id, 'name': c.name} for c in companies])

@bp.route('/companies/<int:company_id>/devices', methods=['GET'])
def get_devices_for_company(company_id):
    threshold_seconds = int(current_app.config.get('ONLINE_THRESHOLD_SECONDS', ONLINE_THRESHOLD_SECONDS))
    subq = db.session.query(
        DeviceReading.device_id,
        func.max(DeviceReading.created_at).label('last_ts')
    ).group_by(DeviceReading.device_id).subquery()
    query = db.session.query(Device.id, Device.name, subq.c.last_ts).outerjoin(subq, Device.id == subq.c.device_id).filter(Device.company_id == company_id)
    now = datetime.now(timezone.utc)
    devices = []
    for d in query.all():
        last_ts = d.last_ts
        if last_ts and last_ts.tzinfo is None:
            last_ts = last_ts.replace(tzinfo=timezone.utc)
        status = 'offline'
        if last_ts and (now - last_ts).total_seconds() <= threshold_seconds:
            status = 'online'
        devices.append({'id': d.id, 'name': d.name, 'last_seen': last_ts.isoformat() if last_ts else None, 'status': status})
    return jsonify(devices)