UV ?= uv

.PHONY: all sync check sim test dashboard clean

all: check sim test

sync:
	$(UV) sync

check:
	$(UV) run python 02_Modell/modell.py

sim:
	$(UV) run python 02_Modell/modell.py

test:
	$(UV) run pytest

dashboard:
	$(UV) run python 02_Modell/dashboard_data.py

clean:
	rm -rf .pytest_cache **/__pycache__
