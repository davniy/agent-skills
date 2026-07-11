.PHONY: validate catalog list package clean

validate:
	python3 scripts/validate.py --check-catalog

catalog:
	python3 scripts/update_catalog.py

list:
	python3 scripts/list-skills.py

package:
	python3 scripts/package.py

clean:
	rm -rf dist __pycache__ scripts/__pycache__
