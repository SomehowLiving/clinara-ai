# Security and Governance

ClinaraAI handles sensitive clinical-style workflows, so deployments should be treated as high-trust systems even when used for research or demonstrations.

## Identity and Access

- JWT bearer authentication protects authenticated API calls.
- Role-based access control separates patient, clinician, and institution-level workflows.
- Identity provider support can be configured for controlled institutional access.
- Administrative actions should be audited before production use.

## Data Protection

Use HTTPS/TLS for all deployed API, frontend, and WebSocket traffic. PostgreSQL data should be protected with disk encryption, restricted credentials, and least-privilege network access.

The application separates patient identifiers from assessment workflows where possible, and generated clinical PDFs should be treated as sensitive records.

## Resilience

Recommended operational targets:

- Recovery point objective: 24 hours
- Recovery time objective: under 2 hours
- Daily database dumps for active environments
- Log rotation and storage monitoring

## Monitoring

The backend can expose operational telemetry for request latency, errors, and inference throughput. Production deployments should track API health, database health, inference latency, and alert delivery.

## Compliance Notes

ClinaraAI is designed around HIPAA/GDPR-style principles such as access control, auditability, data portability, and revocation. A real deployment still requires legal, security, and clinical review before handling patient data.

For critical security issues, contact the maintainer through the repository owner profile.
