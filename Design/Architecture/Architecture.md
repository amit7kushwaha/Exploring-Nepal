                                                                                                                                                       # Three-Tier Architecture
```mermaid
flowchart TB
 U[Tourist] -->|HTTP| P[Presentation: Home, Search, Details, Travel Info, Inquiry Form]
 AD[Admin] -->|manage content| P
 P --> A[Application: Python/Django - requests, search, inquiries, admin, auth]
 A --> D[(Database: destinations, travel info, inquiries, admin data)]
 A -.optional.-> E[Email / Map service]
```
