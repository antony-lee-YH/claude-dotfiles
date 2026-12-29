---
paths:
  - "src/api/**"
  - "**/routes/**"
---

# API Guidelines

- Use RESTful, plural-noun resource paths (`/users/{id}`); no verbs in URLs.
- Validate all input at the boundary and return 400 with a clear error body on failure.
- Use consistent error shape: `{ "error": { "code": "...", "message": "..." } }`.
- Use proper status codes (200/201/204, 400, 401, 403, 404, 409, 500).
- Version breaking changes (`/v1/...`); never change an existing response shape silently.
- Never log secrets, tokens or personal data.
