
#!/usr/bin/env bash

set -euo pipefail

PROJECT_DIR="/home/yuvab/python-60-days/script-07"

echo "Creating Script 7 project structure..."

cd "$PROJECT_DIR"

# Create directories
mkdir -p \
    config \
    test-data/app-logs \
    test-data/archived \
    reports \
    logs \
    src

# Create Python files
touch \
    src/main.py \
    src/config_loader.py \
    src/log_discovery.py \
    src/archive_manager.py \
    src/report_generator.py

# Create configuration and documentation files
touch \
    config/cleanup_config.json \
    README.md \
    .gitignore

# Create sample log files
touch \
    test-data/app-logs/application-1.log \
    test-data/app-logs/application-2.log \
    test-data/app-logs/application-3.log \
    test-data/app-logs/database-1.log \
    test-data/app-logs/nginx-access.log \
    test-data/app-logs/nginx-error.log

# Add sample log content
echo "Application started successfully" \
    > test-data/app-logs/application-1.log

echo "Application processing customer transactions" \
    > test-data/app-logs/application-2.log

echo "Application shutdown completed" \
    > test-data/app-logs/application-3.log

echo "Database connection timeout" \
    > test-data/app-logs/database-1.log

echo "HTTP 200 GET /api/customers" \
    > test-data/app-logs/nginx-access.log

echo "HTTP 500 Internal Server Error" \
    > test-data/app-logs/nginx-error.log

# Add initial configuration
cat > config/cleanup_config.json <<'EOF'
{
    "log_directory": "test-data/app-logs",
    "archive_directory": "test-data/archived",
    "retention_days": 30,
    "archive_format": "tar.gz",
    "delete_after_verification": false,
    "report_directory": "reports"
}
EOF

# Add Git ignore rules
cat > .gitignore <<'EOF'
.venv/
__pycache__/
*.pyc
logs/*.log
reports/*.json
EOF

echo
echo "Script 7 project structure created successfully!"
echo
echo "Project files:"
find . -maxdepth 3 -type f | sort

echo
echo "Setup completed."

