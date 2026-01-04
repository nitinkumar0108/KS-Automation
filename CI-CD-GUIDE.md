# CI/CD Pipeline Documentation

## Overview
This project uses GitHub Actions for continuous integration and continuous deployment (CI/CD). The pipeline automatically runs tests, performs code quality checks, and generates reports.

## Workflows

### 1. **CI/CD Pipeline** (`ci-cd.yml`)
**Triggers:**
- Push to `main`, `develop`, or `nitink01` branches
- Pull requests to `main` or `develop`
- Manual trigger via workflow_dispatch

**Jobs:**

#### Test Job
- Runs on: Ubuntu Latest
- Python versions: 3.9, 3.10, 3.11, 3.12
- Steps:
  - Checkout code
  - Set up Python environment
  - Cache dependencies for faster builds
  - Install test dependencies
  - Run pytest with coverage
  - Generate HTML reports
  - Upload test results as artifacts
  - Upload coverage to Codecov

#### Lint Job
- Code quality checks using:
  - **flake8**: Python linting
  - **black**: Code formatting validation
  - **pylint**: Code analysis

#### Security Job
- Security scanning using:
  - **bandit**: Python security issues scanner
  - **safety**: Dependency vulnerability checker

#### Deploy Job
- Runs only on main branch
- Deploys coverage reports to GitHub Pages

### 2. **Manual Test Execution** (`manual-test.yml`)
**Triggers:**
- Manual trigger only

**Features:**
- Choose specific test file or run all tests
- Select Python version (3.9 - 3.12)
- Generate and download HTML test reports

**How to run:**
1. Go to Actions tab in GitHub
2. Select "Manual Test Execution"
3. Click "Run workflow"
4. Choose options and run

### 3. **Scheduled Tests** (`scheduled-tests.yml`)
**Triggers:**
- Runs daily at 2 AM UTC
- Manual trigger option available

**Features:**
- Automatic daily test execution
- Generates test reports
- Creates GitHub issue on failure
- Retains reports for 30 days

## Artifacts

All workflows generate artifacts that can be downloaded:

| Artifact | Description | Retention |
|----------|-------------|-----------|
| test-results | HTML test reports and coverage | 30 days |
| security-report | Bandit security scan results | 30 days |
| scheduled-test-results | Daily test execution reports | 30 days |

## Setup Instructions

### 1. Enable GitHub Actions
- GitHub Actions is enabled by default
- Push the workflow files to trigger the pipeline

### 2. Configure Secrets (Optional)
For enhanced features, add these secrets in GitHub repository settings:

```
Settings → Secrets and variables → Actions → New repository secret
```

**Recommended secrets:**
- `CODECOV_TOKEN`: For coverage reporting (optional)
- `SLACK_WEBHOOK`: For Slack notifications (optional)

### 3. Enable GitHub Pages (Optional)
To view coverage reports online:
1. Go to repository Settings
2. Navigate to Pages
3. Set source to `gh-pages` branch
4. Save

### 4. Branch Protection Rules
Set up branch protection for `main`:
1. Settings → Branches → Add rule
2. Branch name pattern: `main`
3. Enable:
   - Require status checks to pass
   - Require branches to be up to date
   - Require CI/CD tests to pass

## Viewing Results

### Test Results
1. Go to Actions tab
2. Click on workflow run
3. Download artifacts from the run summary

### Coverage Report
- View in artifacts
- Or visit GitHub Pages: `https://nitinkumar0108.github.io/KS-Automation/`

### Status Badges
Add to README.md:

```markdown
![CI/CD Pipeline](https://github.com/nitinkumar0108/KS-Automation/workflows/CI/CD%20Pipeline/badge.svg)
![Tests](https://github.com/nitinkumar0108/KS-Automation/workflows/Tests/badge.svg)
```

## Local Development

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run tests locally (matching CI)
```bash
# Run all tests
pytest -v --html=report.html --self-contained-html --cov=. --cov-report=html

# Run specific test
pytest tests/test_create_user.py -v

# Run with coverage
pytest --cov=. --cov-report=html
```

### Code quality checks
```bash
# Linting
flake8 .

# Format check
black --check .

# Security scan
bandit -r .
```

## Customization

### Modify Test Schedule
Edit `.github/workflows/scheduled-tests.yml`:
```yaml
schedule:
  - cron: '0 2 * * *'  # Change time/frequency
```

Cron examples:
- `0 */6 * * *` - Every 6 hours
- `0 0 * * 1` - Every Monday at midnight
- `0 9,17 * * 1-5` - 9 AM and 5 PM on weekdays

### Add More Python Versions
Edit `ci-cd.yml`:
```yaml
strategy:
  matrix:
    python-version: [3.9, 3.10, 3.11, 3.12, 3.13]  # Add new version
```

### Add Notifications
Add Slack notification step:
```yaml
- name: Slack Notification
  uses: 8398a7/action-slack@v3
  with:
    status: ${{ job.status }}
    webhook_url: ${{ secrets.SLACK_WEBHOOK }}
  if: always()
```

## Troubleshooting

### Tests failing in CI but passing locally
- Check Python version compatibility
- Verify dependencies in requirements.txt
- Check environment-specific configurations

### Artifacts not uploading
- Ensure file paths are correct
- Check if files are generated before upload step

### Workflow not triggering
- Check branch names in trigger configuration
- Verify GitHub Actions is enabled
- Check branch protection rules

## Best Practices

1. ✅ Always run tests locally before pushing
2. ✅ Keep requirements.txt updated
3. ✅ Review test reports regularly
4. ✅ Monitor scheduled test results
5. ✅ Fix failing tests immediately
6. ✅ Update Python versions periodically
7. ✅ Review security scan reports

## Support

For issues or questions:
1. Check GitHub Actions logs
2. Review test artifacts
3. Create an issue in the repository
