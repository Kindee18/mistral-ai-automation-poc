.PHONY: test audit help

help:
	@echo "Mistral AI Infrastructure Monitor: High-Performance Workload Observability"
	@echo ""
	@echo "Usage:"
	@echo "  make audit    Run the automated workload health check (simulation)"
	@echo "  make test     Run unit tests for the monitor logic"

audit:
	@echo "[START] Starting AI Workload Audit..."
	@python3 src/main.py

test:
	@echo "[SETUP] Running verification tests..."
	@python3 -m pytest tests/
