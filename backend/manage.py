"""
Database migration management using Flask-Migrate
"""
from flask.cli import FlaskGroup
from app import create_app, db
from app.config import Config
from app.models import User, Alert, AlertHistory, TimeSeriesData, PredictionHistory

app = create_app(Config)
cli = FlaskGroup(app)

@cli.command("init_db")
def init_db():
    """Initialize the database"""
    db.create_all()
    print("✅ Database tables created successfully")

@cli.command("seed_db")
def seed_db():
    """Seed database with initial data"""
    # Create admin user
    admin = User.query.filter_by(email='admin@smartgrid.com').first()
    if not admin:
        admin = User(
            email='admin@smartgrid.com',
            username='admin',
            role='admin'
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin user created: admin@smartgrid.com / admin123")
    else:
        print("ℹ️  Admin user already exists")

@cli.command("drop_db")
def drop_db():
    """Drop all database tables"""
    if input("Are you sure you want to drop all tables? (yes/no): ") == "yes":
        db.drop_all()
        print("✅ All tables dropped")

if __name__ == "__main__":
    cli()
