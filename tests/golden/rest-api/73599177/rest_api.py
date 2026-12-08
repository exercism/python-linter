import json


class RestAPI:
    def __init__(self, database=None):
        self.users = {}
        if database:
            for user in database.get("users", []):
                self.users[user["name"]] = self._normalize_user(user)

    def _normalize_user(self, user_data):
        owes = {k: v for k, v in user_data.get("owes", {}).items() if v > 0}
        owed_by = {k: v for k, v in user_data.get("owed_by", {}).items() if v > 0}
        balance = round(sum(owed_by.values()) - sum(owes.values()), 10)
        return {
            "name": user_data["name"],
            "owes": owes,
            "owed_by": owed_by,
            "balance": balance,
        }

    def _format_user(self, name):
        user = self.users[name]
        owes = {k: round(v, 10) for k, v in sorted(user["owes"].items()) if round(v, 10) > 0}
        owed_by = {k: round(v, 10) for k, v in sorted(user["owed_by"].items()) if round(v, 10) > 0}
        balance = round(sum(owed_by.values()) - sum(owes.values()), 10)
        return {
            "name": name,
            "owes": owes,
            "owed_by": owed_by,
            "balance": balance,
        }

    def get(self, url, payload=None):
        data = json.loads(payload) if payload else {}
        if url == "/users":
            if "users" in data:
                names = sorted(data["users"])
            else:
                names = sorted(self.users.keys())
            return json.dumps(
                {"users": [self._format_user(name) for name in names if name in self.users]}
            )
        return json.dumps({})

    def post(self, url, payload=None):
        data = json.loads(payload) if payload else {}

        if url == "/add":
            name = data["user"]
            if name not in self.users:
                self.users[name] = {
                    "name": name,
                    "owes": {},
                    "owed_by": {},
                    "balance": 0.0,
                }
            return json.dumps(self._format_user(name))

        if url == "/iou":
            lender = data["lender"]
            borrower = data["borrower"]
            amount = data["amount"]

            lender_data = self.users[lender]
            borrower_data = self.users[borrower]

            # If lender already owes borrower, reduce lender's debt first
            reverse_debt = lender_data["owes"].get(borrower, 0)
            if reverse_debt > 0:
                if amount <= reverse_debt:
                    remaining = reverse_debt - amount
                    if remaining > 0:
                        lender_data["owes"][borrower] = remaining
                        borrower_data["owed_by"][lender] = remaining
                    else:
                        lender_data["owes"].pop(borrower, None)
                        borrower_data["owed_by"].pop(lender, None)
                    amount = 0
                else:
                    amount = amount - reverse_debt
                    lender_data["owes"].pop(borrower, None)
                    borrower_data["owed_by"].pop(lender, None)

            if amount > 0:
                borrower_data["owes"][lender] = borrower_data["owes"].get(lender, 0) + amount
                lender_data["owed_by"][borrower] = lender_data["owed_by"].get(borrower, 0) + amount

            updated_names = sorted([lender, borrower])
            return json.dumps({"users": [self._format_user(name) for name in updated_names]})

        return json.dumps({})
        