set -e

alembic upgrade head
python create_admin.py
uvicorn src.main:app --host 0.0.0.0 --port $PORT