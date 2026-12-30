---
name: readme-format
description: How to write and format a repository's README.md. Use whenever creating, editing, reviewing or updating a README, or when asked to document how to set up or run a project.
---

# Writing a README

The readers are new team members who need to run the code, and managers who need to understand what it does.

## Before writing
- Read the repo (code, dependency files, config, CI, `.env.example`, existing docs).
- Ask the user only for what you can't find there, such as deployment status.
- Don't guess. Mark anything unconfirmed as `TODO: <what's needed>`, or ask the user.

## When editing an existing README
Make the requested change and keep the existing structure and voice. Point out missing or outdated sections rather than rewriting them unasked.

## Sections, in this order
Add others if the project needs them.

1. **Summary:** what the repo does, why it exists, and its deployment status.
2. **How it works:** a Mermaid diagram a non-technical stakeholder can follow. Aim for 5–8 nodes, label them by what they do ("Sends reminder emails", not `NotificationSvc`), and add a sentence or two of explanation.
3. **Setup:** prerequisites with versions, install commands, and a table of environment variables (name, purpose, required or not, where to get it). Never include real secrets.
4. **Running the project:** copy-pasteable code blocks, with what the user should see if it worked.
5. **Gotchas and FAQs:** likely errors and their fixes, plus anything odd or unexpected. Base these on evidence from the code, docs or user.