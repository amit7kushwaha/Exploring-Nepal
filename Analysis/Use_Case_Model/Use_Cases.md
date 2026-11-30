# Use Cases (from hand-drawn diagram + pptx)
**Actors:** Customer/Tourist, Admin, Transportation System, Hotel & Accommodation System, Payment System (future).

Tourist: Browse Destinations · Search & Filter Places · View Destination Details · View Itineraries · Get Travel Information (include: Get Transportation Options → View Transport Schedule → Check Availability; View Hotel Options → Check Room Availability → Get Accommodation Details) · Submit Inquiry
Admin: Sign In · Manage Destinations · Manage Itineraries · View Inquiries · Update Inquiry Status
Payment System: Process Payment (extend; **out of scope v1.0**)

```mermaid
flowchart LR
 T((Tourist)) --> A[Browse Destinations]
 T --> B[Search & Filter]
 T --> C[View Details]
 T --> D[View Itineraries]
 T --> E[Get Travel Info]
 T --> Q[Submit Inquiry]
 E -.include.-> F[Transport Options / Schedule]
 E -.include.-> G[Hotel Options / Details]
 AD((Admin)) --> S[Sign In]
 AD --> M1[Manage Destinations]
 AD --> M2[Manage Itineraries]
 AD --> V[View Inquiries]
 AD --> U[Update Inquiry Status]
 P((Payment System)) -.extend.-> PP[Process Payment]
```
