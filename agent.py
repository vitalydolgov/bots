import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from dotenv import load_dotenv

load_dotenv()

from bots.config import load_profile
from bots.factory import create_app

app = create_app(load_profile())
