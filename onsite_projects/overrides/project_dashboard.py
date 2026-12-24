def get_data(data):
    data.setdefault("transactions", []).append(
        {"label": "Site", "items": ["Project Budget", "Onsite Expense", "Site Expense"]})
    return data
