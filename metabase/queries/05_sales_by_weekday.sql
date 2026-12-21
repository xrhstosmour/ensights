-- Which days of the week sell most.
--
-- Weekly seasonality is invisible in monthly totals, so it gets its own card.
SELECT
    EXTRACT(DOW FROM "order".ordered_at AT TIME ZONE 'UTC') AS "Day Number",
    TO_CHAR("order".ordered_at AT TIME ZONE 'UTC', 'Day')   AS "Weekday",
    COUNT(DISTINCT "order".id)                      AS "Orders",
    SUM(item.line_total)                            AS "Revenue"
FROM order_items AS item
JOIN orders AS "order" ON "order".id = item.order_id
WHERE item.deleted_at IS NULL
  AND "order".deleted_at IS NULL
  [[AND "order".ordered_at >= CAST({{start}} AS timestamp) AT TIME ZONE 'UTC']]
  [[AND "order".ordered_at <  CAST({{end}} AS timestamp) AT TIME ZONE 'UTC']]
GROUP BY "Day Number", "Weekday"
ORDER BY "Day Number";
