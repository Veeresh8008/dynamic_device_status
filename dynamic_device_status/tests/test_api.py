import pytest
from app import create_app
from db import db
from models import Company, Device, DeviceReading
from datetime import datetime, timezone

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        c = Company(name='TestCo'); db.session.add(c); db.session.flush()
        d = Device(company_id=c.id, name='Device1'); db.session.add(d); db.session.commit()
        yield app.test_client()

def test_companies(client):
    res = client.get('/api/companies'); assert res.status_code == 200

def test_device_status(client):
    with client.application.app_context():
        d = Device.query.first(); r = DeviceReading(device_id=d.id, created_at=datetime.now(timezone.utc))
        db.session.add(r); db.session.commit()
    res = client.get('/api/companies/1/devices')
    assert res.status_code == 200
    assert res.get_json()[0]['status'] == 'online'