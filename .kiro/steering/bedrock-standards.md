# Amazon Bedrock Standards

## API Patterns

- Use Converse API for multi-turn conversations (preferred over InvokeModel)
- Apply Guardrails to all production inference calls
- Use Knowledge Bases for RAG workflows
- Bedrock Agents for multi-step orchestration

## Model Selection

- Default to Nova models when capability matches requirements
- Fall back to Claude models for complex reasoning tasks
- Use model evaluation jobs before production deployment

## Cost Controls

- Prefer Flex tier for batch and non-latency-sensitive workloads
- Use Standard tier for interactive applications
- Reserve Priority tier for mission-critical, SLA-bound services
- Monitor via CloudWatch InvocationMetrics

## Security

- SigV4 authentication for all API calls
- VPC endpoints for private connectivity
- Model access policies via IAM
- Guardrails for content filtering and PII redaction
