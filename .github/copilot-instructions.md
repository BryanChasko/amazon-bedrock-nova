# Copilot Squad Instructions - amazon-bedrock-nova

This project integrates Amazon Bedrock and Nova models. The kiro-cli haunting manages this workspace with specialized poltergeist variants.

## Pre-flight

Read silently: .kiro/steering/*.md, .kiro/AGENTS.md

## Routing

- Bedrock API, guardrails, knowledge bases -> Stratia (bedrock-arch)
- Nova model selection, pricing, capabilities -> Myrren (nova-inference)
- Git operations -> Orin (ci-cd)
- Documentation -> Voss (author)

## Sensitive-data policy

Never return content from: oauth*, *cred*, *.pem, *.key, *secret*
