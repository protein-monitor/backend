# CLAUDE.md


## What this repo is for
`backend` is the backend of the protein-tracker project. It will hold
`meals-api/` and `nutrition-ai/`. Each folder currently contains only a README.
No application code yet. 


## Conventions
- Every branch, commit and PR title starts with the Jira key (e.g. `PRT-27`).
- Flow: branch -> pull request -> 1 approval from the team lead -> merge.
- `main` is protected: never push directly to it.
- Fill in the pull request template for every PR.

## Hard rules
- Never commit secrets (API keys, passwords, tokens, .env files).
- Every code change comes with tests.

## Commands (meals-api)

- `make run`: start the server
- `make test`: run the tests
- `make lint`: run the linter
- `make db-init`: create the tables
 
## API (meals-api)
- POST /api/users, GET /api/users, GET /api/users/{id}
- Business rule: protein_target = weight × 1.8, in app/targets.py
