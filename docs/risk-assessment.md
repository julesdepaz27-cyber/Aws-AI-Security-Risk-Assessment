
# AI Security Risk Assessment

## Executive Summary

This assessment evaluates security and privacy risks associated
with a simulated enterprise generative AI assistant.

The assessment is aligned with the NIST AI Risk Management
Framework (AI RMF) at a foundational level.

## Assessment Scope

- AI input and output security
- Sensitive information protection
- Identity and access management
- Restricted-topic filtering
- Security audit logging
- Responsible AI governance

## Risk Scoring Methodology

Risk Score = Likelihood × Impact

| Score | Severity |
|---|---|
| 1-2 | Low |
| 3-4 | Medium |
| 6-9 | High |

Likelihood and impact are each rated from 1 to 3.
Ratings represent illustrative risk judgments.

## Risk Register

| ID | Risk | Likelihood | Impact | Score | Severity |
|---|---|---:|---:|---:|---|
| R01 | Sensitive data exposure in input | 3 | 3 | 9 | High |
| R02 | Sensitive data exposure in output | 2 | 3 | 6 | High |
| R03 | Unauthorized AI access | 2 | 3 | 6 | High |
| R04 | Restricted information disclosure | 2 | 3 | 6 | High |
| R05 | Sensitive information in audit logs | 2 | 3 | 6 | High |
| R06 | Inaccurate AI-generated responses | 3 | 3 | 9 | High |
| R07 | Service disruption or excessive costs | 2 | 2 | 4 | Medium |

## Security Controls and Mitigation

| Risk | Mitigation | Validation Status |
|---|---|---|
| R01 | Input data redaction | Passed local tests |
| R02 | Output data redaction | Passed local tests |
| R03 | Role-based access restrictions | Passed local tests |
| R04 | Restricted-topic filtering | Passed local tests |
| R05 | Metadata-only audit logging | Passed local tests |
| R06 | Model evaluation and human review | Not validated |
| R07 | Cloud monitoring and budget controls | Proposed |

## NIST AI RMF Alignment

### GOVERN

- Define AI security policies and responsibilities.
- Establish acceptable AI use requirements.
- Document governance and risk ownership.

### MAP

- Identify AI application use cases.
- Identify sensitive information and affected users.
- Document potential security and privacy risks.

### MEASURE

- Evaluate security controls using predefined scenarios.
- Measure expected versus actual test outcomes.
- Document security assessment evidence.

### MANAGE

- Prioritize identified risks.
- Recommend mitigation strategies.
- Monitor unresolved risks.
- Require additional validation before production deployment.

## Security Assessment Results

- Total simulated scenarios: 12
- Passed scenarios: 12
- Pass rate: 100%
- Blocked scenarios: 5
- Redacted scenarios: 4
- Allowed scenarios: 3
- Audit events: 20

## Residual Risks

The simulated security controls have limited coverage.

Remaining risks include:

- Sensitive information not detected by pattern matching.
- Restricted topics expressed using different wording.
- Real-world identity and access management failures.
- AI-generated misinformation or inaccurate responses.
- Unvalidated AWS infrastructure and logging configurations.

Successful local tests do not establish production readiness.

## Recommendations

- Validate the architecture in an authorized AWS environment.
- Evaluate Amazon Bedrock Guardrails.
- Validate real AWS IAM permissions.
- Establish appropriate cloud logging and retention controls.
- Expand the security test scenarios.
- Require human review for high-risk AI use cases.

## Conclusion

The local simulation demonstrates foundational AI security
assessment, automated control validation, and risk management.

Additional testing is required before production approval.

## References

- NIST AI Risk Management Framework:
  https://www.nist.gov/itl/ai-risk-management-framework
- Amazon Bedrock Guardrails:
  https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html
