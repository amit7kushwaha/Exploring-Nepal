
# EXPLORE NEPAL - WIREFRAMES

## 1. Public Website

```mermaid
flowchart TB
    A["HOME PAGE"] --> B["Navigation Bar"]
    B --> C["Home"]
    B --> D["Destinations"]
    B --> E["Itineraries"]
    B --> F["Contact"]

    C --> G["Hero Section"]
    G --> H["Search Destinations"]
    H --> I["Destination Cards"]
    I --> J["Destination Details"]

    J --> K["Itineraries"]
    J --> L["Transportation Information"]
    J --> M["Hotel Information"]

    F --> N["Inquiry Form"]
    N --> O["Non-binding Inquiry Disclaimer"]
```

## 2. Admin Panel

```mermaid
flowchart TB
    A["Admin Login"] --> B["Admin Dashboard"]

    B --> C["Manage Destinations"]
    B --> D["Manage Itineraries"]
    B --> E["Manage Content Status"]
    B --> F["Inquiry Queue"]

    C --> G["Add / View / Edit / Delete"]
    D --> H["Add / View / Edit / Delete"]
    E --> I["Active / Inactive"]
    F --> J["View and Manage Inquiries"]
```
