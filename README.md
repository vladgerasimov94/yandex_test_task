# yandex_test_task

## Before launch

### Create and activate venv
```bash
python3 -m venv .venv
source .venv/bin/activate
```
### Install requirements
```bash
pip install -r requirements.txt
```
### Development requirements:
```bash
pip install -r requirements-dev.txt
```

## Run delivery example
```bash
python3 app/delivery_task.py
```

### Run tests
> All tests are marked with pytest.mark.
> You may see all markers in `pytest.ini` file

Example test run:
```bash
pytest -m "all_tests" -v
```
