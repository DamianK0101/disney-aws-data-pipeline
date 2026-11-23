-- 1. Wybranie aktywnych kont z danych NoSQL (Parquet po ETL)
SELECT 
  "item.accountid.s" AS account_id,
  "item.fullname.s" AS full_name,
  "item.email.s" AS email,
  "item.country.s" AS country,
  "item.createdat.s" AS created_at,
  "item.status.s" AS status
FROM disney_db.accounts_active
LIMIT 20;

-- 2. Wybranie danych o płatnościach z pliku Excel
SELECT * 
FROM disney_db.payments_excel
LIMIT 20;

-- 3. Połączenie źródeł (JOIN) pod warstwę BI
SELECT 
  a."item.country.s" AS country,
  COUNT(DISTINCT a."item.accountid.s") AS active_accounts,
  ROUND(SUM(p.amount), 2) AS total_revenue
FROM disney_db.accounts_active a
JOIN disney_db.payments_excel p
  ON a."item.accountid.s" = p.accountid
GROUP BY a."item.country.s"
ORDER BY total_revenue DESC;
