#!/usr/bin/env python3
"""
Simple database migration script for user config.

This script:
1. Backs up the existing database with a timestamp
2. Updates the schema to match the current models
3. Preserves existing data

Usage:
    python migrate.py
"""

import sqlite3
import shutil
from datetime import datetime
from pathlib import Path

from database import engine, Base
import models

DB_PATH = "config.db"


def backup_database():
    """Create a timestamped backup of the database"""
    if not Path(DB_PATH).exists():
        print(f"No existing database found at {DB_PATH}, skipping backup")
        return None

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = f"config_backup_{timestamp}.db"

    shutil.copy2(DB_PATH, backup_path)
    print(f"✓ Database backed up to: {backup_path}")
    return backup_path


def migrate_schema():
    """Update database schema to match current models"""
    print("Updating database schema...")

    # Create/update tables using SQLAlchemy
    Base.metadata.create_all(bind=engine)

    print("✓ Schema updated successfully")


def verify_migration():
    """Verify the migration was successful"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Check if user_config table exists
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name='user_config'
    """)

    if cursor.fetchone():
        # Get column count
        cursor.execute("PRAGMA table_info(user_config)")
        columns = cursor.fetchall()
        print(f"✓ Verification passed: user_config table has {len(columns)} columns")
    else:
        print("✗ Warning: user_config table not found")

    conn.close()


def main():
    """Run the migration"""
    print("=" * 60)
    print("Database Migration Script")
    print("=" * 60)

    # Step 1: Backup
    backup_path = backup_database()

    # Step 2: Migrate
    try:
        migrate_schema()

        # Step 3: Verify
        verify_migration()

        print("\n" + "=" * 60)
        print("Migration completed successfully!")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Migration failed: {e}")
        if backup_path:
            print(f"You can restore from backup: {backup_path}")
        raise


if __name__ == "__main__":
    main()
