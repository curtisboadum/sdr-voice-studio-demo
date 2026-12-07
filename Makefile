PYTHON ?= python3

.PHONY: verify test-config web-verify test-endpoint links index audit bootstrap clean

verify: test-config web-verify test-endpoint links index

test-config:
	$(PYTHON) -m unittest discover -s tests -p 'test_config.py' -v

web/node_modules/.sdr-installed: web/package.json web/package-lock.json
	cd web && npm ci --no-audit --no-fund
	@touch web/node_modules/.sdr-installed

web/node_modules: web/node_modules/.sdr-installed

web-verify: web/node_modules
	cd web && npm run typecheck
	cd web && npm run build

test-endpoint: web-verify
	$(PYTHON) -m unittest discover -s tests -p 'test_local_endpoint.py' -v

links:
	$(PYTHON) _tools/links.py

index:
	$(PYTHON) _tools/index.py

audit: web/node_modules
	cd web && npm audit --omit=dev --audit-level=high

bootstrap: web/node_modules
	@echo "Web dependencies installed. The config tests need no Python packages."

clean:
	rm -rf web/.next web/node_modules/.sdr-installed
