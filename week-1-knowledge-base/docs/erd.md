

erDiagram

&#x20;   USERS ||--o{ DOCUMENTS : writes

&#x20;   CATEGORIES ||--o{ DOCUMENTS : contains

&#x20;   DOCUMENTS ||--o{ DOCUMENT\_TAGS : has

&#x20;   TAGS ||--o{ DOCUMENT\_TAGS : assigned\_to



&#x20;   USERS {

&#x20;       bigint id PK

&#x20;       varchar full\_name

&#x20;       varchar email UK

&#x20;       text password\_hash

&#x20;       varchar role

&#x20;       timestamptz created\_at

&#x20;   }



&#x20;   CATEGORIES {

&#x20;       bigint id PK

&#x20;       varchar name UK

&#x20;       text description

&#x20;   }



&#x20;   DOCUMENTS {

&#x20;       bigint id PK

&#x20;       varchar title

&#x20;       varchar slug UK

&#x20;       text content

&#x20;       varchar status

&#x20;       bigint author\_id FK

&#x20;       bigint category\_id FK

&#x20;       timestamptz created\_at

&#x20;       timestamptz updated\_at

&#x20;   }



&#x20;   TAGS {

&#x20;       bigint id PK

&#x20;       varchar name UK

&#x20;   }



&#x20;   DOCUMENT\_TAGS {

&#x20;       bigint document\_id PK, FK

&#x20;       bigint tag\_id PK, FK

&#x20;   }



