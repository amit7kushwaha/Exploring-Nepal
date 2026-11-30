# Sequence Models
```mermaid
sequenceDiagram
 Visitor->>WebUI: search destination
 WebUI->>Backend: GET /destinations/?q=
 Backend->>DB: query published
 DB-->>Backend: records
 Backend-->>WebUI: results page
```
```mermaid
sequenceDiagram
 Visitor->>WebUI: submit inquiry
 WebUI->>Backend: POST /inquiries/new/
 Backend->>Backend: validate
 Backend->>DB: store inquiry
 Backend-->>Visitor: confirmation
 Backend-->>Admin: optional email notify
```
