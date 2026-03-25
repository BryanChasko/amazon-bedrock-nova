# Technology Stack

## Infrastructure

- macOS (Mac Mini M-Series): Primary development, kiro-cli haunting home base
- Ubuntu 24.04 LTS (ROCm-AIBOX): Bare-metal host, MCP Docker containers, local inference
  - CPU: AMD Threadripper 1920X | RAM: 64 GB
  - GPU: AMD Radeon RX 6700 XT (12 GB VRAM) | ROCm v7.2+

## AWS Services

- Amazon Bedrock: Model hosting, inference, guardrails, knowledge bases, agents
- Amazon Nova: Model family (Micro, Lite, Pro, Premier, Canvas, Reel, Sonic, Embeddings)
- CloudWatch: Monitoring and logging
- CloudTrail: Audit trail

## Agentic Tooling

- kiro-cli: Primary agent runtime (haunting)
- GitHub Copilot: Squad agents via .squad/ directory
- Gemini CLI: Ibeji agents via GEMINI.md
- MCP servers: Dockerized on ROCm-AIBOX, SSH-launched from macOS

## MCP Servers (SSH via rocm-aibox.local)

- aws-api: Authenticated AWS API execution
- aws-docs: Real-time AWS documentation
- aws-iac: Infrastructure as Code
- context7: Live documentation injection
- session-memory: Workflow context persistence
