# System Architecture & UML

## Entity-Relationship Diagram (ERD)

The following diagram represents the core database models and relationships used in this application.

```mermaid
erDiagram
    USER ||--o{ EVENT : "organizes"
    USER ||--o{ BOOKING : "makes"
    VENUE ||--o{ EVENT : "hosts"
    EVENT ||--o{ SEAT : "has"
    EVENT ||--o{ BOOKING : "has"
    BOOKING ||--|{ BOOKING_ITEM : "contains"
    SEAT ||--o{ BOOKING_ITEM : "booked in"

    USER {
        int id PK
        string name
        string email
        string password_hash
        string role "user or organizer"
        datetime created_at
    }

    VENUE {
        int id PK
        string name
        string address
        string city
    }

    EVENT {
        int id PK
        string title
        string description
        string category
        int venue_id FK
        int organizer_id FK
        datetime starts_at
        datetime ends_at
        string status "DRAFT or PUBLISHED"
    }

    SEAT {
        int id PK
        int event_id FK
        string seat_number
        float price
        string status "AVAILABLE or BOOKED"
    }

    BOOKING {
        int id PK
        string reference "Unique Ticket ID"
        int user_id FK
        int event_id FK
        float total_amount
        datetime created_at
    }

    BOOKING_ITEM {
        int id PK
        int booking_id FK
        int seat_id FK
        float unit_price
    }
```