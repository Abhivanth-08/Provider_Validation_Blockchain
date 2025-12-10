from database import init_db, seed_sample_data, tamper_record, SessionLocal, DirectoryEntry
import os

def test_db_operations():
    print("Testing DB Operations...")
    
    # 1. Init DB
    if os.path.exists("provider_db.db"):
        os.remove("provider_db.db")
    init_db()
    
    # 2. Seed Data
    seed_sample_data()
    
    db = SessionLocal()
    entries = db.query(DirectoryEntry).all()
    print(f"Entries after seed: {len(entries)}")
    assert len(entries) >= 2, "Seeding failed"
    
    # 3. Test Tamper
    target_id = entries[0].id
    original_license = entries[0].license_number
    print(f"Original License: {original_license}")
    
    success = tamper_record(target_id)
    assert success, "Tamper function returned False"
    
    db.expire_all() # Refresh
    tampered_entry = db.query(DirectoryEntry).filter(DirectoryEntry.id == target_id).first()
    print(f"New License: {tampered_entry.license_number}")
    print(f"Status: {tampered_entry.status}")
    
    assert tampered_entry.license_number == "FAKE-LICENSE-000", "Tamper failed to change license"
    assert tampered_entry.status == "Compromised", "Tamper failed to update status"
    
    print("✅ Logic Verification Successful!")

if __name__ == "__main__":
    test_db_operations()
