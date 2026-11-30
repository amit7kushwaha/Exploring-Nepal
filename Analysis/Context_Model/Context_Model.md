# System Context Model
Center: **Admin Explore Nepal System**. External entities: Customer/Tourist, Tourism Information System, Transportation System, Payment System, Hotel & Accommodation System.
```mermaid
flowchart TB
 T[Customer / Tourist] <--> S((Explore Nepal System))
 AD[Admin] <--> S
 S <--> TI[Tourism Information System]
 S <--> TR[Transportation System]
 S <--> H[Hotel & Accommodation System]
 S -.future.-> PAY[Payment System]
```
