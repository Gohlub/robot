# ROBOT

Python client for a [Viam](https://www.viam.com/) robot (`camera-1`, `arm-1`, `gripper-1`, `table`).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Fill in `.env` with your Viam API key, key ID, and robot address.

## Run

```bash
source .venv/bin/activate
python main.py
```

## Resources

The script connects and prints resource names, then samples:

- `camera-1` — `get_images()`
- `arm-1` — `get_end_position()`
- `gripper-1` / `table` — `is_moving()`

The `ocr-model` generic service call remains commented out until command args are known.
