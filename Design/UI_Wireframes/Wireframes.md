
flowchart TD
    A[Public Website] --> B[Navigation Bar]
    B --> C[Home]
    B --> D[Destinations]
    B --> E[Itineraries]
    B --> F[Contact]

    C --> G[Hero Section and Search]
    C --> H[Destination Cards]

    H --> I[Destination Detail Page]
    I --> J[Itineraries]
    I --> K[Transportation Information]
    I --> L[Hotel Information]

    F --> M[Inquiry Form]
    M --> N[Non-Binding Disclaimer]

    O[Admin Panel] --> P[Admin Login]
    P --> Q[Admin Dashboard]
    Q --> R[Manage Destinations]
    Q --> S[Manage Itineraries]
    Q --> T[Status Toggles]
    Q --> U[Inquiry Queue]
