# Disney+ Style User Data & Billing Pipeline (AWS + Power BI)

Kompletny potok przetwarzania i analizy danych w chmurze AWS, łączący transakcyjną bazę NoSQL (Amazon DynamoDB) z zewnętrznymi danymi rozliczeniowymi (Excel), przetwarzaniem wsadowym ETL (AWS Glue), bezserwerową analityką SQL (Amazon Athena) oraz wizualizacją BI (Microsoft Power BI).

## Architektura rozwiązania

```text
[Amazon DynamoDB (5 tabel NoSQL)] ──(Export to S3)──> [Amazon S3 (JSON.gz)]
        │                                                       │
  (Backups: On-Demand                                [AWS Glue Visual ETL (PySpark)]
        & PITR)                                       (Flatten + Filter: ACTIVE)
                                                                │
                                                                ▼
[Plik Excel (Płatności)] ──> [Amazon S3 (CSV)]        [Amazon S3 (Parquet)]
                                      │                         │
                                      └───────────┬─────────────┘
                                                  ▼
                                         [Amazon Athena (SQL)]
                                                  │
                                                  ▼
                                     [Microsoft Power BI Desktop]
