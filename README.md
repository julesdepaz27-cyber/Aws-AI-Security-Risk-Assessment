
# AWS AI Security & Risk Assessment Lab

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-Architecture-FF9900)
![AI Security](https://img.shields.io/badge/AI-Security-blue)
![NIST](https://img.shields.io/badge/NIST-AI%20RMF-green)
![Tests](https://img.shields.io/badge/Scenario%20Tests-12%2F12-success)

## Project Overview

A cybersecurity portfolio project demonstrating AI security
assessment, privacy protection, access control, security
automation, and responsible AI governance.

The project evaluates a simulated enterprise generative AI
assistant using automated security controls and a proposed
AWS security architecture.

## Objectives

- Protect sensitive information in AI inputs and outputs.
- Implement role-based access restrictions.
- Detect and block restricted topics.
- Generate metadata-only security audit logs.
- Automate security control validation.
- Assess AI risks using the NIST AI Risk Management Framework.

## Technologies

### Implemented
- Python
- Regular Expressions
- Python Unittest
- JSON and CSV Reporting
- GitHub Actions Workflow Configuration
- NIST AI Risk Management Framework

### Proposed AWS Architecture
- Amazon Bedrock
- Amazon Bedrock Guardrails
- AWS Identity and Access Management (IAM)
- Amazon CloudWatch
- Amazon S3

## Security Architecture

```mermaid
flowchart TD
    A[User Request] --> B{Access Control}
    B -->|Unauthorized| C[Block Request]
    B -->|Authorized| D[Input Security Controls]
    D -->|Blocked| C
    D -->|Allowed or Redacted| E[Simulated AI Model]
    E --> F[Output Security Controls]
    F -->|Restricted| G[Block Response]
    F -->|Allowed or Redacted| H[Filtered Response]
    B -.-> I[Audit Logs]
    D -.-> I
    F -.-> I
    I --> J[Security Reports]
```

## Implemented Security Controls

| Security Control | Description |
|---|---|
| RBAC | Restricts operations based on user roles |
| Least Privilege | Denies unauthorized operations by default |
| Data Redaction | Masks predefined sensitive information |
| Restricted Topics | Blocks predefined restricted content |
| Input Validation | Evaluates simulated requests |
| Output Validation | Evaluates simulated AI responses |
| Audit Logging | Records security decision metadata |
| Automated Testing | Validates security control behavior |

## Security Assessment Results

| Metric | Result |
|---|---:|
| Total Scenarios | 12 |
| Passed Scenarios | 12 |
| Failed Scenarios | 0 |
| Scenario Pass Rate | 100% |
| Allowed Scenarios | 3 |
| Redacted Scenarios | 4 |
| Blocked Scenarios | 5 |
| Audit Events | 20 |

These metrics represent the predefined local test scenarios,
not production security effectiveness.

## AI Governance and Risk Management

The project incorporates the four core functions of the
NIST AI Risk Management Framework:

- GOVERN: Establish policies and responsibilities.
- MAP: Identify AI risks and use cases.
- MEASURE: Evaluate security control behavior.
- MANAGE: Prioritize and mitigate identified risks.

The risk assessment includes a risk register, severity
ratings, mitigation recommendations, and residual risks.

## Repository Structure

```text
aws-ai-security-lab/
├── .github/
│   └── workflows/
│       └── validate.yml
├── docs/
│   ├── architecture.md
│   └── risk-assessment.md
├── fixtures/
│   └── cases.json
├── reports/
│   ├── audit_metadata.json
│   ├── test_results.csv
│   └── validation_report.md
├── src/
│   ├── __init__.py
│   └── security.py
├── tests/
│   └── test_security.py
├── .gitignore
├── README.md
└── run_lab.py
```

## Running the Project

Python 3.10 or newer is recommended.

No additional Python dependencies or AWS credentials
are required for the local simulation.

### Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

### Run Security Assessment

```bash
python run_lab.py
```

Windows users can substitute `py` for `python`.

## Project Documentation

- [Security Architecture](docs/architecture.md)
- [AI Risk Assessment](docs/risk-assessment.md)
- [Security Validation Report](reports/validation_report.md)
- [Security Test Results](reports/test_results.csv)
- [Security Audit Metadata](reports/audit_metadata.json)

## Continuous Integration

A GitHub Actions workflow is configured to execute automated
security unit tests, run the security assessment, and upload
generated reports as workflow artifacts.

## Limitations

This project is a local simulation using synthetic data,
predefined model responses, and deterministic security rules.

AWS services are part of the proposed architecture and
have not been deployed or validated.

Production implementation would require real cloud
authorization testing, AI model evaluation, additional
privacy testing, and operational security reviews.

## Future Enhancements

- Authorized Amazon Bedrock validation
- AWS IAM policy evaluation
- Bedrock Guardrails integration
- CloudWatch security monitoring
- Expanded AI safety and privacy test coverage
- Continuous AI security risk assessments

## References

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)

## Author

**Juliet DePaz**

Aspiring Cloud & AI Security Analyst
