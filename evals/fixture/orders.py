def visible_orders(rows, tenant):
    return [row for row in rows if row["tenant"] == tenant]
