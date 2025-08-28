from datetime import datetime
from . import db

class Org(db.Model):
    __tablename__ = 'orgs'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    billing_info = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f'<Org {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'billing_info': self.billing_info,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_active': self.is_active
        }

