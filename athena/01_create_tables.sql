CREATE DATABASE IF NOT EXISTS disney_db;

CREATE EXTERNAL TABLE IF NOT EXISTS disney_db.accounts_active (
  `item.accountid.s` string,
  `item.email.s` string,
  `item.fullname.s` string,
  `item.country.s` string,
  `item.createdat.s` string,
  `item.status.s` string
)
STORED AS PARQUET
LOCATION 's3://disney-projekt-aws-damian-alicja/etl-output/accounts_active/';

CREATE EXTERNAL TABLE IF NOT EXISTS disney_db.payments_excel (
  accountid string,
  year int,
  month int,
  amount double
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION 's3://disney-projekt-aws-damian-alicja/excel-payments-csv/'
TBLPROPERTIES ('skip.header.line.count'='1');
