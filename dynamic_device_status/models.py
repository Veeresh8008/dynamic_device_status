from db import db
from datetime import datetime
from sqlalchemy.dialects.postgresql import JSONB

class Company(db.Model):
    __tablename__ = 'companies'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False)
    devices = db.relationship('Device', backref='company', lazy='select')

class Device(db.Model):
    __tablename__ = 'devices'
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.Text, nullable=False)
    meta = db.Column(JSONB, default={})

class DeviceReading(db.Model):
    __tablename__ = 'device_readings'
    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(db.Integer, db.ForeignKey('devices.id', ondelete='CASCADE'), nullable=False)
    reading = db.Column(JSONB, default={})
    created_at = db.Column(db.DateTime(timezone=True), default=datetime.utcnow)