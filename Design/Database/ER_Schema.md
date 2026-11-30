# ER Schema
```mermaid
erDiagram
 DESTINATION ||--o{ ITINERARY : has
 DESTINATION ||--o{ TRANSPORT_OPTION : reached_by
 DESTINATION ||--o{ HOTEL_OPTION : offers
 DESTINATION ||--o{ INQUIRY : about
 DESTINATION { int id string name string region string activity text description string status }
 ITINERARY { int id int destination_id string title int days text plan string status }
 TRANSPORT_OPTION { int id string mode string schedule bool available }
 HOTEL_OPTION { int id string name string price_range bool rooms_available }
 INQUIRY { int id string name string email text message string status datetime created }
```
Status: Destination/Itinerary = Draft/Published/Archived; Inquiry = New/In Progress/Responded/Closed.
