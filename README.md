# Disney+ Style User Data & Billing Pipeline (AWS + Power BI)

Kompletny pipeline przetwarzania i analizy danych w chmurze AWS. Dane transakcyjne z bazy NoSQL (Amazon DynamoDB) są łączone z zewnętrznymi danymi rozliczeniowymi z Excela i przetwarzane wsadowo w AWS Glue (ETL). Następnie są wykorzystywane w bezserwerowej analityce SQL (Amazon Athena) i wizualizacji BI (Microsoft Power BI).

## Architektura rozwiązania

```text
[Amazon DynamoDB (5 tabel NoSQL)] ──(Export to S3)──> [Amazon S3 (JSON.gz)]
                                                             │
                                               [AWS Glue Visual ETL (PySpark)]
                                                (Flatten + Filter: ACTIVE)
                                                             │
                                                             ▼
[Plik Excel (Płatności)] ──> [Amazon S3 (CSV)] ──> [Amazon S3 (Parquet)]
                                      │                      │
                                      └──────────┬───────────┘
                                                 ▼
                                        [Amazon Athena (SQL)]
                                                 │
                                                 ▼
                                    [Microsoft Power BI Desktop]
