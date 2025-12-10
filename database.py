"""
Database models and configuration for production deployment
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, Boolean, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./provider_db.db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Database Models

class DirectoryEntry(Base):
    """Provider directory entry model"""
    __tablename__ = "directory_entries"

    id = Column(Integer, primary_key=True, index=True)
    provider_name = Column(String(255), nullable=False)
    npi = Column(String(10), index=True, nullable=False)
    license_number = Column(String(100), index=True, nullable=False)
    license_type = Column(String(100))
    expiration_date = Column(String(50))
    issuing_state = Column(String(50))
    status = Column(String(20), default="Active")
    confidence = Column(Float)
    verified_at = Column(DateTime, default=datetime.utcnow)
    deprecated_at = Column(DateTime, nullable=True)
    blockchain_tx = Column(String(255), index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class BlockchainRecord(Base):
    """Blockchain ledger record model"""
    __tablename__ = "blockchain_records"

    id = Column(Integer, primary_key=True, index=True)
    tx_id = Column(String(255), unique=True, index=True, nullable=False)
    block_hash = Column(String(255), nullable=False)
    data_hash = Column(String(255), nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
    validators = Column(Integer, default=4)
    consensus = Column(String(50), default="Achieved")
    data = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)


class ValidationLog(Base):
    """Validation attempt log model"""
    __tablename__ = "validation_logs"

    id = Column(Integer, primary_key=True, index=True)
    provider_name = Column(String(255))
    npi = Column(String(10), index=True)
    license_number = Column(String(100))
    confidence_score = Column(Float)
    npi_check_result = Column(JSON)
    state_board_check_result = Column(JSON)
    dea_check_result = Column(JSON)
    sanctions_check_result = Column(JSON)
    anomalies = Column(JSON)
    validated_at = Column(DateTime, default=datetime.utcnow)
    success = Column(Boolean, default=True)


class DocumentProcessingLog(Base):
    """Document processing log model"""
    __tablename__ = "document_processing_logs"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255))
    file_type = Column(String(50))
    file_size = Column(Integer)
    extracted_data = Column(JSON)
    processing_time = Column(Float)
    success = Column(Boolean, default=True)
    error_message = Column(Text, nullable=True)
    processed_at = Column(DateTime, default=datetime.utcnow)


class AuditTrail(Base):
    """Complete audit trail model"""
    __tablename__ = "audit_trails"

    id = Column(Integer, primary_key=True, index=True)
    action = Column(String(100))
    entity_type = Column(String(50))
    entity_id = Column(String(255))
    user_id = Column(String(255), nullable=True)
    changes = Column(JSON)
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String(50), nullable=True)


# Database utility functions

def get_db():
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


def seed_sample_data():
    """Seed database with sample data for testing"""
    db = SessionLocal()

    try:
        # Check if data already exists
        existing = db.query(DirectoryEntry).first()
        if existing:
            print("Sample data already exists")
            return

        # Create sample directory entries
        sample_entries = [
            DirectoryEntry(
                provider_name="Dr. Sarah Chen",
                npi="1234567890",
                license_number="MD-CA-45678",
                license_type="Medical License",
                expiration_date="2026-12-31",
                issuing_state="California",
                status="Active",
                confidence=98.5,
                blockchain_tx="TX-SAMPLE001",
                verified_at=datetime.utcnow()
            ),
            DirectoryEntry(
                provider_name="Dr. Michael Johnson",
                npi="0987654321",
                license_number="DO-TX-12345",
                license_type="Osteopathic License",
                expiration_date="2027-06-30",
                issuing_state="Texas",
                status="Active",
                confidence=99.2,
                blockchain_tx="TX-SAMPLE002",
                verified_at=datetime.utcnow()
            )
        ]

        db.add_all(sample_entries)
        db.commit()
        print("Sample data seeded successfully!")

    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


def tamper_record(record_id: int):
    """Simulate a cyber attack by modifying a record without updating the blockchain"""
    db = SessionLocal()
    try:
        record = db.query(DirectoryEntry).filter(DirectoryEntry.id == record_id).first()
        if record:
            # Change the license number effectively "hacking" the database
            record.license_number = "FAKE-LICENSE-000"
            record.status = "Compromised"
            db.commit()
            return True
        return False
    except Exception:
        db.rollback()
        return False
    finally:
        db.close()


if __name__ == "__main__":
    print("Initializing database...")
    init_db()
    print("\nSeeding sample data...")
    seed_sample_data()
    print("\nDatabase setup complete!")