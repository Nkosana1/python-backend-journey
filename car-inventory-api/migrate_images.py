from database import get_connection

with get_connection() as conn:
    with conn.cursor() as cursor:
        cursor.execute("""
            ALTER TABLE cars
            ADD COLUMN IF NOT EXISTS image_url TEXT;
        """)

    conn.commit()

print("Image URL column added successfully!")